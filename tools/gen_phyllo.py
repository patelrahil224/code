#!/usr/bin/env python3
"""01 PHYLLO — faceted florets on Vogel's sunflower spiral.

Floret n sits at angle n·137.508°, radius c·√n. Each floret is the Voronoi cell
of its point, inset for a dark joint, and rises to a small crown pushed toward
the rim, like a seed leaning outward. Twelve larger cells carry the hours.
Colour runs dark seed → rust → saffron with the radius, dithered by a seeded
draw so the bands melt. Output: designs/01_phyllo/florets.scad with
SEED / RUST / GOLD / HOURS = [[base, crown, height], ...].
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import Voronoi
from shapely.geometry import Point, Polygon

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

R, C, GOLDEN = 118.0, 4.5, 137.50776
SWEEP = 97.0
HOUR_R, HOUR_CLEAR = 106.0, 9.6
GAP = 0.55                       # inset per side: 1.1 mm joint
rng = np.random.default_rng(144)

hours = [(HOUR_R * math.sin(h * math.pi / 6), HOUR_R * math.cos(h * math.pi / 6)) for h in range(12)]
pts, kind = [], []
for n in range(4, int((R + 14) ** 2 / C ** 2)):
    r, a = C * math.sqrt(n), math.radians(n * GOLDEN)
    p = (r * math.cos(a), r * math.sin(a))
    if min(math.dist(p, h) for h in hours) < HOUR_CLEAR:
        continue
    pts.append(p)
    kind.append("f")
pts += hours
kind += ["h"] * 12
vor = Voronoi(np.array(pts))
disc = Point(0, 0).buffer(R, 180)
out = {"SEED": [], "RUST": [], "GOLD": [], "HOURS": []}
fm = lambda q: "[" + ",".join(f"[{gc.fmt(x)},{gc.fmt(y)}]" for x, y in q) + "]"  # noqa: E731
for i, (p, k) in enumerate(zip(pts, kind)):
    reg = vor.regions[vor.point_region[i]]
    if -1 in reg or not reg:
        continue
    cell = Polygon(vor.vertices[reg]).intersection(disc).buffer(-GAP - 0.5).buffer(0.5, quad_segs=3)
    if cell.is_empty or cell.area < 7 or cell.geom_type != "Polygon":
        continue
    cell = cell.simplify(0.06)
    c = cell.centroid
    r = math.hypot(*p)
    if r < 11:
        continue
    far = max(math.hypot(x, y) for x, y in cell.exterior.coords)
    near = min(math.hypot(x, y) for x, y in cell.exterior.coords)
    if near < SWEEP:
        h = 0.9 + 1.0 * min(1, r / SWEEP)
    else:
        h = 2.6 + 6.5 * ((far - SWEEP) / (R - SWEEP)) ** 1.2
    if k == "h":
        h = 9.0
    lean = 0.16 * math.sqrt(cell.area)
    top_s = 0.34 if k == "f" else 0.42
    ux, uy = (c.x / r, c.y / r)
    crown = [(c.x + (x - c.x) * top_s + ux * lean, c.y + (y - c.y) * top_s + uy * lean)
             for x, y in cell.exterior.coords[:-1]]
    base = list(cell.exterior.coords)[:-1]
    if k == "h":
        key = "HOURS"
    else:
        u = r + rng.normal(0, 6.5)
        key = "SEED" if u < 40 else "RUST" if u < 76 else "GOLD"
    out[key].append(f"[{fm(base)},{fm(crown)},{gc.fmt(h)}]")
path = Path(__file__).resolve().parent.parent / "designs/01_phyllo/florets.scad"
gc.write(path, "tools/gen_phyllo.py", "".join(f"{k} = [\n" + ",\n".join(v) + "\n];\n" for k, v in out.items()))
print({k: len(v) for k, v in out.items()}, "->", path)
