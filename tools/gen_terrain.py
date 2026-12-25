#!/usr/bin/env python3
"""04 TERRAIN — an atoll: lagoon at the centre, a mountain ring whose
twelve summits mark the hours, and open sea at the rim.

Height field -> iso-contours at 1 mm steps -> region {h >= level} per level.
Output: designs/04_terrain/terrain.scad with LEVELS[k] = list of polygons.
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
from skimage import measure

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

R, N = 120.0, 481
SWEEP = 92.0
NLEV = 12
rng = np.random.default_rng(7)

xs = np.linspace(-R, R, N)
X, Y = np.meshgrid(xs, xs)
r = np.hypot(X, Y)
th = np.arctan2(X, Y)  # clock angle (0 = 12, clockwise)


def fbm(octaves=5):
    """cheap value-noise fBm from random sinusoids (deterministic)."""
    z = np.zeros_like(X)
    for o in range(octaves):
        f = 0.018 * 2 ** o
        for _ in range(6):
            a, ph = rng.uniform(0, 2 * np.pi), rng.uniform(0, 2 * np.pi)
            z += np.sin(f * (X * np.cos(a) + Y * np.sin(a)) + ph) / (1.8 ** o)
    return z / np.abs(z).max()


n = fbm()
ring = np.exp(-((r - 106) / 11.5) ** 2)
peaks = np.zeros_like(X)
for h in range(12):
    a = h * np.pi / 6
    d = np.angle(np.exp(1j * (th - a))) * 106
    peaks += np.exp(-(d / 13) ** 2 - ((r - 108) / 8) ** 2)
H = 4.5 * ring * (1 + 0.35 * n) + 7.8 * peaks
# low islands inside the lagoon, kept under 2 levels (hand clearance)
H += np.clip(1.6 * (n + 0.15) * np.exp(-((r - 58) / 22) ** 2), 0, 1.9)
H[r < 30] = np.minimum(H[r < 30], 0.0)          # calm water around the hub
H = np.where(r < SWEEP, np.minimum(H, 2.0), H)  # sweep rule: <= +2 mm
H[r > R - 1.5] = -1

disc = Point(0, 0).buffer(R - 1.0, 256)
step = xs[1] - xs[0]
levels_out = []
for k in range(1, NLEV + 1):
    lvl = k - 0.5
    padded = np.pad(H, 1, constant_values=-10)
    loops = measure.find_contours(padded, lvl)
    region = Polygon()
    polys = []
    for lp in loops:
        if len(lp) < 4:
            continue
        pts = [(-R + (c - 1) * step, -R + (rr - 1) * step) for rr, c in lp]
        p = Polygon(pts).buffer(0)
        if p.area > 1.0:
            polys.append(p)
    # even-odd composition: nested loops alternate inside/outside
    polys.sort(key=lambda p: -p.area)
    for p in polys:
        region = region.symmetric_difference(p)
    region = region.intersection(disc).buffer(0.25).buffer(-0.25).simplify(0.12)
    ents = [gc.poly_entry(p) for p in gc.polys_of(region) if p.area > 2.0]
    levels_out.append("[" + ",\n".join(ents) + "]")
    print(f"level {k}: {len(ents)} polygons")

out = Path(__file__).resolve().parent.parent / "designs/04_terrain/terrain.scad"
gc.write(out, "tools/gen_terrain.py", "LEVELS = [\n" + ",\n".join(levels_out) + "\n];\n")
print("->", out)
