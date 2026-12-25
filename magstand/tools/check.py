#!/usr/bin/env python3
"""Verify every built MAGSTAND design. Exits 1 on any failure and prints
design, part, rule, measured value and limit.

Rules (numbers and sources: docs/SPEC-magstand.md; shared values are read
from the library echo in stl/iface.json, never repeated here):
  watertight  every part is closed and has positive volume
  bed         print pose fits 240 mm per axis, lies on z = 0, and rests
              on >= 300 mm2 of the plate
  head        pocket diameter, rib diameter, pocket depth and face height
              measured on the mesh match the library; recline in range
  puck        both puck sizes and the cable strain relief are free
  cable       the declared cable route (tube of CABLE_D) is free and ends
              at the desk
  phone       the phone (case on) can turn 360 deg on the magnet without
              touching the stand: sweep disc of R_SWEEP in front of the
              puck, camera-plateau zone behind it, 3 mm above the desk
  overlap     assembled parts (colour bodies) do not overlap
  wall        no wall thinner than MIN_WALL persisting over 3 layers
  overhang    no downward face steeper than 45 deg from vertical in the
              print pose, except declared bridges (<= 10 mm span)
  stability   static tip angle >= MIN_TIP in every direction, and a TAP_N
              horizontal push at puck height cannot tip it
  morph       no two designs share more than 2 morphological cells

usage: python3 magstand/tools/check.py [slug ...]
"""
import json
import math
import sys
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh
from scipy.spatial import ConvexHull
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
COLL = HERE.parent
sys.path.insert(0, str(HERE))
import morph_check  # noqa: E402

BED = 240.0
MIN_CONTACT = 300.0     # mm2 first-layer contact, or for small parts
MIN_CONTACT_SHARE = 0.6 # this share of the part's own plan footprint
MIN_WALL = 1.2          # mm, persisting over 3 layers
MAX_OVERHANG = 45.0     # deg from vertical
MAX_BRIDGE = 10.0       # mm
FIRST_LAYERS = 0.6      # mm: bottom chamfers live here
TOL = 0.15              # mm on measured interface dimensions
SHELL = 1.4
PETG = 1.27e-3
G = 9.81e-3             # N per gram


# ------------------------------------------------------------ geometry helpers
def to_mf(m):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, dtype=np.float32),
                               tri_verts=np.asarray(m.faces, dtype=np.uint32)))


def overlap(a, b):
    return (to_mf(a) ^ to_mf(b)).volume()


def head_matrix(head):
    cx, cy, cz, rec = head
    T = trimesh.transformations.translation_matrix([cx, cy, cz])
    R = trimesh.transformations.rotation_matrix(np.radians(90 - rec), [1, 0, 0])
    return T @ R


def in_head(m, head):
    return m.copy().apply_transform(np.linalg.inv(head_matrix(head)))


def cyl(r, z0, z1, n=128):
    return trimesh.creation.cylinder(radius=r, height=z1 - z0, sections=n).apply_translation([0, 0, (z0 + z1) / 2])


def annulus_sector(r0, r1, z0, z1, a0, a1, n=96):
    """Solid annular sector, angles in degrees (a0 < a1)."""
    t = np.radians(np.linspace(a0, a1, n))
    outer = np.c_[r1 * np.cos(t), r1 * np.sin(t)]
    inner = np.c_[r0 * np.cos(t[::-1]), r0 * np.sin(t[::-1])]
    poly = Polygon(np.vstack([outer, inner]))
    return trimesh.creation.extrude_polygon(poly, z1 - z0).apply_translation([0, 0, z0])


def mass_g(m, infill):
    v = float(m.volume)
    shell = min(v, float(m.area) * SHELL)
    return PETG * (shell + infill * (v - shell))


