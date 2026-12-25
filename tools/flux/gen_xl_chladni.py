#!/usr/bin/env python3
"""16 CHLADNI — the panel as sound made visible.

Nodal lines of a square plate, cos(nπx)cos(mπy) + cos(mπx)cos(nπy) = 0 (symmetric degenerate pair), engraved
GROOVE_D deep into a black plate with gold at the bottom (where sand would gather).
"""
import math
import numpy as np
from shapely.geometry import LineString, box
from shapely.ops import unary_union
from skimage import measure

import xl

S = 960
MODE = (13, 9)               # (n, m), symmetric (sum) form: round 1 (7, 3) too sparse; round 2 difference form's forced diagonal read as a scratch
MARGIN = 24                  # plain black border
GROOVE_W = 3.2
TOP_T = 3.0                  # black layer above the slab (grooves cut into it)
GOLD_T = 0.8                 # gold at the groove bottom
BASE_T = 9.0
STEP = 0.4
COLOURS = [("#151515", "PLA Matte Black", "matte"),
           ("#C9A24A", "PLA Silk Gold", "silk")]


def main():
    outline = box(-S / 2, -S / 2, S / 2, S / 2)
    # seams are offset 10 mm from the centre lines: x = 0 and y = 0 are nodal lines of this mode,
    # a seam there would split a groove lengthwise
    meta = {"id": "16", "name": "CHLADNI", "frame": "The panel as sound made visible",
            "read": "a symmetrical gold pattern, sound waves", "generator": "tools/flux/gen_xl_chladni.py",
            "wall": "#d6d2ca",
            "print": {"orientation": "face up, one tile per plate", "layer_height": 0.2, "walls": 3,
                      "top_bottom": "4 / 4", "infill": "10% gyroid", "supports": "none",
                      "colour_changes": "gold only on layers 9.0–9.8 mm: 4 layers with one change each"}}
    g = xl.XL("16-chladni", meta, outline, COLOURS, grid=([-480, -235, 10, 245, 480], [-480, -235, 10, 245, 480]))
    n, m = MODE
    L = S / 2 - MARGIN
    t = np.arange(-L, L + STEP / 2, STEP)
    X, Y = np.meshgrid(t, t)
    u, v = (X + L) / (2 * L), (Y + L) / (2 * L)
    f = np.cos(n * np.pi * u) * np.cos(m * np.pi * v) + np.cos(m * np.pi * u) * np.cos(n * np.pi * v)
    lines = []
    for c in measure.find_contours(f, 0.0):
        if len(c) > 3:
            lines.append(LineString([(-L + q[1] * STEP, -L + q[0] * STEP) for q in c]).simplify(0.05))
    field = box(-L, -L, L, L)
    grooves = unary_union([ln.buffer(GROOVE_W / 2, cap_style=1) for ln in lines]).intersection(field.buffer(-1))
    # black plate and gold groove floor tile the plane together over 9.0–9.8 mm (group "plate"):
    # the black above the gold is a separate layer so the grooves stay open
    g.add_layer(0, BASE_T, BASE_T + GOLD_T, outline.difference(grooves), min_feat=0.8, group="plate")
    g.add_layer(1, BASE_T, BASE_T + GOLD_T, grooves, min_feat=0.8, group="plate")
    g.add_layer(0, BASE_T + GOLD_T, BASE_T + TOP_T, outline.difference(grooves), min_feat=0.8)
    g.write(detail=[10, 10, 200])


if __name__ == "__main__":
    main()
