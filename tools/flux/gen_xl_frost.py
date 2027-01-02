#!/usr/bin/env python3
"""17 FROST — the panel as frost growing up a window.

Space-colonisation growth (Runions et al.): roots on the bottom edge grow toward
attractor points, each attractor is consumed when a branch reaches it. Branch
width follows the pipe model (∝ descendants^0.4); thick limbs stand taller.
"""
import math
import numpy as np
from scipy.spatial import cKDTree
from shapely.geometry import LineString, box
from shapely.ops import unary_union

import xl

SEED = 17
W, H, CORNER = 720, 960, 3
N_ATTR = 4000                 # attractor points
ROOT_X = [-300.0, 95.0]       # two roots, deliberately asymmetric (mirrored fans read as computer-made)
D_INFL, D_KILL, STEP = 140.0, 6.0, 4.0
W_MIN, W_K, W_MAX = 1.3, 0.75, 9.0   # width = W_MIN + W_K * descendants^0.4
THICK = 2.8                   # limbs at least this wide are the tall white layer
THIN_H, THICK_H = 1.8, 4.0
MARGIN = 14
BASE_T = 9.0
COLOURS = [("#123A52", "PLA Matte Deep Ice / Petrol", "matte"),
           ("#7FC0DC", "PLA Matte Ice Blue", "matte"),
           ("#F8F8F4", "PLA Matte White", "matte")]


def grow(rng):
    x0, x1, y0, y1 = -W / 2 + MARGIN, W / 2 - MARGIN, -H / 2 + MARGIN, H / 2 - MARGIN
    # attractors: denser toward the top (frost thickens where it is coldest)
    pts = []
    while len(pts) < N_ATTR:
        p = rng.uniform([x0, y0], [x1, y1])
        if rng.uniform() < 0.35 + 0.65 * (p[1] - y0) / (y1 - y0):
            pts.append(p)
    attr = np.array(pts)
    nodes = [np.array([x, y0]) for x in ROOT_X]
    parent = [-1] * len(nodes)
    for _ in range(600):
        if len(attr) == 0:
            break
        tree = cKDTree(np.array(nodes))
        d, idx = tree.query(attr, distance_upper_bound=D_INFL)
        grow_dir = {}
        for a, (dd, i) in enumerate(zip(d, idx)):
            if np.isfinite(dd):
                v = (attr[a] - nodes[i]) / (dd + 1e-9)
                grow_dir[i] = grow_dir.get(i, 0) + v
        if not grow_dir:
            break
        for i, v in grow_dir.items():
            v = v / (np.linalg.norm(v) + 1e-9) + rng.normal(0, 0.08, 2)
            nodes.append(nodes[i] + STEP * v / np.linalg.norm(v))
            parent.append(i)
        tree = cKDTree(np.array(nodes))
        hit = tree.query_ball_point(attr, D_KILL)
        attr = attr[[len(h) == 0 for h in hit]]
    return np.array(nodes), parent


def main():
    rng = np.random.default_rng(SEED)
    nodes, parent = grow(rng)
    desc = np.ones(len(nodes))
    for i in range(len(nodes) - 1, -1, -1):
        if parent[i] >= 0:
            desc[parent[i]] += desc[i]
    thin, thick = [], []
    for i, p in enumerate(parent):
        if p < 0:
            continue
        w = min(W_MAX, W_MIN + W_K * desc[i] ** 0.4)
        seg = LineString([tuple(nodes[p]), tuple(nodes[i])]).buffer(w / 2, cap_style=1)
        (thick if w >= THICK else thin).append(seg)
    outline = box(-W / 2, -H / 2, W / 2, H / 2).buffer(-CORNER, join_style=2).buffer(CORNER)
    field = outline.buffer(-MARGIN + 2)
    thick_g = unary_union(thick).intersection(field)
    allb = unary_union(thin + thick).buffer(0.45).buffer(-0.45).intersection(field)   # close tiny gaps between twigs
    thin_g = allb.difference(thick_g)
    meta = {"id": "17", "name": "FROST", "frame": "The panel as frost growing up a window",
            "read": "frost, coral, a tree of ice", "generator": "tools/flux/gen_xl_frost.py", "wall": "#D3C8B8", "studio": {"furniture": "walnut"},
            "print": {"orientation": "face up, one tile per plate (same 3 AMS slots)", "layer_height": 0.2, "walls": 3,
                      "top_bottom": "4 / 4", "infill": "10% gyroid", "supports": "none",
                      "colour_changes": "twigs and limbs share 9 layers (≤ 2 changes each), then white only"}}
    g = xl.XL("17-frost", meta, outline, COLOURS,
              grid=([-360, -120, 120, 360], [-480, -240, 0, 240, 480]))
    g.add_layer(1, BASE_T, BASE_T + THIN_H, thin_g, min_feat=1.0, group="branches")
    g.add_layer(2, BASE_T, BASE_T + THICK_H, thick_g, min_feat=1.2, group="branches")
    g.write(detail=[-120, -240, 220])
    print(f"   {len(nodes)} nodes")


if __name__ == "__main__":
    main()