def slice_polys(m, z):
    sec = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    if sec is None:
        return []
    planar, T = sec.to_2D()
    polys = []
    for p in planar.polygons_full:
        def back(c):
            c = np.asarray(c)
            pts = np.c_[c, np.zeros(len(c)), np.ones(len(c))]
            return (T @ pts.T).T[:, :2]
        polys.append(Polygon(back(p.exterior.coords), [back(i.coords) for i in p.interiors]))
    return polys


def radial_hit(shape, ang, r_max=45.0):
    """Distance from the origin to the first material along a ray."""
    ray = LineString([(0, 0), (r_max * math.cos(ang), r_max * math.sin(ang))])
    hit = shape.intersection(ray)
    if hit.is_empty:
        return None
    return min(Point(0, 0).distance(g) for g in getattr(hit, "geoms", [hit]))


def ray_down(m, x, y, z_from=20.0):
    loc, _, _ = m.ray.intersects_location([[x, y, z_from]], [[0, 0, -1]])
    return float(loc[:, 2].max()) if len(loc) else None


# ------------------------------------------------------------ data loading
class Design:
    def __init__(self, d: Path):
        self.dir = d
        self.meta = json.loads((d / "meta.json").read_text())
        self.slug = self.meta["slug"]
        f = d / "stl" / "iface.json"
        if not f.exists():
            raise FileNotFoundError(f"{d.name}: not built (no stl/iface.json)")
        self.iface = json.loads(f.read_text())
        self.lib = self.iface["lib"]
        self.head = self.iface["head"]
        self.parts, self.prints, self.pmeta = {}, {}, {}
        for p in self.meta["parts"]:
            a, b = d / "stl" / f"{p['name']}.stl", d / "print" / f"{p['name']}.stl"
            if not (a.exists() and b.exists()):
                raise FileNotFoundError(f"{d.name}: part {p['name']} missing")
            self.pmeta[p["name"]] = p
            self.prints[p["name"]] = trimesh.load(b, force="mesh")
            if p.get("assembly", True):
                self.parts[p["name"]] = trimesh.load(a, force="mesh")

    def assembly(self):
        return trimesh.util.concatenate(list(self.parts.values()))


# ------------------------------------------------------------ checks
def c_watertight(D):
    out = []
    for n, m in D.prints.items():
        if not m.is_watertight:
            out.append(f"watertight: part {n} is not closed")
        if not m.volume > 0:
            out.append(f"watertight: part {n} volume {m.volume:.1f} mm3 <= 0")
    return out


def c_bed(D):
    out = []
    for n, m in D.prints.items():
        ext = m.bounds[1] - m.bounds[0]
        out += [f"bed: part {n} {ax} extent {e:.1f} mm > {BED:.0f}" for ax, e in zip("xyz", ext) if e > BED]
        if abs(m.bounds[0][2]) > 0.05:
            out.append(f"bed: part {n} lowest point z = {m.bounds[0][2]:.2f}, must be 0")
        flat = (m.triangles_center[:, 2] < 0.02) & (m.face_normals[:, 2] < -0.999)
        area = m.area_faces[flat].sum()
        foot = Polygon(m.vertices[ConvexHull(m.vertices[:, :2]).vertices][:, :2]).area
        need = min(MIN_CONTACT, MIN_CONTACT_SHARE * foot)
        if area < need:
            out.append(f"bed: part {n} rests on {area:.0f} mm2 < {need:.0f} mm2")
    return out


