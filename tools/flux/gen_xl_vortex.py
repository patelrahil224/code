#!/usr/bin/env python3
"""20 VORTEX — the panel as a galaxy seen at an angle.

A two-armed logarithmic spiral wave f = ½(1 + cos(2θ − ln r / tan PITCH))·e^(−r/R) + core,
computed in the galaxy's own plane and squashed into an ellipse (inclination),
quantised into six nested terraces (two steps per colour, so each arm has an edge
of light) + a gold core and a field of stars.
"""
import math
import numpy as np
from shapely.affinity import scale
from shapely.geometry import Point
from shapely.ops import unary_union

import xl
from gen_util import Perlin, superset_regions

A, B = 500, 320               # ellipse semi-axes (1000 x 640)
PITCH = math.radians(13)      # spiral pitch angle
R = 0.7                       # disc scale length (unit = semi-axis)
CORE = 0.11                   # core radius
LEVELS = [0.10, 0.20, 0.31, 0.44, 0.60, 0.95]   # terrace thresholds
TINT = [1, 1, 2, 2, 3, 3]     # colour per terrace
N_STARS = 190                 # gold stars on the dark sky
SEED = 20
STEP = 1.5                    # terrace height
GRID = 0.8                    # sampling (mm)
BASE_T = 9.0
COLOURS = [("#0B1028", "PLA Matte Midnight Blue", "matte"),
           ("#3B2C7E", "PLA Matte Deep Violet", "matte"),
           ("#C23B6E", "PLA Matte Magenta / Raspberry", "matte"),
           ("#FFC75E", "PLA Silk Gold", "silk")]


def main():
    outline = scale(Point(0, 0).buffer(1, quad_segs=64), A, B)
    xs, ys = np.arange(-A, A + GRID, GRID), np.arange(-B, B + GRID, GRID)
    X, Y = np.meshgrid(xs, ys)
    u, v = X / A, Y / B
    r = np.hypot(u, v) + 1e-6
    th = np.arctan2(v, u)
    f = 0.5 * (1 + np.cos(2 * th - np.log(r) / math.tan(PITCH))) * np.exp(-r / R) + 1.4 * np.exp(-(r / CORE) ** 2)
    # flocculent arms: noise sheared along the spiral frays every edge like a nebula
    w = th - np.log(r) / math.tan(PITCH) / 2
    p = Perlin(SEED)
    sx, sy = np.cos(w) * 2.2 + 9, np.sin(w) * 2.2 + 9
    n = p(sx * 1.6 + 2.5 * r * np.cos(th), sy * 1.6 + 2.5 * r * np.sin(th)) + 0.6 * p(7 * u + 31, 7 * v + 17) + 0.35 * p(15 * u + 3, 15 * v + 71)
    f *= 1 + 0.75 * n * np.clip(r / 0.25, 0, 1)
    f[r > 0.985] = -1
    regs = superset_regions(f, xs[0], ys[0], GRID, LEVELS, clip=outline.buffer(-6), min_feat=2.0, min_gap=1.2)
    for k in range(1, len(regs)):              # every terrace steps in 1.4 mm: no lip ever hangs over the one below
        regs[k] = regs[k].intersection(regs[k - 1].buffer(-1.4)).buffer(-1.3).buffer(1.3)
    meta = {"id": "20", "name": "VORTEX", "frame": "The panel as a galaxy seen at an angle",
            "read": "a spiral galaxy", "generator": "tools/flux/gen_xl_vortex.py", "wall": "#CBBFAE", "studio": {"furniture": "ebony"},
            "print": {"orientation": "face up, one tile per plate (same 4 AMS slots)", "layer_height": 0.2, "walls": 3,
                      "top_bottom": "4 / 4", "infill": "10% gyroid", "supports": "none",
                      "colour_changes": "colour by height (z = 9, 12 and 15 mm); the gold stars add a few on sky tiles: 2–9 changes per tile"}}
    g = xl.XL("20-vortex", meta, outline, COLOURS,
              grid=([-500, -250, 0, 250, 500], [-320, -112, 104, 320]))
    prev = None
    for k, reg in enumerate(regs):
        prev = g.add_layer(TINT[k], BASE_T + k * STEP, BASE_T + (k + 1) * STEP, reg, min_feat=2.0, support=prev)
    rng = np.random.default_rng(SEED)
    sky = outline.buffer(-14).difference(regs[0].buffer(6))
    stars = []
    while len(stars) < N_STARS:
        p = Point(rng.uniform(-A, A), rng.uniform(-B, B))
        if sky.contains(p) and all(p.distance(q) > 11 for q in stars):
            stars.append(p)
    g.add_layer(3, BASE_T, BASE_T + 1.2, unary_union([p.buffer(1.1 + 2.0 * rng.random() ** 3) for p in stars]), min_feat=2.0)
    g.write(detail=[0, 104, 220])


if __name__ == "__main__":
    main()
