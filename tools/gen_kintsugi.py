#!/usr/bin/env python3
"""02 KINTSUGI — Voronoi fracture radiating from an impact point.

Seeds sit on rings whose radii grow geometrically (like real impact
fractures: small shards near the impact, large ones at the rim) with seeded
jitter. Output: designs/02_kintsugi/shards.scad with SHARDS = [[poly, h], ...].
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import Voronoi
from shapely.geometry import Point, Polygon

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

R = 120.0
SWEEP = 96.0          # minute hand + margin: shards inside must stay low
rng = np.random.default_rng(1453)

rings = [(0, 1), (13, 5), (25, 8), (40, 11), (58, 14), (79, 17), (101, 20), (124, 24)]
seeds = []
for r, n in rings:
    off = rng.uniform(0, 360)
    for i in range(n):
        a = math.radians(off + i * 360 / n + rng.normal(0, 360 / n * 0.18))
        rr = r * (1 + rng.normal(0, 0.07)) if r else 0
        seeds.append((rr * math.cos(a), rr * math.sin(a)))
# far points close the diagram
for i in range(16):
    a = 2 * math.pi * i / 16
    seeds.append((600 * math.cos(a), 600 * math.sin(a)))
seeds = np.array(seeds)

vor = Voronoi(seeds)
disc = Point(0, 0).buffer(R, 256)
entries = []
for i, reg_idx in enumerate(vor.point_region[: len(seeds) - 16]):
    reg = vor.regions[reg_idx]
    if -1 in reg or not reg:
        continue
    cell = Polygon(vor.vertices[reg]).intersection(disc)
    if cell.is_empty or cell.area < 20:
        continue
    c = cell.centroid
    r = math.hypot(c.x, c.y)
    if Point(0, 0).within(cell) or r < 21:
        h = 1.0                       # hub shards: 3.0 total, nut clamps flat
    elif Point(0, 0).distance(cell) < SWEEP:   # any part under the hands
        h = float(rng.choice([1.6, 2.0, 2.4, 2.8]))
    else:                              # rim shards may rise (outside the sweep)
        h = float(rng.choice([3.2, 4.0, 4.8, 5.6]))
    for p in gc.polys_of(cell):
        entries.append(f"[{gc.poly_entry(p)},{h}]")

out = Path(__file__).resolve().parent.parent / "designs/02_kintsugi/shards.scad"
gc.write(out, "tools/gen_kintsugi.py", "SHARDS = [\n" + ",\n".join(entries) + "\n];\n")
print(f"{len(entries)} shards -> {out}")
