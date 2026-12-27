#!/usr/bin/env python3
"""Verify every built brushstand variant. Exits 1 on any failure and names
design/variant, rule, measured value and limit.

Rules (sources in docs/SPEC-brushstand.md):
  watertight      mesh is closed and has positive volume
  bed             fits 250 x 250 x 250 mm, lies flat on z = 0
  pocket          pocket at each brush axis is pw x pd (+-0.3) of the library
  charger         charger body + MIN_CLR per side does not touch the stand
  handle          brush handle (seat .. seat+150) does not touch the stand
  removal         lift by LIFT, then pull forward: the handle path is free
  wall            no wall thinner than MIN_WALL over 3 layers (see c_wall)
  overhang        no downward face steeper than 45 deg from vertical, except
                  first layers and the declared bridges (cord channels)
  bays            each organizer bay is at least its library size
  stability       tip angle of stand + accessories >= MIN_TIP in every direction
  accent          separate accent parts: closed, fit the bed, walls >= MIN_WALL,
                  do not overlap the body, and sit on it

usage: python3 brushstand/tools/check.py [variant ...]
"""
import json
import math
import sys
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh
from scipy.spatial import ConvexHull
from shapely import affinity
from shapely.geometry import Point, Polygon
from shapely.geometry import box as shp_box
from shapely.ops import unary_union

COLL = Path(__file__).resolve().parent.parent
BED = 250.0
MIN_WALL = 1.2        # 3 perimeters at 0.4 mm
MIN_CLR = 0.5         # charger drop-in clearance per side
HANDLE_L = 150.0      # handle length above the seat (Oral-B / Sonicare ~140-150)
MAX_OVERHANG = 45.0   # degrees from vertical
FIRST_LAYERS = 1.0    # mm: the elephant-foot chamfer lives here
MIN_TIP = 15.0        # degrees
PETG = 1.27e-3        # g / mm^3
FILL = 0.55           # effective solid fraction (walls + 15 % infill)
LOADS = {"toothpaste": 120.0, "interdental": 25.0, "floss": 40.0}  # grams


# ------------------------------------------------------------ helpers
def to_manifold(m: trimesh.Trimesh) -> mf.Manifold:
    mesh = mf.Mesh(vert_properties=np.asarray(m.vertices, dtype=np.float32),
                   tri_verts=np.asarray(m.faces, dtype=np.uint32))
    return mf.Manifold(mesh)


def overlap_volume(a: trimesh.Trimesh, b: trimesh.Trimesh) -> float:
    return (to_manifold(a) ^ to_manifold(b)).volume()


def superellipse(w, d, n, N=120):
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    c, s = np.cos(t), np.sin(t)
    return np.c_[w / 2 * np.sign(c) * np.abs(c) ** (2 / n),
                 d / 2 * np.sign(s) * np.abs(s) ** (2 / n)]


def prism(poly2d, z0, z1) -> trimesh.Trimesh:
    return trimesh.creation.extrude_polygon(Polygon(poly2d), z1 - z0).apply_translation([0, 0, z0])


def slice_polys(m, z):
    sec = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    if sec is None:
        return []
    planar, T = sec.to_2D()
    # to_2D may move the origin: bring polygons back to world x, y
    polys = []
    for p in planar.polygons_full:
        def back(coords):
            pts = np.c_[np.asarray(coords), np.zeros(len(coords)), np.ones(len(coords))]
            return (T @ pts.T).T[:, :2]
        polys.append(Polygon(back(p.exterior.coords), [back(i.coords) for i in p.interiors]))
    return polys


def hole_at(polys, x, y):
    for p in polys:
        for i in p.interiors:
            h = Polygon(i)
            if h.contains(Point(x, y)):
                return h
    return None


# ------------------------------------------------------------ checks
def c_watertight(m, iface, meta):
    out = []
    if not m.is_watertight:
        out.append("watertight: mesh is not closed")
    if not m.volume > 0:
        out.append(f"watertight: volume {m.volume:.1f} mm3 <= 0")
    return out


def c_bed(m, iface, meta):
    ext = m.bounds[1] - m.bounds[0]
    out = [f"bed: {ax} extent {e:.1f} mm > {BED:.0f}" for ax, e in zip("xyz", ext) if e > BED]
    if abs(m.bounds[0][2]) > 0.05:
        out.append(f"bed: lowest point z = {m.bounds[0][2]:.2f}, must be 0")
    return out


def stations(meta, iface):
    """[(x, y, pocket angle in degrees)] for every brush."""
    if "brushes" in meta:
        return [tuple(b) for b in meta["brushes"]]
    return [(x, iface["brush_dy"], 0.0) for x in meta["brush_x"]]


