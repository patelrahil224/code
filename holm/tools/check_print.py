#!/usr/bin/env python3
"""Print check: closed, one piece, fits the bed, and no surface that would
need supports. A near-flat ceiling (within 33 degrees of horizontal) may
bridge 14 mm; the largest circle that fits into it is what counts.

usage: check_print.py [PART ...]"""
import sys
from pathlib import Path
import numpy as np
import shapely
import trimesh
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import parts as P            # noqa: E402
from params import BED       # noqa: E402

BRIDGE = 14.0
FLAT = np.cos(np.radians(33))      # normal this close to straight down = near-flat ceiling


def inspect(part):
    m = part.printable()
    g = m.to_mesh()
    v, f = np.array(g.vert_properties)[:, :3], np.array(g.tri_verts)
    t = trimesh.Trimesh(v, f, process=False)
    n, a, c = t.face_normals, t.area_faces, t.triangles_center
    size = v.max(0) - v.min(0)
    bed = (n[:, 2] < -0.99) & (c[:, 2] < 0.3)
    flat = (n[:, 2] < -FLAT) & (c[:, 2] > 0.35)
    worst = 0.0
    spots = []
    if flat.any():
        ids = np.where(flat)[0]
        adj = t.face_adjacency
        keep = flat[adj].all(1)
        comp = trimesh.graph.connected_components(adj[keep], nodes=ids, min_len=1)
        for q in comp:
            ar = float(a[q].sum())
            if ar < 4:
                continue
            patch = shapely.union_all(shapely.make_valid(shapely.polygons(v[f[q]][:, :, :2])), grid_size=0.01).buffer(0.02)
            best = 2 * shapely.maximum_inscribed_circle(patch, tolerance=0.1).length
            spots.append((round(best, 1), round(ar), np.round(c[q].mean(0)).tolist()))
            worst = max(worst, best)
    ok = len(m.decompose()) == 1 and m.volume() > 0 and max(size[:2]) <= BED - 4 and size[2] <= BED - 4 and worst <= BRIDGE and a[bed].sum() > 60
    return ok, size, a[bed].sum(), worst, sorted(spots, reverse=True)[:3], m.volume() / 1000


if __name__ == "__main__":
    want = set(sys.argv[1:])
    bad = 0
    for p in P.catalogue():
        if want and p.name not in want:
            continue
        ok, size, bed, worst, spots, vol = inspect(p)
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {p.name:10s} {size[0]:6.1f} x{size[1]:6.1f} x{size[2]:6.1f}  bed {bed:6.0f} mm2  widest bridge {worst:5.1f} mm  {vol:6.1f} cm3  {spots if not ok else ''}")
    print("all parts print without supports" if not bad else f"{bad} part(s) fail")
    sys.exit(bool(bad))