def c_head(D):
    L, out = D.lib, []
    rec = D.head[3]
    if not L["recline_min"] <= rec <= L["recline_max"]:
        out.append(f"head: recline {rec} deg outside {L['recline_min']}..{L['recline_max']}")
    m = in_head(D.assembly(), D.head)
    z = -L["pocket_depth"] / 2
    polys = slice_polys(m, z)
    if not polys:
        return out + ["head: no material around the pocket"]
    shape = unary_union(polys)
    ribs = [math.radians(30 + 60 * i) for i in range(6)]
    plain = [math.radians(a) for a in range(0, 360, 5)
             if min(abs((math.radians(a) - r + math.pi) % (2 * math.pi) - math.pi) for r in ribs) > math.radians(6)
             and not 240 <= a <= 300]
    rr = [radial_hit(shape, a) for a in plain]
    rr = [x for x in rr if x is not None]
    if not rr:
        return out + ["head: pocket wall not found"]
    pr = float(np.median(rr))
    if abs(2 * pr - L["pocket_d"]) > 2 * TOL:
        out.append(f"head: pocket diameter {2 * pr:.2f} mm, library {L['pocket_d']} +-{2 * TOL}")
    rib = [radial_hit(shape, r) for r in ribs if not 240 <= math.degrees(r) % 360 <= 300]
    rib = [x for x in rib if x is not None]
    if not rib or abs(2 * float(np.median(rib)) - L["rib_id"]) > 2 * TOL:
        out.append(f"head: rib diameter {2 * float(np.median(rib)) if rib else 0:.2f} mm, library {L['rib_id']}")
    floors = [ray_down(m, 20 * math.cos(a), 20 * math.sin(a)) for a in np.radians([0, 60, 120, 180])]
    floors = [f for f in floors if f is not None]
    if not floors or abs(np.median(floors) + L["pocket_depth"]) > TOL:
        out.append(f"head: pocket floor at {np.median(floors) if floors else None} mm, library {-L['pocket_depth']}")
    face = [ray_down(m, 29 * math.cos(a), 29 * math.sin(a)) for a in np.radians([0, 90, 180])]
    face = [f for f in face if f is not None]
    if not face or abs(max(face)) > TOL:
        out.append(f"head: face rim at z = {max(face) if face else None}, library 0")
    return out


def c_puck(D):
    L, out = D.lib, []
    m = in_head(D.assembly(), D.head)
    r_in = L["rib_id"] / 2 - 0.05
    for name, t in (("15 W", L["puck15_t"]), ("25 W", L["puck25_t"])):
        v = overlap(m, cyl(r_in, -L["pocket_depth"] + 0.05, -L["pocket_depth"] + t))
        if v > 0.5:
            out.append(f"puck: {name} puck hits the stand ({v:.1f} mm3)")
    relief = trimesh.creation.box([8.0, 11.0, 4.4]).apply_translation([0, -32.5, -1.15])
    v = overlap(m, relief)
    if v > 0.5:
        out.append(f"puck: cable strain relief at 6 o'clock is blocked ({v:.1f} mm3)")
    return out


def tube(pts, r):
    segs = []
    for a, b in zip(pts[:-1], pts[1:]):
        s1 = trimesh.creation.icosphere(subdivisions=1, radius=r).apply_translation(a)
        s2 = trimesh.creation.icosphere(subdivisions=1, radius=r).apply_translation(b)
        segs.append(trimesh.convex.convex_hull(np.vstack([s1.vertices, s2.vertices])))
    return segs


def c_cable(D):
    pts = np.asarray(D.iface["cable"], dtype=float)
    if len(pts) < 2:
        return ["cable: no cable route declared"]
    out = []
    asm = D.assembly()
    for i, s in enumerate(tube(pts, D.lib["cable_d"] / 2)):
        v = overlap(asm, s)
        if v > 0.5:
            out.append(f"cable: segment {i} ({pts[i].round(1).tolist()} -> {pts[i + 1].round(1).tolist()}) hits the stand ({v:.1f} mm3)")
    if pts[-1][2] > 6:
        out.append(f"cable: route ends at z = {pts[-1][2]:.1f}, must reach the desk (<= 6)")
    if pts[:, 2].min() < D.lib["cable_d"] / 2 - 0.01:
        out.append("cable: route goes below the desk")
    return out


def phone_solids(L):
    z0 = L["puck25_t"] - L["pocket_depth"]            # phone back, worst case
    z1 = L["puck15_t"] - L["pocket_depth"] + L["phone_t"]
    sweep = cyl(L["r_sweep"], z0, z1, 180)
    cam = annulus_sector(L["cam_r"], L["r_sweep"], z0 - L["cam_depth"], z0, -70, 250)
    return sweep, cam