def c_pocket(m, iface, meta):
    out = []
    z = iface["plinth_h"] / 2 + 3          # above the cord channel
    polys = slice_polys(m, z)
    for x, y, a in stations(meta, iface):
        h = hole_at(polys, x, y)
        if h is None:
            out.append(f"pocket: no pocket found at ({x:.1f}, {y:.1f})")
            continue
        b = affinity.rotate(h, -a, origin=(x, y)).bounds
        w, d = b[2] - b[0], b[3] - b[1]
        for nm, got, want in (("width", w, iface["pw"]), ("depth", d, iface["pd"])):
            if abs(got - want) > 0.3:
                out.append(f"pocket: {nm} at x={x:.1f} is {got:.2f} mm, library {want:.2f} +-0.3")
    return out


def c_charger(m, iface, meta):
    out = []
    base = Polygon(superellipse(iface["cw"], iface["cd"], iface["n"])).buffer(MIN_CLR, join_style=2)
    for x, y, a in stations(meta, iface):
        poly = affinity.translate(affinity.rotate(base, a, origin=(0, 0)), x, y)
        body = prism(np.asarray(poly.exterior.coords)[:-1], 0.01, iface["ch"])
        v = overlap_volume(m, body)
        if v > 0.5:
            out.append(f"charger: charger + {MIN_CLR} mm clearance at x={x:.1f} hits the stand ({v:.1f} mm3)")
    return out


def handle(iface, x, y, dz=0.0, dy=0.0, length=HANDLE_L):
    r = iface["handle_d"] / 2
    c = trimesh.creation.cylinder(radius=r, height=length, sections=96)
    return c.apply_translation([x, y + dy, iface["seat"] + dz + length / 2])


def c_handle(m, iface, meta):
    out = []
    for x, y, _ in stations(meta, iface):
        v = overlap_volume(m, handle(iface, x, y))
        if v > 0.5:
            out.append(f"handle: brush handle at x={x:.1f} hits the stand ({v:.1f} mm3)")
    return out


def c_removal(m, iface, meta):
    """"front": lift LIFT, then pull the brush forward (open-front designs).
    "up": the brush lifts straight out, so nothing may hang over the bore."""
    out = []
    for x, y, _ in stations(meta, iface):
        if meta.get("removal") == "up":
            path = handle(iface, x, y, dz=iface["lift"], length=400)
            how = "lift straight out"
        else:
            a = handle(iface, x, y, dz=iface["lift"])
            b = handle(iface, x, y, dz=iface["lift"], dy=-250)
            path = trimesh.convex.convex_hull(np.vstack([a.vertices, b.vertices]))
            how = f"lift {iface['lift']} mm + pull forward"
        v = overlap_volume(m, path)
        if v > 0.5:
            out.append(f"removal: {how} at x={x:.1f} collides ({v:.1f} mm3)")
    return out


def thin_at(m, z, r):
    polys = slice_polys(m, z)
    if not polys:
        return None
    sh = unary_union(polys)
    return sh.difference(sh.buffer(-r, join_style=1).buffer(r, join_style=1))


def c_wall(m, iface, meta):
    """A wall is too thin where a horizontal slice is thinner than MIN_WALL
    and stays thin over three layers (1.2 mm) at the same place. A sloped
    surface meeting a vertical one gives a crescent that moves with z (an
    edge, not a wall), so it does not persist and is not reported."""
    r = MIN_WALL / 2
    for z in np.arange(FIRST_LAYERS + 0.5, m.bounds[1][2] - 1.7, 1.0):
        t = [thin_at(m, z + dz, r) for dz in (0.0, 0.6, 1.2)]
        if any(x is None or x.is_empty for x in t):
            continue
        keep = t[0].intersection(t[1].buffer(0.3)).intersection(t[2].buffer(0.3))
        worst = max([g.area for g in getattr(keep, "geoms", [keep])] + [0])
        if worst > 1.5:
            return [f"wall: z={z:.1f}..{z + 1.2:.1f} has a wall thinner than {MIN_WALL} mm (area {worst:.1f} mm2)"]
    return []


def c_overhang(m, iface, meta):
    lim = -math.sin(math.radians(90 - MAX_OVERHANG)) - 0.01   # normal_z below this = too steep
    n, c, a = m.face_normals, m.triangles_center, m.area_faces
    bad = (n[:, 2] < lim) & (c[:, 2] > FIRST_LAYERS)
    for x0, x1, y0, y1, z1 in meta["bridges"]:
        inb = (c[:, 0] > x0 - 0.01) & (c[:, 0] < x1 + 0.01) & (c[:, 1] > y0 - 0.01) & \
              (c[:, 1] < y1 + 0.01) & (c[:, 2] < z1 + 0.01)
        bad &= ~inb
    area = a[bad].sum()
    if area > 2.0:
        zs = c[bad][:, 2]
        return [f"overhang: {area:.1f} mm2 steeper than {MAX_OVERHANG} deg, z {zs.min():.1f}..{zs.max():.1f}"]
    return []


