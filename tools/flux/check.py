#!/usr/bin/env python3
"""FLUX design checks. Every numeric rule from docs/SPEC-flux.md is a check here.

Each problem names: design, part/plate, rule, measured value, limit.
All limits come from lib/wallart.scad (tools/flux/lib.py parses them).

usage:
  check.py                 # all designs in designs/flux + morphological box
  check.py 01 03           # selected designs
exit 1 if anything fails.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import manifold3d as mf
import trimesh
from shapely.geometry import Polygon, MultiPolygon, box as sbox
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import C, DESIGNS, ROOT  # noqa: E402
import morph_check  # noqa: E402

AREA_TOL = 0.3      # mm², a thin/narrow region smaller than this is ignored (corner rounding)
OVERLAP_TOL = 0.5   # mm³
SLICE_STEP = 0.8    # mm


# ------------------------------------------------------------------ helpers
def to_mf(tm: trimesh.Trimesh) -> mf.Manifold:
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(tm.vertices, dtype=np.float32),
                               tri_verts=np.asarray(tm.faces, dtype=np.uint32)))


def to_tm(m: mf.Manifold) -> trimesh.Trimesh:
    me = m.to_mesh()
    return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)


def solid_at(m: mf.Manifold, x, y, z, s=0.2) -> bool:
    probe = mf.Manifold.cube([s, s, s], True).translate([x, y, z])
    return (m ^ probe).volume() > 0.5 * s ** 3


def cs_to_shapely(cs) -> "Polygon | MultiPolygon":
    polys = []
    for piece in cs.decompose():
        rings = [np.asarray(r) for r in piece.to_polygons() if len(r) >= 3]
        if not rings:
            continue
        areas = [0.5 * np.sum(r[:, 0] * np.roll(r[:, 1], -1) - np.roll(r[:, 0], -1) * r[:, 1]) for r in rings]
        i = int(np.argmax(areas))
        holes = [rings[j] for j in range(len(rings)) if j != i]
        g = Polygon(rings[i], holes)
        if not g.is_valid:
            g = g.buffer(0)
        polys.append(g)
    return unary_union(polys) if polys else Polygon()


def slices(m: mf.Manifold, heights):
    """[(z, shapely geometry)] cross-sections of a manifold."""
    out = []
    for z in heights:
        g = cs_to_shapely(m.slice(float(z)))
        if not g.is_empty:
            out.append((z, g))
    return out


def parts_of(geom):
    if geom.is_empty:
        return []
    if isinstance(geom, Polygon):
        return [geom]
    return [g for g in getattr(geom, "geoms", []) if isinstance(g, Polygon)]


def thin_regions(P, width):
    """Regions of P narrower than width (morphological opening loss)."""
    r = width / 2 - 0.01
    opened = P.buffer(-r, quad_segs=8).buffer(r, quad_segs=8)
    lost = P.difference(opened)
    return [g for g in parts_of(lost) if g.area > AREA_TOL]


def narrow_gaps(P, gap):
    r = gap / 2 - 0.01
    closed = P.buffer(r, quad_segs=8).buffer(-r, quad_segs=8)
    added = closed.difference(P)
    return [g for g in parts_of(added) if g.area > AREA_TOL]


def heights(zmin, zmax, step=SLICE_STEP):
    if zmax - zmin < 0.4:
        return [(zmin + zmax) / 2]
    return list(np.arange(zmin + 0.3, zmax - 0.15, step)) + [zmax - 0.2]


def keyhole_bridge_box(k):
    h = C["KH_HEAD_D"] / 2 + 0.15
    return (k[0] - h, k[1] - h, k[0] + h, k[1] + C["KH_TRAVEL"] + h, C["KH_LIP"] + C["KH_CAV"] + 0.05)


def screw_solids(k):
    """Screw seated at the top of the slot, plus the volume it sweeps while sliding in."""
    x, y = k
    seat = y + C["KH_TRAVEL"]
    g, hh = C["SCREW_GAP"], C["SCREW_HEAD_H"]
    shank = lambda yy: mf.Manifold.cylinder(g + 5, C["SCREW_D"] / 2, C["SCREW_D"] / 2, 32).translate([x, yy, -5])
    head = lambda yy: mf.Manifold.cylinder(hh, C["SCREW_HEAD_D"] / 2, C["SCREW_HEAD_D"] / 2, 48).translate([x, yy, g])
    seated = shank(seat) + head(seat)
    sweep = mf.Manifold.batch_hull([shank(y + 0.6), shank(seat)]) + mf.Manifold.batch_hull([head(y), head(seat)])
    # head entering through the round hole from the wall
    entry = mf.Manifold.cylinder(g + hh, C["SCREW_HEAD_D"] / 2, C["SCREW_HEAD_D"] / 2, 48).translate([x, y, 0])
    return seated, sweep, entry


# ------------------------------------------------------------------ the checks
def check_design(d: Path, meta: dict) -> list[str]:
    P = []
    tag = d.name

    def bad(where, rule, measured, limit):
        P.append(f"[{tag}] {where}: {rule}: measured {measured}, limit {limit}")

    plates = meta["plates"]
    tms, mfs = {}, {}
    for p in meta["parts"]:
        f = d / "stl" / f"{p['name']}.stl"
        if not f.exists():
            bad(p["name"], "STL exists", "missing", "present")
            continue
        tm = trimesh.load(f, force="mesh")
        if not tm.is_watertight:
            bad(p["name"], "watertight", "open mesh", "closed")
            continue
        if tm.volume <= 0:
            bad(p["name"], "positive volume", f"{tm.volume:.1f} mm³", "> 0")
            continue
        tms[p["name"]] = tm
        mfs[p["name"]] = to_mf(tm)
    if len(tms) != len(meta["parts"]):
        return P

    by_plate = {k: [p for p in meta["parts"] if p["plate"] == k] for k in plates}
    unions, placed = {}, {}
    for k, parts in by_plate.items():
        if not parts:
            bad(k, "plate has parts", 0, ">= 1")
            continue
        u = mf.Manifold.batch_boolean([mfs[p["name"]] for p in parts], mf.OpType.Add)
        unions[k] = u
        lo, hi = np.array(u.bounding_box()[:3]), np.array(u.bounding_box()[3:])
        ext = hi - lo
        for ax, e in zip("xyz", ext):
            if e > C["MAX_PART"]:
                bad(k, f"build volume ({ax})", f"{e:.1f} mm", f"{C['MAX_PART']:.0f} mm")
        if abs(lo[2]) > 0.01:
            bad(k, "plate sits on the bed (z min)", f"{lo[2]:.2f} mm", "0")
        colours = {p.get("ams", p["color"]) for p in parts}
        if len(colours) > C["MAX_COLOURS"]:
            bad(k, "colours per plate", len(colours), int(C["MAX_COLOURS"]))
        # colour bodies disjoint
        for i, a in enumerate(parts):
            for b in parts[i + 1:]:
                v = (mfs[a["name"]] ^ mfs[b["name"]]).volume()
                if v > OVERLAP_TOL:
                    bad(f"{a['name']}+{b['name']}", "colour bodies overlap", f"{v:.1f} mm³", f"{OVERLAP_TOL} mm³")
        pl = plates[k].get("place", [0, 0, 0])
        if not plates[k].get("hardware"):
            placed[k] = u.translate(pl)

    # depth and collisions in the assembly (on the wall)
    if placed:
        top = max(m.bounding_box()[5] for m in placed.values())
        if top > C["MAX_DEPTH"] + 1e-6:
            bad("assembly", "relief depth", f"{top:.1f} mm", f"{C['MAX_DEPTH']:.0f} mm")
        names = list(placed)
        bb = {k: placed[k].bounding_box() for k in names}
        meet = lambda a, b: all(bb[a][i] <= bb[b][i + 3] + 0.01 and bb[b][i] <= bb[a][i + 3] + 0.01 for i in range(3))  # noqa: E731
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if not meet(a, b):
                    continue
                v = (placed[a] ^ placed[b]).volume()
                if v > OVERLAP_TOL:
                    bad(f"{a}+{b}", "plates collide when assembled", f"{v:.1f} mm³", f"{OVERLAP_TOL} mm³")

    # keyholes: interface dimensions + screw collision/access
    for k, pm in plates.items():
        if k not in unions:
            continue
        u = unions[k]
        for kh in pm.get("keyholes", []):
            x, y = kh
            seat = y + C["KH_TRAVEL"]
            lip_z, cav_top = C["KH_LIP"], C["KH_LIP"] + C["KH_CAV"]
            probes = [
                ("entry hole open", (x, y, lip_z / 2), False),
                ("slot open at seat", (x, seat, lip_z / 2), False),
                ("head cavity open at seat", (x, seat, lip_z + C["KH_CAV"] / 2), False),
                ("lip beside slot", (x + C["KH_SLOT"] / 2 + 1.2, seat, lip_z / 2), True),
                ("lip beside slot", (x - C["KH_SLOT"] / 2 - 1.2, seat, lip_z / 2), True),
                ("cavity width", (x + C["KH_HEAD_D"] / 2 + 0.6, seat, lip_z + C["KH_CAV"] / 2), True),
                ("skin above cavity", (x, seat, cav_top + C["KH_SKIN"] / 2), True),
                ("skin above entry", (x, y, cav_top + C["KH_SKIN"] / 2), True),
            ]
            for what, pt, want in probes:
                if solid_at(u, *pt) != want:
                    bad(f"{k} keyhole@({x:g},{y:g})", f"keyhole matches lib ({what})",
                        "solid" if not want else "empty", "solid" if want else "empty")
            seated, sweep, entry = screw_solids(kh)
            for what, s in (("seated screw", seated), ("screw sliding in", sweep), ("head through entry", entry)):
                v = (u ^ s).volume()
                if v > 0.05:
                    bad(f"{k} keyhole@({x:g},{y:g})", f"no collision with screw ({what})", f"{v:.2f} mm³", "0")
        if C["KH_HEAD_D"] > C["BRIDGE_MAX"]:
            bad(k, "keyhole bridge span", C["KH_HEAD_D"], C["BRIDGE_MAX"])

    # per part: minimum feature
    for p in meta["parts"]:
        tm = tms[p["name"]]
        zmin, zmax = tm.bounds[0][2], tm.bounds[1][2]
        zcheck = zmin + p.get("taper_ok", 1.0) * (zmax - zmin)
        wmin = p.get("min_feature", C["MIN_FEATURE"])
        worst = None
        for z, geom in slices(mfs[p['name']], heights(zmin, zcheck)):
            th = thin_regions(geom, wmin)
            if th and (worst is None or sum(g.area for g in th) > worst[1]):
                c = max(th, key=lambda g: g.area).representative_point()
                worst = (z, sum(g.area for g in th), len(th), (c.x, c.y))
        if worst:
            bad(p["name"], f"min feature {wmin} mm",
                f"{worst[2]} thinner regions ({worst[1]:.1f} mm²) at z={worst[0]:.1f}, near ({worst[3][0]:.0f},{worst[3][1]:.0f})",
                f"none wider than {AREA_TOL} mm²")

    # per plate: gaps, overhangs, back contact
    for k, u in unions.items():
        tm = to_tm(u)
        zmax = tm.bounds[1][2]
        # a slot: narrow at z AND still narrow 0.6 mm higher (V-valleys between sloped
        # faces open upward and are not slots)
        worst = None
        hs = heights(0, zmax)
        sl = dict(slices(u, hs + [z + 0.6 for z in hs]))
        for z in hs:
            if z not in sl or (z + 0.6) not in sl:
                continue
            up = unary_union(narrow_gaps(sl[z + 0.6], C["MIN_GAP"]))
            g = [x for x in narrow_gaps(sl[z], C["MIN_GAP"]) if x.intersection(up).area > AREA_TOL / 3]
            if g and (worst is None or len(g) > worst[1]):
                c = g[0].representative_point()
                worst = (z, len(g), (c.x, c.y))
        if worst:
            bad(k, f"min gap {C['MIN_GAP']} mm", f"{worst[1]} narrow gaps at z={worst[0]:.1f} near ({worst[2][0]:.0f},{worst[2][1]:.0f})", "none")

        n, cen, area = tm.face_normals, tm.triangles_center, tm.area_faces
        lim = -math.sin(math.radians(90 - C["OVERHANG_MAX"])) - 1e-3
        down = (n[:, 2] < lim) & (cen[:, 2] > 0.02)
        allowed = np.zeros(len(n), bool)
        for kh in plates[k].get("keyholes", []):
            x0, y0, x1, y1, zt = keyhole_bridge_box(kh)
            allowed |= (cen[:, 0] >= x0) & (cen[:, 0] <= x1) & (cen[:, 1] >= y0) & (cen[:, 1] <= y1) & (cen[:, 2] <= zt)
        for br in plates[k].get("bridges", []):
            if isinstance(br, dict):     # rotated box: centre c, length l (along ang), width w, top z
                a = math.radians(br["ang"])
                dx, dy = cen[:, 0] - br["c"][0], cen[:, 1] - br["c"][1]
                u_ = dx * math.cos(a) + dy * math.sin(a)
                v_ = -dx * math.sin(a) + dy * math.cos(a)
                span = br["w"]
                inside = (np.abs(u_) <= br["l"] / 2 + 0.15) & (np.abs(v_) <= br["w"] / 2 + 0.15) & (cen[:, 2] <= br["z"])
            else:
                x0, y0, x1, y1, zt = br
                span = min(x1 - x0, y1 - y0)
                inside = (cen[:, 0] >= x0) & (cen[:, 0] <= x1) & (cen[:, 1] >= y0) & (cen[:, 1] <= y1) & (cen[:, 2] <= zt)
            if span > C["BRIDGE_MAX"]:
                bad(k, "declared bridge span", f"{span:.1f} mm", f"{C['BRIDGE_MAX']:.0f} mm")
            allowed |= inside
        viol = down & ~allowed
        # a down-facing face with material within 0.2 mm below is a seam void between two
        # touching colour bodies (float rounding), not an overhang: probe below it
        seen = {}
        for i in np.where(viol)[0]:
            key = tuple(np.round(cen[i] / 0.5).astype(int))
            if key not in seen:
                seen[key] = solid_at(u, cen[i, 0], cen[i, 1], cen[i, 2] - 0.2, s=0.1)
            if seen[key]:
                viol[i] = False
        if area[viol].sum() > 0.5:
            i = np.argmax(np.where(viol, area, 0))
            ang = 90 - math.degrees(math.asin(min(1, -n[i, 2])))
            bad(k, f"overhang ≤ {C['OVERHANG_MAX']:.0f}° or declared bridge",
                f"{area[viol].sum():.1f} mm² unsupported, e.g. {ang:.0f}° from vertical at "
                f"({cen[i, 0]:.0f},{cen[i, 1]:.0f},{cen[i, 2]:.1f})", "0 mm²")

        if plates[k].get("on_wall", True):
            bottom = (n[:, 2] < -0.999) & (cen[:, 2] < 0.02)
            contact = area[bottom].sum()
            foot = slices(u, [0.1])
            fp = sum(Polygon(g.exterior).area for g in parts_of(foot[0][1])) if foot else 0
            ratio = contact / fp if fp else 0
            if ratio < C["BACK_CONTACT"]:
                bad(k, "flat back contact", f"{ratio:.0%}", f"{C['BACK_CONTACT']:.0%}")

    # hanging: keyholes, centre of mass, mass per screw
    units = []
    if meta.get("rigid"):     # glued XL assembly: one body, all keyholes
        wall = [k for k in placed if plates[k].get("on_wall", True)]
        units.append(("assembly", wall, [(x + plates[k]["place"][0], y + plates[k]["place"][1])
                                         for k in wall for x, y in plates[k].get("keyholes", [])]))
    else:
        for k, pm in plates.items():
            if k not in placed or not pm.get("on_wall", True) or pm.get("hangs_with"):
                continue
            pl = pm.get("place", [0, 0, 0])
            units.append((k, [k] + [j for j, q in plates.items() if q.get("hangs_with") == k],
                          [(x + pl[0], y + pl[1]) for x, y in pm.get("keyholes", [])]))
    for k, group, khs0 in units:
        khs = [(x, y + C["KH_TRAVEL"]) for x, y in khs0]
        bbs = [placed[j].bounding_box() for j in group]
        width = max(b[3] for b in bbs) - min(b[0] for b in bbs)
        if not khs:
            bad(k, "keyholes", 0, ">= 1")
            continue
        if width > C["WIDE_PANEL"] and len(khs) < 2:
            bad(k, f"keyholes on a panel wider than {C['WIDE_PANEL']:.0f} mm", len(khs), ">= 2")
        vol, mom, est = 0.0, np.zeros(3), 0.0
        for j in group:
            t = to_tm(placed[j])
            vol += t.volume
            mom += t.volume * t.center_mass
            shell = min(t.volume, t.area * C["SHELL_T"] / 2)   # ~half the surface is shell-backed
            est += shell + (t.volume - shell) * C["INFILL"]
        com = mom / vol
        xs = [x for x, _ in khs]
        if len(khs) == 1:
            if abs(com[0] - xs[0]) > C["COM_TOL_SINGLE"]:
                bad(k, "centre of mass under the single keyhole (x)", f"{com[0] - xs[0]:+.1f} mm", f"±{C['COM_TOL_SINGLE']:.0f} mm")
        elif not (min(xs) <= com[0] <= max(xs)):
            bad(k, "centre of mass between the keyholes (x)", f"{com[0]:.1f}", f"[{min(xs):.0f}, {max(xs):.0f}]")
        if com[1] >= min(y for _, y in khs):
            bad(k, "centre of mass below the seated screws (y)", f"{com[1]:.1f}", f"< {min(y for _, y in khs):.1f}")
        mass = vol / 1000 * C["PLA_DENSITY"] / 1000
        if meta.get("rigid"):
            mest = est / 1000 * C["PLA_DENSITY"] / 1000
            if mest > C["XL_MASS_PER_SCREW"] * len(khs):
                bad(k, "mass per screw (estimated, shell + infill)", f"{mest / len(khs):.2f} kg", f"{C['XL_MASS_PER_SCREW']} kg")
            if mass > C["XL_SOLID_PER_SCREW"] * len(khs):
                bad(k, "mass per screw (solid upper bound)", f"{mass / len(khs):.2f} kg", f"{C['XL_SOLID_PER_SCREW']} kg")
        elif mass > C["MASS_PER_SCREW"] * len(khs):
            bad(k, "mass per screw (solid upper bound)", f"{mass / len(khs):.2f} kg", f"{C['MASS_PER_SCREW']} kg")
    if meta.get("xl"):
        check_xl(meta, placed, bad)
    return P


def check_xl(meta, placed, bad):
    """Large tiled pieces: size, seam fit, every seam joined, dowel/pin and bowtie/key fit."""
    plates = meta["plates"]
    wall = [k for k in placed if plates[k].get("on_wall", True)]
    bbs = [placed[k].bounding_box() for k in wall]
    for ax, i in (("x", 0), ("y", 1)):
        e = max(b[i + 3] for b in bbs) - min(b[i] for b in bbs)
        if e > C["XL_MAX"] + 1e-6:
            bad("assembly", f"XL size ({ax})", f"{e:.0f} mm", f"{C['XL_MAX']:.0f} mm")
    # seam fit: tile footprints (just under the slab top) butt with no gap and no overlap
    zf = C["XL_BASE_T"] - 0.5
    foot = {k: cs_to_shapely(placed[k].slice(zf)) for k in wall}
    allf = unary_union(list(foot.values()))
    gap = allf.buffer(0.6, join_style=2).buffer(-0.6, join_style=2).difference(allf)   # gaps up to 1.2 mm
    gaps = [g for g in parts_of(gap) if g.area > 0.5]
    if gaps:
        c = gaps[0].representative_point()
        bad("assembly", "tiles butt without a gap", f"{len(gaps)} gaps (e.g. near {c.x:.0f},{c.y:.0f})", "none")
    names = [f"t{i:02d}" for i in range(meta["xl"]["tiles"])]
    # every seam is joined
    shared = {}
    for i, a in enumerate(names):
        for j in range(i + 1, len(names)):
            b = names[j]
            if a in foot and b in foot:
                L = foot[a].buffer(0.05).intersection(foot[b].buffer(0.05)).area / 0.1
                if L > 1:
                    shared[(i, j)] = L
    nd, nb = {}, {}
    for *_, i, j in meta["xl"]["dowels"]:
        nd[(i, j)] = nd.get((i, j), 0) + 1
    for *_, i, j in meta["xl"]["bowties"]:
        nb[(i, j)] = nb.get((i, j), 0) + 1
    for (i, j), L in shared.items():
        if L >= C["SEAM_MIN_DOWEL"] + 2 and nd.get((i, j), 0) == 0:
            bad(f"seam {names[i]}|{names[j]}", "seam carries dowels", f"0 on {L:.0f} mm", ">= 1")
        if L >= C["SEAM_MIN_KEY"] + 4 and nb.get((i, j), 0) == 0:
            bad(f"seam {names[i]}|{names[j]}", "seam carries a bowtie key", f"0 on {L:.0f} mm", ">= 1")
    # dowels: hole matches lib, pin fits, material beyond both ends
    for x, y, ang, i, j in meta["xl"]["dowels"]:
        pair = placed[names[i]] + placed[names[j]]
        a = math.radians(ang)
        ux, uy = math.cos(a), math.sin(a)
        pin = (mf.Manifold.cylinder(C["DOWEL_LEN"], C["DOWEL_D"] / 2, C["DOWEL_D"] / 2, 32)
               .translate([0, 0, -C["DOWEL_LEN"] / 2]).rotate([0, 90, 0]).rotate([0, 0, ang])
               .translate([x, y, C["DOWEL_Z"]]))
        v = (pair ^ pin).volume()
        where = f"dowel@({x:.0f},{y:.0f})"
        if v > 0.05:
            bad(where, "pin fits its holes", f"{v:.2f} mm³ collision", "0")
        for sgn in (1, -1):
            for t, want, what in ((C["DOWEL_DEPTH"] - 1, False, "hole deep enough"),
                                  (C["DOWEL_DEPTH"] + 1.5, True, "material beyond the hole"),
                                  (5, True, "skin above the hole")):
                z = C["DOWEL_Z"] + (C["DOWEL_HOLE"] / 2 * 1.42 + 1.0 if what.startswith("skin") else 0)
                if solid_at(pair, x + sgn * ux * t, y + sgn * uy * t, z) != want:
                    bad(where, f"dowel hole matches lib ({what})", "empty" if want else "solid", "solid" if want else "empty")
    # bowties: pocket matches lib, key fits
    for x, y, ang, i, j in meta["xl"]["bowties"]:
        pair = placed[names[i]] + placed[names[j]]
        a = math.radians(ang)
        ux, uy, vx, vy = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
        L, W, N = C["BOWTIE_L"], C["BOWTIE_W"], C["BOWTIE_NECK"]
        poly = Polygon([(-L / 2, -W / 2), (0, -N / 2), (L / 2, -W / 2), (L / 2, W / 2), (0, N / 2), (-L / 2, W / 2)])
        poly = poly.buffer(-C["KEY_CLEAR"], join_style=2)
        pts = [(x + px * ux + py * vx, y + px * uy + py * vy) for px, py in list(poly.exterior.coords)[:-1]]
        key = mf.Manifold.extrude(mf.CrossSection([np.asarray(pts[::-1] if Polygon(pts).exterior.is_ccw is False else pts)]),
                                  C["KEY_T"]).translate([0, 0, 0.1])
        where = f"bowtie@({x:.0f},{y:.0f})"
        v = (pair ^ key).volume()
        if v > 0.05:
            bad(where, "key fits its pocket", f"{v:.2f} mm³ collision", "0")
        if key.volume() < 0.9 * poly.area * C["KEY_T"]:
            bad(where, "key solid", f"{key.volume():.0f} mm³", f"{poly.area * C['KEY_T']:.0f} mm³")
        for s_, t_, z, want, what in ((L / 2 - 4, 0, 1.5, False, "pocket open"), (-(L / 2 - 4), 0, 1.5, False, "pocket open"),
                                      (L / 2 + 2, 0, 1.5, True, "pocket end"), (-(L / 2 + 2), 0, 1.5, True, "pocket end"),
                                      (L / 2 - 3, W / 2 + 1.5, 1.5, True, "pocket width"),
                                      (L / 4, 0, C["BOWTIE_DEPTH"] + 1.0, True, "skin above pocket")):
            px, py = x + s_ * ux + t_ * vx, y + s_ * uy + t_ * vy
            if solid_at(pair, px, py, z) != want:
                bad(where, f"bowtie pocket matches lib ({what})", "empty" if want else "solid", "solid" if want else "empty")


def run(only=()) -> int:
    dirs = sorted(p for p in DESIGNS.iterdir() if (p / "meta.json").exists())
    if only:
        dirs = [p for p in dirs if any(p.name.startswith(o) for o in only)]
    failed = 0
    for d in dirs:
        meta = json.loads((d / "meta.json").read_text())
        probs = check_design(d, meta)
        for pr in probs:
            print(pr)
        print(f"[{d.name}] {'FAIL (' + str(len(probs)) + ')' if probs else 'all checks pass'}")
        failed += bool(probs)
    if not only:
        mp = morph_check.check(json.loads((ROOT / "docs" / "morph-flux.json").read_text()))
        for x in mp:
            print("MORPH:", x)
        failed += bool(mp)
        print("morphological box:", "FAIL" if mp else "ok")
    print("ALL CHECKS PASS" if not failed else f"FAILED: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
