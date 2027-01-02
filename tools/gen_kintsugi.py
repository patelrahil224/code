#!/usr/bin/env python3
"""02 KINTSUGI — a dish broken by one blow, mended with gold.

The blow lands off-centre. Shards are small near it and large far away
(Voronoi cells of seeds whose spacing grows with the distance), and one smooth
noise field bends every crack, so edges stay shared but never run straight.
Corners are rounded: the gold pools where cracks meet, as lacquer does. Three
shards come from another vessel (yobitsugi, "called-in" mending).
Output: designs/02_kintsugi/shards.scad with SHARDS / PATCH = [poly, ...].
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import Voronoi
from shapely.geometry import LineString, Point, Polygon

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

R = 120.0
BLOW = np.array([38.0, 44.0])
rng = np.random.default_rng(1467)

seeds = [BLOW + rng.normal(0, 2, 2)]
for r, n in [(20, 5), (52, 8), (98, 9), (160, 11)]:
    off = rng.uniform(0, 360)
    for i in range(n):
        a = math.radians(off + i * 360 / n + rng.normal(0, 360 / n * 0.17))
        seeds.append(BLOW + r * (1 + rng.normal(0, 0.10)) * np.array([math.cos(a), math.sin(a)]))
seeds += [BLOW + 900 * np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]

# smooth displacement field: a few random plane waves, strongest at long wavelengths
waves = [(rng.uniform(0, 2 * math.pi), 2 * math.pi / lam, rng.uniform(0, 2 * math.pi, 2), amp)
         for lam, amp in [(95, 4.2), (60, 2.6), (34, 1.5), (19, 0.8), (11, 0.35)] for _ in range(3)]


def warp(x, y):
    dx = dy = 0.0
    for a, k, ph, amp in waves:
        s = k * (x * math.cos(a) + y * math.sin(a))
        dx += amp * math.sin(s + ph[0])
        dy += amp * math.sin(s + ph[1])
    return x + dx, y + dy


vor = Voronoi(np.array(seeds))
disc = Point(0, 0).buffer(R, 256)
shards = []
for i in range(len(seeds) - 14):
    reg = vor.regions[vor.point_region[i]]
    if -1 in reg or not reg:
        continue
    ring = LineString(list(vor.vertices[reg]) + [vor.vertices[reg][0]])
    n = max(12, int(ring.length / 1.2))
    cell = Polygon([warp(*ring.interpolate(t, normalized=True).coords[0]) for t in np.linspace(0, 1, n, endpoint=False)])
    # cracks run wider near the blow
    d = math.dist((cell.centroid.x, cell.centroid.y), BLOW)
    half = 1.25 - 0.45 * min(1, d / 110)
    cell = cell.buffer(0).intersection(disc.buffer(5)).buffer(-half - 1.8).buffer(1.8, quad_segs=8).simplify(0.04)
    shards += [(p, d) for p in gc.polys_of(cell) if p.intersection(disc).area > 30]
# the called-in shards: one near the blow, one across the dish, one at the rim
pick = []
for target in [(74, 62), (-70, -38), (4, 20)]:
    best = min((s for s in range(len(shards)) if s not in pick),
               key=lambda s: shards[s][0].centroid.distance(Point(target)))
    pick.append(best)
E1 = [gc.poly_entry(p) for i, (p, _) in enumerate(shards) if i not in pick]
E2 = [gc.poly_entry(shards[i][0]) for i in pick[:2]]
E1 += [gc.poly_entry(shards[pick[2]][0])]
out = Path(__file__).resolve().parent.parent / "designs/02_kintsugi/shards.scad"
gc.write(out, "tools/gen_kintsugi.py", "SHARDS = [\n" + ",\n".join(E1) + "\n];\nPATCH = [\n" + ",\n".join(E2) + "\n];\n")
print(f"{len(E1)} + {len(E2)} shards -> {out}")
