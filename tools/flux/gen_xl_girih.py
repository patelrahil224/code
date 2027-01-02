#!/usr/bin/env python3
"""12 GIRIH — the panel as a window onto an infinite pattern.

Hankin's "polygons in contact": on the 4.8.8 (octagon + square) tiling, two rays
leave every edge midpoint at the contact angle THETA; where neighbouring rays meet
they stop. The rays become raised strapwork; the fields between are coloured by
the polygon they sit in (stars in octagons = lapis ground, square centres = ochre,
the rest turquoise). Cut to an octagonal window with a strap rim.
"""
import math
import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

import xl

FLATS = 920                   # octagon window across flats (corners 996 mm)
SIDE = 56.0                   # side of the tiling's octagons and squares
THETA = 67.5                  # Hankin contact angle (deg)
STRAP_W, STRAP_H = 7.0, 3.5   # strapwork width / height
RIM_W = 12.0                  # strap rim around the window
FIELD_H = 1.2                 # coloured fields
BASE_T = 9.0
COLOURS = [("#1B3A86", "PLA Matte Lapis / Navy Blue", "matte"),
           ("#1FA9A2", "PLA Matte Turquoise", "matte"),
           ("#EBA32B", "PLA Matte Ochre", "matte"),
           ("#F6EFDD", "PLA Matte Ivory White", "matte")]


def reg_poly(c, n, side, rot):
    R = side / (2 * math.sin(math.pi / n))
    return [(c[0] + R * math.cos(rot + 2 * math.pi * k / n), c[1] + R * math.sin(rot + 2 * math.pi * k / n)) for k in range(n)]


def hankin(poly, theta):
    """Segments of Hankin's construction inside one convex polygon (CCW)."""
    n = len(poly)
    segs = []
    mids, dirs = [], []
    for k in range(n):
        a, b = np.array(poly[k]), np.array(poly[(k + 1) % n])
        e = (b - a) / np.linalg.norm(b - a)
        mids.append((a + b) / 2)
        dirs.append(e)
    t = math.radians(theta)
    rot = lambda v, a: np.array([v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a)])  # noqa: E731
    for k in range(n):
        k2 = (k + 1) % n
        # ray from edge k toward vertex k+1, ray from edge k+1 back toward vertex k+1 (both inward)
        r1 = rot(dirs[k], t)
        r2 = rot(-dirs[k2], -t)
        A = np.array([r1, -r2]).T
        s = np.linalg.solve(A, mids[k2] - mids[k])
        X = mids[k] + s[0] * r1
        segs += [LineString([tuple(mids[k]), tuple(X)]), LineString([tuple(X), tuple(mids[k2])])]
    return segs


def main():
    R_out = FLATS / 2 / math.cos(math.pi / 8)
    outline = Polygon(reg_poly((0, 0), 8, 2 * R_out * math.sin(math.pi / 8), math.pi / 8))
    P = SIDE * (1 + math.sqrt(2))               # octagon centre spacing
    segs, octs, sqs = [], [], []
    n = int(FLATS / P) + 3
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            oc = (i * P, j * P)
            o = reg_poly(oc, 8, SIDE, math.pi / 8)
            q = reg_poly((oc[0] + P / 2, oc[1] + P / 2), 4, SIDE, math.pi / 4)
            if Point(oc).distance(outline) > P:
                continue
            octs.append(Polygon(o)); sqs.append(Polygon(q))
            segs += hankin(o, THETA) + hankin(q, THETA)
    window = outline.buffer(-RIM_W, join_style=2)
    straps = unary_union([s.buffer(STRAP_W / 2, cap_style=2, join_style=2) for s in segs]).intersection(window)
    rim = outline.difference(window)
    strap = unary_union([straps, rim]).buffer(0.8).buffer(-0.8).intersection(outline)   # close wedges < 1.6 mm
    fields = window.difference(strap)
    tur, och = [], []
    for f in getattr(fields, "geoms", [fields]):
        c = f.representative_point()
        in_oct = any(o.contains(c) and Point(o.centroid).distance(c) < SIDE * 0.55 for o in octs)
        in_sq = any(q.contains(c) and Point(q.centroid).distance(c) < SIDE * 0.35 for q in sqs)
        if in_oct:
            continue                      # stars show the lapis ground
        (och if in_sq else tur).append(f)
    meta = {"id": "12", "name": "GIRIH", "frame": "The panel as a window onto an infinite pattern",
            "read": "an Islamic star pattern", "generator": "tools/flux/gen_xl_girih.py", "wall": "#C4B49C", "studio": {"furniture": "walnut"},
            "print": {"orientation": "face up, one tile per plate (same 4 AMS slots)", "layer_height": 0.2, "walls": 3,
                      "top_bottom": "4 / 4", "infill": "10% gyroid", "supports": "none",
                      "colour_changes": "fields (1.2 mm) then strapwork: ≤ 3 changes per layer over 6 layers, then ivory only"}}
    g = xl.XL("12-girih", meta, outline, COLOURS,
              grid=([-460, -230, 0, 230, 460], [-460, -230, 0, 230, 460]))
    stars = window.difference(strap).difference(unary_union(tur + och))
    # fields, stars and strap tile the window together (group "plane"): slivers go to a neighbour
    g.add_layer(0, BASE_T, BASE_T + FIELD_H, stars, min_feat=1.0, group="plane")
    g.add_layer(1, BASE_T, BASE_T + FIELD_H, unary_union(tur), min_feat=1.0, group="plane")
    g.add_layer(2, BASE_T, BASE_T + FIELD_H, unary_union(och), min_feat=1.0, group="plane")
    g.add_layer(3, BASE_T, BASE_T + FIELD_H, strap, min_feat=1.0, group="plane")
    g.add_layer(3, BASE_T + FIELD_H, BASE_T + STRAP_H, strap, min_feat=1.0)
    g.write(detail=[0, 0, 220])


if __name__ == "__main__":
    main()
