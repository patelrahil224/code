#!/usr/bin/env python3
"""13 FACET — the panel as a moon whose phase is set by the light in your room.

12 mm square facets. Inside the moon each facet's slope copies the compressed
normal of a cratered sphere (a bas-relief normal map); the sky facets carry a
tiny random tilt (glitter). Ivory moon on a midnight sky with single-facet
stars; its phase and craters exist only in light.
Seams lie on facet boundaries, where every facet already steps.
"""
import math
import numpy as np
import manifold3d as mf
import trimesh
from shapely.geometry import box

import xl

SEED = 5
S = 960                      # square
F = 8                        # facet size (120 x 120 facets)
MOON_C, MOON_R = (-40.0, 40.0), 330.0
MAX_SLOPE = math.radians(34)  # steepest facet (sphere limb)
SKY_SLOPE = math.radians(1.2)  # a calm sky: barely any glitter
Z_TOP = 0.6                  # lowest facet corner above the slab
BASE_T = 9.0
N_CRATERS = 11
N_STARS = 110                 # single ivory facets in the sky
COLOURS = [("#18233F", "PLA Matte Dark Blue", "matte"),
           ("#F6EEDD", "PLA Matte Ivory White", "matte")]


def facet(x0, y0, gx, gy, e=0.005):
    """Prism on [x0, x0+F]² with a planar top of gradient (gx, gy)."""
    h = F / 2
    zc = BASE_T + Z_TOP + (abs(gx) + abs(gy)) * h
    # e: facets overlap by 5 µm, a volumetric union, not face-to-face contact
    corners = [(x0 - e, y0 - e), (x0 + F + e, y0 - e), (x0 + F + e, y0 + F + e), (x0 - e, y0 + F + e)]
    top = [(x, y, zc + gx * (x - x0 - h) + gy * (y - y0 - h)) for x, y in corners]
    pts = [(x, y, BASE_T) for x, y in corners] + top
    faces = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    tri = [[f[0], f[1], f[2]] for f in faces] + [[f[0], f[2], f[3]] for f in faces]
    if trimesh.Trimesh(pts, tri, process=False).volume > 0:
        faces = [f[::-1] for f in faces]          # OpenSCAD: clockwise seen from outside
    return pts, faces