def c_bays(m, iface, meta):
    """The bay must contain a w x d rectangle (turned by angle, if given)."""
    out = []
    for name, x, y, w, d, floor, h, *a in meta["bays"]:
        hole = hole_at(slice_polys(m, floor + 3), x, y)
        if hole is None:
            out.append(f"bays: {name} bay not found")
            continue
        need = affinity.rotate(shp_box(x - w / 2 + 0.6, y - d / 2 + 0.6, x + w / 2 - 0.6, y + d / 2 - 0.6),
                               a[0] if a else 0, origin=(x, y))
        if not hole.contains(need):
            b = hole.bounds
            out.append(f"bays: {name} is {b[2]-b[0]:.1f} x {b[3]-b[1]:.1f}, needs {w} x {d} inside it")
    return out


def tip_angle(m, meta):
    mass = m.volume * PETG * FILL
    com = m.center_mass * mass
    total = mass
    for name, x, y, w, d, floor, h, *_ in meta["bays"]:
        g = LOADS.get(name, 0)
        com = com + g * np.array([x, y, floor + 40])
        total += g
    com = com / total
    base = m.vertices[m.vertices[:, 2] < 0.01][:, :2]
    hull = Polygon(base[ConvexHull(base).vertices])
    p = Point(com[0], com[1])
    if not hull.contains(p):
        return -1.0, com, total
    dist = hull.exterior.distance(p)
    return math.degrees(math.atan2(dist, com[2])), com, total


def c_stability(m, iface, meta):
    ang, com, g = tip_angle(m, meta)
    if ang < MIN_TIP:
        return [f"stability: tip angle {ang:.1f} deg < {MIN_TIP} (CoM {com.round(1).tolist()}, {g:.0f} g)"]
    return []


CHECKS = [c_watertight, c_bed, c_pocket, c_charger, c_handle, c_removal,
          c_wall, c_overhang, c_bays, c_stability]


def c_accent(body, acc, name, meta=None):
    """A separate accent part (e.g. an inlay): closed, printable, does not
    overlap the body (colour bodies stay apart) and sits on it."""
    out = [p.replace("watertight", f"accent {name}") for p in c_watertight(acc, None, None)]
    flat = acc.copy().apply_translation([0, 0, -acc.bounds[0][2]])
    out += [p.replace("bed", f"accent {name} bed") for p in c_bed(flat, None, None)]
    out += [p.replace("wall", f"accent {name} wall") for p in c_wall(flat, None, None)]
    v = overlap_volume(body, acc)
    if v > 0.5:
        out.append(f"accent: {name} overlaps the body ({v:.1f} mm3)")
    # printed or fitted together; the 0.01 mm nudge welds faces that only
    # differ by export rounding (a real gap is still found by "seated" above)
    both = to_manifold(body) + to_manifold(acc.copy().apply_translation([0, 0, -0.01]))
    g = both.to_mesh()
    whole = trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)
    if meta is not None:
        out += [p.replace("overhang", f"accent {name} overhang") for p in c_overhang(whole, None, meta)]
    seat = overlap_volume(body, acc.copy().apply_translation([0, 0, -0.2]))
    if seat < 1.0:
        out.append(f"accent: {name} does not sit on the body (moved 0.2 mm down, overlap {seat:.2f} mm3)")
    return out


def accents_of(stl: Path):
    return sorted((stl.parent / "accent").glob(f"{stl.stem}-*.stl"))


def check_file(stl: Path):
    m = trimesh.load(stl, force="mesh")
    meta = json.loads(stl.with_suffix(".iface.json").read_text())
    probs = []
    for c in CHECKS:
        try:
            probs += c(m, meta["iface"], meta)
        except Exception as e:  # noqa: BLE001
            probs.append(f"{c.__name__[2:]}: check crashed: {e}")
    for f in accents_of(stl):
        try:
            probs += c_accent(m, trimesh.load(f, force="mesh"), f.stem, meta)
        except Exception as e:  # noqa: BLE001
            probs.append(f"accent: check crashed: {e}")
    ang, _, _ = tip_angle(m, meta)
    return probs, ang


def main():
    want = set(sys.argv[1:])
    stls = sorted(COLL.glob("designs/*/stl/*.stl"))
    if not stls:
        print("no STLs: run tools/build.py first")
        sys.exit(1)
    failed = 0
    for d in sorted(COLL.glob("designs/*/meta.json")):
        slug = json.loads(d.read_text())["slug"]
        for b in ("oralb", "sonicare"):
            for n in (1, 2):
                v = f"{slug}-{b}-{n}"
                if not (d.parent / "stl" / f"{v}.stl").exists() and (not want or v in want):
                    failed += 1
                    print(f"FAIL {d.parent.name}/{v}: missing STL (run tools/build.py)")
    for f in stls:
        if want and f.stem not in want:
            continue
        probs, ang = check_file(f)
        tag = f"{f.parent.parent.name}/{f.stem}"
        if probs:
            failed += 1
            for p in probs:
                print(f"FAIL {tag}: {p}")
        else:
            na = len(accents_of(f))
            extra = f" + {na} accent part" if na else ""
            print(f"pass {tag:40s} ({len(CHECKS)} checks{extra}, tip angle {ang:.0f} deg)")
    print(f"\n{failed} variant(s) failed" if failed else "\nall variants pass")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
