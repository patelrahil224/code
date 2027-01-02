#!/usr/bin/env python3
"""19 CELLS — the panel as living tissue under a microscope.

Poisson-disk seeds, Voronoi cells inside a circle, each cell a dome (homothetic
rings) separated by grout. The tiles are cut ALONG the grout (jigsaw): every cell
belongs whole to one tile, so the seams disappear into lines that are already there.
"""
import math
import numpy as np
import shapely
import trimesh
from shapely.geometry import MultiPoint, Point, box
from shapely.ops import unary_union

import xl

SEED = 19
R = 480                       # circle radius (Ø 960)
SPACING = 44                  # Poisson-disk spacing (cell size)
GROUT = 3.0                   # grout width (seams run along its middle)
EDGE_H, DOME_H = 1.0, (3.5, 6.5)   # wall at the cell edge; dome height range (by cell size)
RINGS = [1.0, 0.96, 0.88, 0.76, 0.6, 0.4, 0.2]
TILE_GRID = 160               # jigsaw: cells are assigned to 160 mm squares by centroid
GRID_OFFSETS = [0, 20, 40, 60, 80, 100, 120, 140]   # tried in order
BASE_T = 9.0
COLOURS = [("#2B2A28", "PLA Matte Charcoal", "matte"),
           ("#1C7C7D", "PLA Matte Teal", "matte"),
           ("#9CC08F", "PLA Matte Sage", "matte"),
           ("#F6D9A0", "PLA Matte Sand", "matte")]


def poisson(rng, r, k=30):
    cell = r / math.sqrt(2)
    n = int(2 * R / cell) + 2
    grid = -np.ones((n, n), int)
    pts, active = [], []
    def gi(p): return int((p[0] + R) / cell), int((p[1] + R) / cell)
    p0 = np.array([0.0, 0.0]); pts.append(p0); active.append(0); grid[gi(p0)] = 0
    while active:
        i = active[rng.integers(len(active))]
        for _ in range(k):
            a, d = rng.uniform(0, 2 * math.pi), rng.uniform(r, 2 * r)
            q = pts[i] + d * np.array([math.cos(a), math.sin(a)])
            if np.hypot(*q) > R - 6:
                continue
            x, y = gi(q)
            ok = True
            for xx in range(max(0, x - 2), min(n, x + 3)):
                for yy in range(max(0, y - 2), min(n, y + 3)):
                    j = grid[xx, yy]
                    if j >= 0 and np.hypot(*(pts[j] - q)) < r:
                        ok = False
            if ok:
                pts.append(q); active.append(len(pts) - 1); grid[x, y] = len(pts) - 1
                break
        else:
            active.remove(i)
    return np.array(pts)


def dome(cell_in, h):
    cell_in = shapely.geometry.polygon.orient(cell_in.simplify(0.3), 1.0)
    ring0 = np.array(cell_in.exterior.coords)[:-1]
    c = np.array(cell_in.centroid.coords[0])
    n = len(ring0)
    pts = [(x, y, BASE_T) for x, y in ring0]
    for s in RINGS:
        z = BASE_T + EDGE_H + (h - EDGE_H) * math.sqrt(max(0.0, 1 - s * s))
        pts += [(c[0] + s * (x - c[0]), c[1] + s * (y - c[1]), z) for x, y in ring0]
    pts.append((c[0], c[1], BASE_T + h))
    faces = [list(range(n))[::-1]]                       # bottom
    for r in range(len(RINGS)):                          # wall + dome bands
        a, b = r * n, (r + 1) * n
        for k in range(n):
            k2 = (k + 1) % n
            faces.append([a + k, a + k2, b + k2, b + k])
    top = len(RINGS) * n
    apex = len(pts) - 1
    for k in range(n):
        faces.append([top + k, top + (k + 1) % n, apex])
    tri = [f for f in faces if len(f) == 3] + [[f[0], f[i], f[i + 1]] for f in faces if len(f) > 3 for i in range(1, len(f) - 1)]
    if trimesh.Trimesh(pts, tri, process=False).volume > 0:
        faces = [f[::-1] for f in faces]
    return pts, faces


def main():
    rng = np.random.default_rng(SEED)
    seeds = poisson(rng, SPACING)
    circle = Point(0, 0).buffer(R, quad_segs=90)
    vor = shapely.voronoi_polygons(MultiPoint(seeds), extend_to=box(-2 * R, -2 * R, 2 * R, 2 * R))
    cells = [v.intersection(circle) for v in vor.geoms]
    cells = [c for c in cells if c.area > 50]
    # jigsaw tiles: whole cells grouped by the grid square that holds their centroid; the grid
    # origin is shifted until every seam can carry its dowels and key
    for off in GRID_OFFSETS:
        groups = {}
        for c in cells:
            p = c.centroid
            groups.setdefault((math.floor((p.x + off) / TILE_GRID), math.floor((p.y + off) / TILE_GRID)), []).append(c)
        tiles = [unary_union(g) for g in groups.values()]
        try:
            probe = xl.XL("19-cells", {"generator": ""}, circle, COLOURS, tiles=tiles)
        except AssertionError:
            continue
        probe.place_hardware()
        if not probe.unjoined():
            break
    else:
        raise SystemExit("no jigsaw grid offset joins every seam")
    print(f"   jigsaw grid offset {off} mm")
    meta = {"id": "19", "name": "CELLS", "frame": "The panel as living tissue under a microscope",
            "read": "cells, pebbles, a honeycomb of domes", "generator": "tools/flux/gen_xl_cells.py", "wall": "#B9744F", "studio": {"furniture": "walnut"},
            "print": {"orientation": "face up, one tile per plate (same 4 AMS slots)", "layer_height": 0.16, "walls": 3,
                      "top_bottom": "5 / 4", "infill": "10% gyroid", "supports": "none",
                      "colour_changes": "cells of up to 3 colours share each tile's dome layers (≤ 3 changes per layer)"}}
    g = xl.XL("19-cells", meta, circle, COLOURS, tiles=tiles)
    amin, amax = min(c.area for c in cells), max(c.area for c in cells)
    for c in cells:
        inner = c.buffer(-GROUT / 2, join_style=2)
        if inner.is_empty or inner.area < 60:
            continue
        x = c.centroid.x
        t = (x + R) / (2 * R) + rng.normal(0, 0.03)
        col = 1 if t < 0.36 else 2 if t < 0.66 else 3
        h = DOME_H[0] + (DOME_H[1] - DOME_H[0]) * (c.area - amin) / (amax - amin + 1e-9)
        g.add_mesh(col, *dome(inner, h), tile=g.tile_of(tuple(c.representative_point().coords[0])))
    g.write(detail=[0, 0, 220])


if __name__ == "__main__":
    main()