def c_phone(D):
    L, out = D.lib, []
    m = in_head(D.assembly(), D.head)
    sweep, cam = phone_solids(L)
    v = overlap(m, sweep)
    if v > 0.5:
        out.append(f"phone: the phone turning on the magnet hits the stand ({v:.1f} mm3)")
    v = overlap(m, cam)
    if v > 0.5:
        out.append(f"phone: stand inside the camera-plateau zone ({v:.1f} mm3)")
    w = sweep.copy().apply_transform(head_matrix(D.head))
    if w.bounds[0][2] < L["desk_clr"]:
        out.append(f"phone: turning phone comes to z = {w.bounds[0][2]:.1f} mm, desk margin {L['desk_clr']}")
    return out


def c_overlap(D):
    out, names = [], list(D.parts)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            v = overlap(D.parts[a], D.parts[b])
            if v > 1.0:
                out.append(f"overlap: parts {a} and {b} overlap by {v:.1f} mm3")
    return out


def thin_at(m, z, r):
    polys = slice_polys(m, z)
    if not polys:
        return None
    sh = unary_union(polys)
    return sh.difference(sh.buffer(-r, join_style=1).buffer(r, join_style=1))


def c_wall(D):
    out, r = [], MIN_WALL / 2
    for n, m in D.prints.items():
        top = m.bounds[1][2]
        for z in np.arange(FIRST_LAYERS + 0.5, top - 1.7, 0.8):
            t = [thin_at(m, z + dz, r) for dz in (0.0, 0.6, 1.2)]
            if any(x is None or x.is_empty for x in t):
                continue
            keep = t[0].intersection(t[1].buffer(0.3)).intersection(t[2].buffer(0.3))
            worst = max([g.area for g in getattr(keep, "geoms", [keep])] + [0])
            if worst > 1.5:
                out.append(f"wall: part {n} z={z:.1f}..{z + 1.2:.1f} thinner than {MIN_WALL} mm (area {worst:.1f} mm2)")
                break
    return out


def rot_matrix(rx, ry, rz):
    R = trimesh.transformations.rotation_matrix
    return R(np.radians(rz), [0, 0, 1]) @ R(np.radians(ry), [0, 1, 0]) @ R(np.radians(rx), [1, 0, 0])


