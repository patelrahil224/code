#!/usr/bin/env python3
"""14 RIBBON — the panel as one brushstroke of wind.

Four ribbons along cubic splines, stacked like cut paper (each 3 mm above the one
before, in drawing order). There is no background: the outline IS the ribbons.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from shapely.geometry import Polygon
from shapely.ops import unary_union

import xl

# control points (x, y) and width of each ribbon, bottom -> top
RIBBONS = [
    ([(-480, -200), (-250, -70), (0, -150), (250, 30), (480, -50)], 110),
    ([(-480, -40), (-230, -210), (40, -20), (270, 160), (480, 205)], 92),
    ([(-480, 175), (-240, 50), (10, 125), (230, -110), (480, -215)], 82),
    ([(-480, 40), (-200, 205), (60, 45), (290, -45), (480, 95)], 72),
]
LAYER_H = 3.0
END_TAPER = 0.55             # width at the ends relative to the middle
BASE_T = 9.0
COLOURS = [("#F6DCA8", "PLA Matte Sand / Cream", "matte"),
           ("#F0A057", "PLA Matte Mandarin / Apricot", "matte"),
           ("#D24A3A", "PLA Matte Scarlet / Coral", "matte"),
           ("#54203F", "PLA Matte Plum", "matte")]


def ribbon(ctrl, width):
    P = np.array(ctrl, float)
    t = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    cs = CubicSpline(t, P, bc_type="natural")
    s = np.linspace(0, t[-1], 600)
    c = cs(s); d = cs(s, 1)
    n = np.stack([-d[:, 1], d[:, 0]], 1) / np.hypot(d[:, 0], d[:, 1])[:, None]
    u = s / t[-1]
    w = width * (END_TAPER + (1 - END_TAPER) * np.sin(np.pi * u) ** 0.6) / 2
    return Polygon(np.vstack([c + n * w[:, None], (c - n * w[:, None])[::-1]])).buffer(0)


def main():
    feet = [ribbon(c, w) for c, w in RIBBONS]
    outline = unary_union(feet)
    assert outline.geom_type == "Polygon", "ribbons must form one connected piece"
    outline = outline.buffer(0.5).buffer(-0.5)
    # bodies top-down: each ribbon keeps what no higher ribbon covers; slivers join a neighbour
    bodies, cover = {}, Polygon()
    for k in range(len(feet) - 1, -1, -1):
        region = feet[k].difference(cover)
        b = region.buffer(-0.6).buffer(0.6).intersection(region)
        left = region.difference(b)
        for piece in getattr(left, "geoms", [left]):
            if piece.is_empty or piece.geom_type != "Polygon":
                continue
            hosts = [j for j in bodies if bodies[j].buffer(0.05).intersects(piece)]
            if hosts:
                bodies[hosts[0]] = unary_union([bodies[hosts[0]], piece])
                cover = unary_union([cover, piece])        # the piece is taken: lower ribbons must not claim it
            else:
                b = unary_union([b, piece])
        bodies[k] = b
        cover = unary_union([cover, b])
    # where two ribbons nearly touch, the closed outline has slab but no ribbon: fill with a touching ribbon
    for piece in getattr(outline.difference(unary_union(list(bodies.values()))), "geoms", []):
        if piece.geom_type == "Polygon" and piece.area > 0.001:
            k = max(bodies, key=lambda j: bodies[j].buffer(0.05).intersection(piece.buffer(0.05)).area)
            bodies[k] = unary_union([bodies[k], piece])
    meta = {"id": "14", "name": "RIBBON", "frame": "The panel as one brushstroke of wind",
            "read": "flowing ribbons, a brushstroke", "generator": "tools/flux/gen_xl_ribbon.py", "wall": "#BFC9C1", "studio": {"furniture": "oak"},
            "print": {"orientation": "face up, one tile per plate (same 4 AMS slots)", "layer_height": 0.2, "walls": 3,
                      "top_bottom": "4 / 4", "infill": "10% gyroid", "supports": "none",
                      "colour_changes": "colour by ribbon: ≤ 3 changes per layer while two ribbons overlap a tile"}}
    g = xl.XL("14-ribbon", meta, outline, COLOURS,
              grid=([-500, -250, 0, 250, 500], [-280, -280 + 560 / 3, 280 - 560 / 3, 280]))
    for k in range(len(feet)):
        g.add_layer(k, BASE_T, BASE_T + LAYER_H * (k + 1), bodies[k], min_feat=1.2, group="ribbons")
    g.write(detail=[0, -280 + 560 / 3, 220])


if __name__ == "__main__":
    main()
