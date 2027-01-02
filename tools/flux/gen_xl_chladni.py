#!/usr/bin/env python3
"""16 CHLADNI — the panel as sound made visible.

Square plate mode f = cos(nπx)cos(mπy) + cos(mπx)cos(nπy) (symmetric degenerate pair). The nodal
lines f = 0, where sand gathers, stand as bold gold ridges; finer and lower gold contours of |f| echo
them toward the antinodes, like the thinning sand around a real figure.
"""
import math
import numpy as np
from shapely.geometry import LineString, box
from shapely.ops import unary_union
from skimage import measure

import xl
from gen_util import polys_of

S = 960
MODE = (13, 9)               # (n, m), symmetric (sum) form: round 1 (7, 3) too sparse; round 2 difference form's forced diagonal read as a scratch
MARGIN = 24                  # plain black border
ECHO = [(0.0, 4.4, 2.4), (0.34, 2.0, 1.6), (0.74, 1.4, 1.2), (1.22, 1.0, 0.8)]   # (|f|, line width, height) mm
BASE_T = 9.0
STEP = 0.4
COLOURS = [("#16181D", "PLA Matte Black", "matte"),
           ("#E0AE4C", "PLA Silk Gold", "metal")]


def main():
    outline = box(-S / 2, -S / 2, S / 2, S / 2)
    # seams are offset 10 mm from the centre lines: x = 0 and y = 0 are nodal lines of this mode,
    # a seam there would split a groove lengthwise
    meta = {"id": "16", "name": "CHLADNI", "frame": "The panel as sound made visible",
            "read": "a symmetrical gold pattern, sound waves made visible", "generator": "tools/flux/gen_xl_chladni.py",
            "wall": "#B9AD9C", "studio": {"furniture": "walnut"},
            "print": {"orientation": "face up, one tile per plate", "layer_height": 0.2, "walls": 3,
                      "top_bottom": "4 / 4", "infill": "10% gyroid", "supports": "none",
                      "colour_changes": "one change at 9 mm: everything above the slab is gold"}}
    g = xl.XL("16-chladni", meta, outline, COLOURS, grid=([-480, -235, 10, 245, 480], [-480, -235, 10, 245, 480]))
    n, m = MODE
    L = S / 2 - MARGIN
    t = np.arange(-L, L + STEP / 2, STEP)
    X, Y = np.meshgrid(t, t)
    u, v = (X + L) / (2 * L), (Y + L) / (2 * L)
    f = np.cos(n * np.pi * u) * np.cos(m * np.pi * v) + np.cos(m * np.pi * u) * np.cos(n * np.pi * v)
    field = box(-L, -L, L, L)
    taken = None
    for lvl, w, h in ECHO:
        lines = []
        for iso in ({lvl, -lvl}):
            for c in measure.find_contours(f, iso):
                if len(c) > 3:
                    lines.append(LineString([(-L + q[1] * STEP, -L + q[0] * STEP) for q in c]).simplify(0.05))
        g_ = unary_union([ln.buffer(w / 2, cap_style=1) for ln in lines]).intersection(field)
        if taken is not None:                      # a finer line stops 1 mm short of a bolder one
            g_ = g_.difference(taken.buffer(1.0))
        g_ = unary_union([p for p in polys_of(g_.buffer(-0.45).buffer(0.45)) if p.area > 12])
        taken = g_ if taken is None else unary_union([taken, g_])
        g.add_layer(1, BASE_T, BASE_T + h, g_, min_feat=0.8)
    g.write(detail=[10, 10, 200])


if __name__ == "__main__":
    main()
