#!/usr/bin/env python3
"""18 METAMORPH — the panel as evolution in one glance.

24 × 18 raised tiles on a 40 mm grid. Across x the superellipse exponent goes
8 (square) → 2 (circle) → 0.7 (four-point star); up y the shape turns 0 → 45°;
height rises along the diagonal. Seams every 240 mm fall in the 8 mm gaps.
"""
import math
import numpy as np
from shapely.affinity import rotate
from shapely.geometry import Polygon, box

import xl

W, H, CORNER = 960, 720, 3
SEED = 18
PITCH, HALF = 40, 16          # grid pitch; shape half-size (gap >= 8 mm)
Z_MIN, Z_MAX = 2.0, 8.0       # tile height range
BASE_T = 9.0
COLOURS = [("#F3ECDD", "PLA Matte Bone White", "matte"),
           ("#1C3263", "PLA Matte Navy", "matte"),
           ("#16868A", "PLA Matte Teal", "matte"),
           ("#84D6BC", "PLA Matte Mint", "matte")]


def exponent(u):
    if u < 0.5:
        return math.exp(math.log(8) + (math.log(2) - math.log(8)) * u / 0.5)
    return math.exp(math.log(2) + (math.log(0.7) - math.log(2)) * (u - 0.5) / 0.5)


def superellipse(n, a, k=144):
    pts = []
    for t in np.linspace(0, 2 * math.pi, k, endpoint=False):
        c, s = math.cos(t), math.sin(t)
        pts.append((a * math.copysign(abs(c) ** (2 / n), c), a * math.copysign(abs(s) ** (2 / n), s)))
    return Polygon(pts).buffer(0)


def main():
    outline = box(-W / 2, -H / 2, W / 2, H / 2).buffer(-CORNER, join_style=2).buffer(CORNER)
    meta = {"id": "18", "name": "METAMORPH", "frame": "The panel as evolution in one glance",
            "read": "squares turning into circles turning into stars", "generator": "tools/flux/gen_xl_metamorph.py",
            "wall": "#D2C3AE", "studio": {"furniture": "walnut"},
            "print": {"orientation": "face up, one tile per plate (same 4 AMS slots)", "layer_height": 0.2, "walls": 3,
                      "top_bottom": "4 / 4", "infill": "12% gyroid", "supports": "none",
                      "colour_changes": "colour by column band: ≤ 3 changes per layer over ≤ 40 layers"}}
    g = xl.XL("18-metamorph", meta, outline, COLOURS,
              grid=([-480, -240, 0, 240, 480], [-360, -120, 120, 360]))
    nx, ny = int(W // PITCH), int(H // PITCH)
    rng = np.random.default_rng(SEED)
    for i in range(nx):
        for j in range(ny):
            u, v = i / (nx - 1), j / (ny - 1)
            cx, cy = -W / 2 + (i + 0.5) * PITCH, -H / 2 + (j + 0.5) * PITCH
            shp = rotate(superellipse(exponent(u), HALF), 45 * v, origin=(0, 0))
            x0, y0, x1, y1 = shp.bounds                         # keep the rotated extent within HALF
            k = HALF / max(-x0, -y0, x1, y1)
            shp = shp if k >= 1 else Polygon([(x * k, y * k) for x, y in shp.exterior.coords])
            shp = shp.buffer(-0.6).buffer(0.6)                 # star tips >= 1.2 mm
            shp = Polygon([(x + cx, y + cy) for x, y in shp.exterior.coords])
            # colour: navy -> teal -> mint, dithered across each transition (hard bands cut the morph into panels)
            c = 1 + min(2, max(0, int(3 * (i + 0.5) / nx + rng.normal(0, 0.22))))
            z = Z_MIN + (Z_MAX - Z_MIN) * (u + v) / 2
            g.add_layer(c, BASE_T, BASE_T + round(z / 0.2) * 0.2, shp, min_feat=1.0)
    g.write(detail=[0, -120, 200])


if __name__ == "__main__":
    main()