def main():
    rng = np.random.default_rng(SEED)
    outline = box(-S / 2, -S / 2, S / 2, S / 2)
    meta = {"id": "13", "name": "FACET", "frame": "The panel as a moon whose phase is set by the light in your room",
            "read": "a cratered moon over a night sky", "generator": "tools/flux/gen_xl_facet.py",
            "wall": "#C9BBA6", "studio": {"furniture": "walnut", "light": {"rake": 0.42, "sky": 0.7}},
            "print": {"orientation": "face up, one tile per plate", "layer_height": 0.12, "walls": 3,
                      "top_bottom": "5 / 4", "infill": "10% gyroid", "supports": "none",
                      "note": "fine layers make the facet slopes smooth; two colours side by side above the slab",
                      "colour_changes": "1 per layer over the facet layers, on tiles that hold both moon and sky"}}
    g = xl.XL("13-facet", meta, outline, COLOURS, grid=([-480, -240, 0, 240, 480], [-480, -240, 0, 240, 480]),
              part_opts={0: {"taper_ok": 0.5}, 1: {"taper_ok": 0.06}})
    # thin-feature check below the lowest facet top (9.6 mm): sloped tops are thin in slices by design.
    # colour 0 starts at z = 0, colour 1 at z = 9, hence the two fractions for the same height
    per_tile = {}
    craters = []
    for _ in range(N_CRATERS):
        a, r = rng.uniform(0, 2 * math.pi), MOON_R * math.sqrt(rng.uniform(0, 0.8))
        craters.append((MOON_C[0] + r * math.cos(a), MOON_C[1] + r * math.sin(a), 36 + 66 * rng.random() ** 1.8))
    n = S // F
    stars = set()
    while len(stars) < N_STARS:
        q = (int(rng.integers(2, n - 2)), int(rng.integers(2, n - 2)))
        x, y = -S / 2 + (q[0] + 0.5) * F - MOON_C[0], -S / 2 + (q[1] + 0.5) * F - MOON_C[1]
        if math.hypot(x, y) > MOON_R + 30 and all(abs(q[0] - a) + abs(q[1] - b) > 4 for a, b in stars):
            stars.add(q)
    for i in range(n):
        for j in range(n):
            x0, y0 = -S / 2 + i * F, -S / 2 + j * F
            cx, cy = x0 + F / 2 - MOON_C[0], y0 + F / 2 - MOON_C[1]
            d = math.hypot(cx, cy)
            if d < MOON_R:
                nx, ny = cx / MOON_R, cy / MOON_R             # sphere normal (x, y)
                for kx, ky, kr in craters:                    # bowls tilt the normal toward their centre
                    dx, dy = x0 + F / 2 - kx, y0 + F / 2 - ky
                    dd = math.hypot(dx, dy)
                    if dd < kr:
                        w = math.sin(math.pi * dd / kr) * 0.95
                        nx -= w * dx / (dd + 1e-9); ny -= w * dy / (dd + 1e-9)
                    elif dd < kr * 1.25:                      # raised rim
                        w = 0.7 * math.sin(math.pi * (dd - kr) / (0.25 * kr))
                        nx += w * dx / dd; ny += w * dy / dd
                m = math.hypot(nx, ny)
                if m > 0.98:
                    nx, ny = nx / m * 0.98, ny / m * 0.98
                # top gradient = -(normal xy), compressed into MAX_SLOPE
                gx, gy = -math.tan(MAX_SLOPE) * nx, -math.tan(MAX_SLOPE) * ny   # dome: falls away from the centre
                col = 1
            else:
                col = 1 if (i, j) in stars else 0
                a = rng.uniform(0, 2 * math.pi)
                gx, gy = math.tan(SKY_SLOPE) * math.cos(a), math.tan(SKY_SLOPE) * math.sin(a)
                if not col and any((i + p, j + q) in stars for p in (-1, 0, 1) for q in (-1, 0, 1)):
                    gx = gy = 0.0        # calm cells around a star: equal tops, so they join cleanly at its corners
            per_tile.setdefault(g.tile_of((x0 + F / 2, y0 + F / 2)), {0: [], 1: []})[col].append(facet(x0, y0, gx, gy))
    # union each tile's facets into ONE closed mesh (robust: overlapping, not face-touching) and
    # clip it to the exact tile footprint, so nothing pokes past the tile edge
    def solid(fl):
        ms = [mf.Manifold(mf.Mesh(vert_properties=np.asarray(pts, np.float32),
                                  tri_verts=np.asarray([[f[0], f[2], f[1]] for f in fc] + [[f[0], f[3], f[2]] for f in fc], np.uint32)))
              for pts, fc in fl]
        return mf.Manifold.batch_boolean(ms, mf.OpType.Add) if ms else mf.Manifold()

    for t, cols in per_tile.items():
        light = solid(cols[1])
        x0_, y0_, x1_, y1_ = g.tiles[t].bounds
        clip = mf.Manifold.cube([x1_ - x0_ - 0.04, y1_ - y0_ - 0.04, 40]).translate([x0_ + 0.02, y0_ + 0.02, 0])
        for c, body in ((0, solid(cols[0]) - light), (1, light)):      # ivory wins the 5 µm overlaps
            if body.is_empty():
                continue
            mesh = (body ^ clip).to_mesh()
            pts = [tuple(map(float, v[:3])) for v in mesh.vert_properties]
            faces = [[int(a), int(c_), int(b)] for a, b, c_ in mesh.tri_verts]      # manifold CCW -> OpenSCAD CW
            g.add_mesh(c, pts, faces, tile=t)
    g.write(detail=[0, 0, 200])


if __name__ == "__main__":
    main()
