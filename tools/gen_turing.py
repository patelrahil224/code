#!/usr/bin/env python3
"""14 TURING — Gray–Scott reaction–diffusion grown from twelve hour seeds.

The feed/kill rates drift with radius, so the pattern morphs from labyrinth
coral near the centre to isolated "mitosis" spots at the rim: one image of
morphogenesis across the dial. Contoured at V = threshold into polygons.
Output: designs/14_turing/pattern.scad with PATTERN = [poly, ...].
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import Point, Polygon
from skimage import measure

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

R, N = 118.0, 360
ITERS = 9000
rng = np.random.default_rng(1952)  # Turing's morphogenesis paper

xs = np.linspace(-R, R, N)
X, Y = np.meshgrid(xs, xs)
r = np.hypot(X, Y)
t = np.clip((r - 30) / (R - 30), 0, 1)
F = 0.055 * (1 - t) + 0.0300 * t
K = 0.062 * (1 - t) + 0.0570 * t
Du, Dv = 0.16, 0.08

U = np.ones((N, N))
V = np.zeros((N, N))
for h in range(12):
    a = h * math.pi / 6
    cx, cy = 100 * math.sin(a), 100 * math.cos(a)
    m = (X - cx) ** 2 + (Y - cy) ** 2 < 6 ** 2
    U[m], V[m] = 0.5, 0.25
m = (r > 34) & (r < 40)
U[m], V[m] = 0.5, 0.25
V += rng.uniform(0, 0.02, V.shape)
inside = r < R - 2


def lap(Z):
    return (np.roll(Z, 1, 0) + np.roll(Z, -1, 0) + np.roll(Z, 1, 1) + np.roll(Z, -1, 1) - 4 * Z)


for i in range(ITERS):
    uvv = U * V * V
    U += Du * lap(U) - uvv + F * (1 - U)
    V += Dv * lap(V) + uvv - (F + K) * V
    U[~inside], V[~inside] = 1.0, 0.0

field = V.copy()
field[r < 30] = 0          # quiet hub
step = xs[1] - xs[0]
padded = np.pad(field, 1, constant_values=0)
loops = measure.find_contours(padded, 0.2)
polys = []
for lp in loops:
    if len(lp) < 6:
        continue
    pts = [(-R + (c - 1) * step, -R + (rr - 1) * step) for rr, c in lp]
    p = Polygon(pts).buffer(0)
    if p.area > 0.8:
        polys.append(p)
polys.sort(key=lambda p: -p.area)
region = Polygon()
for p in polys:
    region = region.symmetric_difference(p)
disc = Point(0, 0).buffer(R - 3.5, 256)
# printability: features >= 1.0 mm (open then close)
region = region.intersection(disc).buffer(-0.5).buffer(0.5).buffer(0.3).buffer(-0.3).simplify(0.1)
ents = [gc.poly_entry(p) for p in gc.polys_of(region) if p.area > 1.2]
out = Path(__file__).resolve().parent.parent / "designs/14_turing/pattern.scad"
out.parent.mkdir(parents=True, exist_ok=True)
gc.write(out, "tools/gen_turing.py", "PATTERN = [\n" + ",\n".join(ents) + "\n];\n")
print(f"{len(ents)} polygons, coverage {region.area / disc.area:.0%} -> {out}")
