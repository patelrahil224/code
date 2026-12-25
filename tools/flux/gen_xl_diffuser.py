#!/usr/bin/env python3
"""11 DIFFUSER — the panel as an instrument for the room.

2D quadratic-residue sequence s(i, j) = (i² + j²) mod N on a 25 mm grid, each
well a block of height H0 + DH·s. Seams sit in the 2 mm grooves between blocks.
At ≤ 25 mm depth it diffuses only high frequencies (deepest block ≈ λ/4 → ≳ 7 kHz).
"""
from shapely.geometry import box
from shapely.ops import unary_union

import xl

W, H, CORNER = 1000, 600, 3
N = 7                     # prime of the quadratic-residue sequence
CELL, GROOVE = 25, 2      # grid pitch / groove between blocks (seams run inside it)
H0, DH = 1.2, 1.8         # block height = H0 + DH * s  (max 12 mm)
BASE_T = 9.0
BAND = {0: 1, 1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3}       # s -> colour
COLOURS = [("#2D2E30", "PLA Matte Charcoal", "matte"),
           ("#6E6F70", "PLA Matte Concrete / Grey", "matte"),
           ("#A9A8A3", "PLA Matte Ash Grey", "matte"),
           ("#E2DED4", "PLA Matte Bone White", "matte")]


def main():
    outline = box(-W / 2, -H / 2, W / 2, H / 2).buffer(-CORNER, join_style=2).buffer(CORNER)
    meta = {"id": "11", "name": "DIFFUSER", "frame": "The panel as an instrument for the room",
            "read": "a skyline of blocks, an acoustic panel", "generator": "tools/flux/gen_xl_diffuser.py",
            "wall": "#cfccc6",
            "print": {"orientation": "face up, one tile per plate (same 4 AMS slots)", "layer_height": 0.2, "walls": 3,
                      "top_bottom": "4 / 4", "infill": "10% gyroid", "supports": "none",
                      "colour_changes": "colour by block height band: up to 3 changes per layer, fewer above 6 mm"}}
    g = xl.XL("11-diffuser", meta, outline, COLOURS,
              grid=([-500, -250, 0, 250, 500], [-300, -100, 100, 300]))
    nx, ny = int(W // CELL), int(H // CELL)
    blocks = {}
    for i in range(nx):
        for j in range(ny):
            s = (i * i + j * j) % N
            x0, y0 = -W / 2 + i * CELL + GROOVE / 2, -H / 2 + j * CELL + GROOVE / 2
            blocks.setdefault(s, []).append(box(x0, y0, x0 + CELL - GROOVE, y0 + CELL - GROOVE))
    for s, bl in sorted(blocks.items()):
        g.add_layer(BAND[s], BASE_T, BASE_T + H0 + DH * s, unary_union(bl), min_feat=0.8)
    g.write(detail=[0, -100, 200])


if __name__ == "__main__":
    main()