def bridge_box_in_print(D, part, br):
    """A declared bridge box is given in the assembled world frame, or in
    the head frame ("frame": "head"). Return its axis-aligned bounds in the
    part's print pose."""
    x0, x1, y0, y1, z0, z1 = br["box"]
    pts = np.array([[x, y, z, 1] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float)
    if br.get("frame") == "head":
        pts = (head_matrix(D.head) @ pts.T).T
    rot = rot_matrix(*D.pmeta[part].get("print_rotate", [0, 0, 0]))
    pts = (rot @ pts.T).T[:, :3] + D.iface["parts"][part]["print_shift"]
    return pts.min(axis=0), pts.max(axis=0)


def c_overhang(D):
    out = []
    lim = -math.sin(math.radians(90 - MAX_OVERHANG)) - 0.01
    for n, m in D.prints.items():
        nz, c, a = m.face_normals[:, 2], m.triangles_center, m.area_faces
        bad = (nz < lim) & (c[:, 2] > FIRST_LAYERS)
        for br in D.meta.get("bridges", []):
            if br["part"] != n:
                continue
            span = min(br["box"][1] - br["box"][0], br["box"][3] - br["box"][2])
            if span > MAX_BRIDGE:
                out.append(f"overhang: part {n} declared bridge spans {span:.1f} mm > {MAX_BRIDGE}")
            lo, hi = bridge_box_in_print(D, n, br)
            inb = np.all((c > lo) & (c < hi), axis=1)
            bad &= ~inb
        area = a[bad].sum()
        if area > 2.0:
            zs = c[bad]
            out.append(f"overhang: part {n} has {area:.1f} mm2 steeper than {MAX_OVERHANG} deg, "
                       f"x {zs[:, 0].min():.0f}..{zs[:, 0].max():.0f} y {zs[:, 1].min():.0f}..{zs[:, 1].max():.0f} "
                       f"z {zs[:, 2].min():.1f}..{zs[:, 2].max():.1f}")
    return out


def stability(D):
    L = D.lib
    H = head_matrix(D.head)
    loads = []
    for n, m in D.parts.items():
        g = mass_g(m, D.pmeta[n].get("infill", 15) / 100)
        loads.append((g, m.center_mass))
    z_phone = L["puck25_t"] - L["pocket_depth"] + L["phone_t"] / 2
    loads.append((L["phone_g"], (H @ [0, 0, z_phone, 1])[:3]))
    loads.append((L["puck_g"], (H @ [0, 0, -1, 1])[:3]))
    for b in D.iface["ballast"]:
        name, grams, x, y, z, required = b
        if required:
            loads.append((grams, np.array([x, y, z])))
    W = sum(g for g, _ in loads)
    com = sum(g * np.asarray(p) for g, p in loads) / W
    asm = D.assembly()
    base = asm.vertices[asm.vertices[:, 2] < 0.05][:, :2]
    if len(base) < 3 or np.ptp(base, axis=0).min() < 1.0:
        return -90.0, 0.0, com, W            # no footprint on the desk
    hull = Polygon(base[ConvexHull(base).vertices])
    p = Point(com[0], com[1])
    if not hull.contains(p):
        return -90.0, 0.0, com, W
    dist = hull.exterior.distance(p)
    tip = math.degrees(math.atan2(dist, com[2]))
    margin = (W * G * dist) / (L["tap_n"] * D.head[2])   # restoring / tap moment
    return tip, margin, com, W


def c_stability(D):
    tip, margin, com, W = stability(D)
    out = []
    if tip < D.lib["min_tip"]:
        out.append(f"stability: tip angle {tip:.1f} deg < {D.lib['min_tip']} (CoM {com.round(1).tolist()}, {W:.0f} g)")
    if margin < 1.0:
        out.append(f"stability: a {D.lib['tap_n']} N tap at puck height tips it (restoring/tipping = {margin:.2f})")
    return out


CHECKS = [c_watertight, c_bed, c_head, c_puck, c_cable, c_phone, c_overlap, c_wall, c_overhang, c_stability]


def check_design(D):
    probs = []
    for c in CHECKS:
        try:
            probs += c(D)
        except Exception as e:  # noqa: BLE001
            probs.append(f"{c.__name__[2:]}: check crashed: {type(e).__name__}: {e}")
    return probs


def main():
    want = set(sys.argv[1:])
    failed = 0
    dirs = [d for d in sorted((COLL / "designs").iterdir()) if (d / "meta.json").exists()]
    for d in dirs:
        slug = json.loads((d / "meta.json").read_text())["slug"]
        if want and slug not in want:
            continue
        try:
            D = Design(d)
        except Exception as e:  # noqa: BLE001
            print(f"FAIL {d.name}: {e}")
            failed += 1
            continue
        probs = check_design(D)
        if probs:
            failed += 1
            for p in probs:
                print(f"FAIL {d.name}: {p}")
        else:
            tip, margin, com, W = stability(D)
            print(f"pass {d.name:16s} ({len(CHECKS)} checks; tip {tip:.0f} deg, tap margin {margin:.1f}x, {W:.0f} g loaded)")
    box = json.loads((COLL.parent / "docs" / "morph-magstand.json").read_text())
    mp = morph_check.problems(box)
    for p in mp:
        print("FAIL", p)
    if not mp:
        print("pass morph box")
    print(f"\n{failed} design(s) failed" if failed or mp else "\nall designs pass")
    sys.exit(1 if failed or mp else 0)


if __name__ == "__main__":
    main()
