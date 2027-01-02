#!/usr/bin/env python3
"""15 TRUCHET — Smith's quarter-arc tiles as a two-colour labyrinth.

Every 12 mm tile takes one of two orientations from a seeded draw. The arcs
always join, and because each one separates grid corners of opposite parity,
the whole dial falls into two colours that never mix: islands and sea.
Output: designs/15_truchet/maze.scad with ISLAND (raised field) and PATH (the
shoreline). Change SEED for a one-of-a-kind clock.
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import Point, box
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

SEED = 1704                      # Sébastien Truchet's memoir on tilings, 1704
R, T, LINE, HUB = 118.0, 12.0, 1.5, 21.0
rng = np.random.default_rng(SEED)
n = math.ceil(R / T) + 1
isl = []
for i in range(-n, n):
    for j in range(-n, n):
        x, y = i * T, j * T
        tile = box(x, y, x + T, y + T)
        a = [(i, j), (i + 1, j + 1)] if rng.random() < 0.5 else [(i + 1, j), (i, j + 1)]
        arcs = unary_union([Point(u * T, v * T).buffer(T / 2, quad_segs=24) for u, v in a]).intersection(tile)
        isl.append(arcs if (a[0][0] + a[0][1]) % 2 == 0 else tile.difference(arcs))
isl = unary_union([g.buffer(0.01) for g in isl])
hours = unary_union([Point(103 * math.sin(h * math.pi / 6), 103 * math.cos(h * math.pi / 6)).buffer(6.6 if h % 3 else 7.6) for h in range(12)])
field = Point(0, 0).buffer(R - 3.4, 180).difference(Point(0, 0).buffer(HUB, 96)).difference(hours)
path = isl.boundary.buffer(LINE / 2, quad_segs=8).intersection(field)
path = path.buffer(-0.45).buffer(0.45)
island = isl.difference(path.buffer(0.02)).intersection(field).buffer(-0.5).buffer(0.5)
ent = lambda g, amin: ",\n".join(gc.poly_entry(p.simplify(0.02)) for p in gc.polys_of(g) if p.area > amin)  # noqa: E731
out = Path(__file__).resolve().parent.parent / "designs/15_truchet/maze.scad"
gc.write(out, "tools/gen_truchet.py", f"ISLAND = [\n{ent(island, 1.5)}\n];\nPATH = [\n{ent(path, 1.5)}\n];\n")
print(f"{len(gc.polys_of(island))} islands, {len(gc.polys_of(path))} paths -> {out}")
