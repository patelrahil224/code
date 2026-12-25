#!/usr/bin/env python3
"""20 VORTEX — the panel as a galaxy seen at an angle.

A two-armed logarithmic spiral wave f = ½(1 + cos(2θ − ln r / tan PITCH))·e^(−r/R) + core,
computed in the galaxy's own plane and squashed into an ellipse (inclination),
quantised into three nested terraces + a gold core.
"""
import math
import numpy as np
from shapely.affinity import scale
from shapely.geometry import Point
from shapely.ops import unary_union

import xl
from gen_util import superset_regions

A, B = 500, 320               # ellipse semi-axes (1000 x 640)
PITCH = math.radians(13)      # spiral pitch angle
R = 0.7                       # disc scale length (unit = semi-axis)
CORE = 0.11                   # core radius
LEVELS = [0.14, 0.32, 0.62]   # thresholds of the three terraces
N_STARS = 90                  # gold stars on the dark sky
SEED = 20
STEP = 2.4                    # terrace height
GRID = 0.8                    # sampling (mm)
BASE_T = 9.0
COLOURS = [("#0E1328", "PLA Matte Midnight Blue", "matte"),
           ("#3B3170", "PLA Matte Deep Violet", "matte"),
           ("#8E3B6A", "PLA Matte Dusty Plum", "matte"),
           ("#E2BE6A", "PLA Silk Pale Gold", "silk")]


def main():
    outline = scale(Point(0, 0).buffer(1, quad_segs=64), A, B)
    xs, ys = np.arange(-A, A + GRID, GRID), np.arange(-B, B + GRID, GRID)
    X, Y = np.meshgrid(xs, ys)
    u, v = X / A, Y / B
    r = np.hypot(u, v) + 1e-6
    th = np.arctan2(v, u)
    f = 0.5 * (1 + np.cos(2 * th - np.log(r) / math.tan(PITCH))) * np.exp(-r / R) + 1.4 * np.exp(-(r / CORE) ** 2)
    f[r > 0.985] = -1
    regs = superset_regions(f, xs[0], ys[0], GRID, LEVELS, clip=outline.buffer(-6), min_feat=2.0, min_gap=1.2)
    meta = {"id": "20", "name": "VORTEX", "frame": "The panel as a galaxy seen at an angle",
            "read": "a spiral galaxy", "generator": "tools/flux/gen_xl_vortex.py", "wall": "#cfccc7",
            "print": {"orientation": "face up, one tile per plate (same 4 AMS slots)", "layer_height": 0.2, "walls": 3,
                      "top_bottom": "4 / 4", "infill": "10% gyroid", "supports": "none",
                      "colour_changes": "colour by height: 3 changes per tile"}}
    g = xl.XL("20-vortex", meta, outline, COLOURS,
              grid=([-500, -250, 0, 250, 500], [-320, -320 + 640 / 3, 320 - 640 / 3, 320]))
    prev = None
    for k, reg in enumerate(regs):
        prev = g.add_layer(k + 1, BASE_T + k * STEP, BASE_T + (k + 1) * STEP, reg, min_feat=2.0, support=prev)
    rng = np.random.default_rng(SEED)
    sky = outline.buffer(-14).difference(regs[0].buffer(6))
    stars = []
    while len(stars) < N_STARS:
        p = Point(rng.uniform(-A, A), rng.uniform(-B, B))
        if sky.contains(p) and all(p.distance(q) > 18 for q in stars):
            stars.append(p)
    g.add_layer(3, BASE_T, BASE_T + 1.2, unary_union([p.buffer(rng.uniform(1.3, 2.6)) for p in stars]), min_feat=2.0)
    g.write(detail=[0, 320 - 640 / 3, 220])


if __name__ == "__main__":
    main()
