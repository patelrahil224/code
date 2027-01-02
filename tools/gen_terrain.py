#!/usr/bin/env python3
"""04 TERRAIN — an atoll as a bathymetric chart, cut in contour layers.

Depth runs from a dark lagoon at the shaft, over shoals under the hands, up to
twelve cream summits on the rim. Contours are bent by domain-warped noise, so
they flow like a real chart. Inside the hand sweep layers are 0.4 mm thin (five
of them = +2 mm); outside they grow into cliffs.
Output: designs/04_terrain/terrain.scad with LEVELS[k] = list of polygons and
TOPS[k] = top height of layer k above the plate (mm).
"""
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import Point, Polygon
from skimage import measure

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

R, N = 120.0, 601
SWEEP = 91.0
TOPS = [0.4, 0.8, 1.2, 1.6, 2.0, 2.8, 3.8, 5.0, 6.2, 7.6, 9.0, 10.6, 12.2]
rng = np.random.default_rng(5)
xs = np.linspace(-R, R, N)
X, Y = np.meshgrid(xs, xs)


def fbm(x, y, base, octaves=4, n=7):
    z = np.zeros_like(x)
    for o in range(octaves):
        f = base * 2 ** o
        for _ in range(n):
            a, ph = rng.uniform(0, 2 * np.pi), rng.uniform(0, 2 * np.pi)
            z += np.sin(f * (x * np.cos(a) + y * np.sin(a)) + ph) / (1.9 ** o)
    return z / np.abs(z).max()


wx, wy = fbm(X, Y, 0.022), fbm(X, Y, 0.022)
Xw, Yw = X + 13 * wx, Y + 13 * wy
r, rw = np.hypot(X, Y), np.hypot(Xw, Yw)
th = np.arctan2(X, Y)                         # clock angle (0 = 12, clockwise)
n1 = fbm(Xw, Yw, 0.030)

# lagoon floor: rises from the centre, broken by shoals and two channels
s = np.clip((rw - 24) / 74, 0, 1)
H = 2.25 * s ** 1.1 + 0.80 * n1 * np.clip(rw / 50, 0, 1)
H = np.where(r < 19, -0.2, H)                 # flat water where the nut clamps
H = np.minimum(H, 2.0 + 0.35 * np.clip((r - SWEEP) / 3, 0, 1))
# reef and summits, outside the sweep only
up = np.clip((r - SWEEP) / 9.0, 0, 1)
up = up * up * (3 - 2 * up)
crest = np.exp(-((r - 109 - 3 * n1) / 8.5) ** 2)
peaks = np.zeros_like(X)
for h in range(12):
    d = np.angle(np.exp(1j * (th - h * np.pi / 6))) * 108
    big = 1.0 if h % 3 == 0 else 0.72
    peaks = np.maximum(peaks, big * np.exp(-(d / (11.5 if h % 3 == 0 else 9.5)) ** 2 - ((r - 108) / 9) ** 2))
H = H + up * (2.4 * crest * (1 + 0.6 * n1) + 9.6 * peaks)
H = np.where(r < SWEEP, np.minimum(H, 2.0), H)
H[r > R - 1.2] = -1

disc = Point(0, 0).buffer(R - 1.0, 256)
step = xs[1] - xs[0]
pad = np.pad(H, 1, constant_values=-10)
levels, prev = [], disc
for k, top in enumerate(TOPS):
    lo = TOPS[k - 1] if k else 0.0
    region = Polygon()
    for lp in measure.find_contours(pad, (lo + top) / 2):
        if len(lp) >= 4:
            region = region.symmetric_difference(Polygon([(-R + (c - 1) * step, -R + (q - 1) * step) for q, c in lp]).buffer(0))
    region = region.buffer(-0.6).buffer(1.1).buffer(-0.5).intersection(prev.buffer(-0.45 if k else 0)).buffer(-0.5).buffer(0.5)
    prev = region
    ents = [gc.poly_entry(p.simplify(0.07)) for p in gc.polys_of(region) if p.area > 3.0]
    levels.append("[" + ",\n".join(ents) + "]")
    print(f"layer {k} top {top}: {len(ents)} polygons")
out = Path(__file__).resolve().parent.parent / "designs/04_terrain/terrain.scad"
gc.write(out, "tools/gen_terrain.py", "TOPS = [" + ",".join(map(gc.fmt, TOPS)) + "];\nLEVELS = [\n" + ",\n".join(levels) + "\n];\n")
print("->", out)
