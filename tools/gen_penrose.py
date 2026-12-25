#!/usr/bin/env python3
"""16 DISSONANCE — Penrose P3 rhomb tiling by Robinson-triangle deflation.

Starts from a 10-fold wheel (one symmetry axis on 12 o'clock), deflates 5
times, pairs triangles that share their base into thick / thin rhombs, and
clips to the dial. Output: designs/16_dissonance/penrose.scad with
THICK = [poly...], THIN = [poly...].
"""
import cmath
import math
import sys
from collections import defaultdict
from pathlib import Path

from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

PHI = (1 + 5 ** 0.5) / 2
R_WHEEL, DEPTH, R_CLIP = 150.0, 5, 99.0

tri = []
for i in range(10):
    b = cmath.rect(R_WHEEL, (2 * i - 1) * math.pi / 10)
    c = cmath.rect(R_WHEEL, (2 * i + 1) * math.pi / 10)
    if i % 2 == 0:
        b, c = c, b
    tri.append((0, 0j, b, c))


def subdivide(ts):
    out = []
    for col, a, b, c in ts:
        if col == 0:
            p = a + (b - a) / PHI
            out += [(0, c, p, b), (1, p, c, a)]
        else:
            q = b + (a - b) / PHI
            r = b + (c - b) / PHI
            out += [(1, r, c, a), (1, q, r, b), (0, r, q, a)]
    return out


for _ in range(DEPTH):
    tri = subdivide(tri)

groups = defaultdict(list)
for col, a, b, c in tri:
    m = (b + c) / 2
    groups[(col, round(m.real, 3), round(m.imag, 3))].append((a, b, c))

clip = Point(0, 0).buffer(R_CLIP, 256)
hub = Point(0, 0).buffer(9.0, 64)
out = {0: [], 1: []}
for (col, _, _), ts in groups.items():
    polys = [Polygon([(p.real, p.imag) for p in t]) for t in ts]
    rh = unary_union(polys).buffer(0)
    rh = rh.buffer(-0.55, join_style=2)                     # gold grout line
    rh = rh.intersection(clip).difference(hub)
    for p in gc.polys_of(rh):
        if p.area > 3.0:
            out[col].append(gc.poly_entry(p))

body = "// colour 0 = thin rhombs (36°), colour 1 = thick rhombs (72°)\n"
body += "THIN = [\n" + ",\n".join(out[0]) + "\n];\n"
body += "THICK = [\n" + ",\n".join(out[1]) + "\n];\n"
path = Path(__file__).resolve().parent.parent / "designs/16_dissonance/penrose.scad"
path.parent.mkdir(parents=True, exist_ok=True)
gc.write(path, "tools/gen_penrose.py", body)
print(f"thin {len(out[0])}, thick {len(out[1])} -> {path}")
