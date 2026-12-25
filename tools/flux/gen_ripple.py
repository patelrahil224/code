#!/usr/bin/env python3
"""03 RIPPLE — two-source wave interference quantised into nested terraces.

Writes designs/flux/03-ripple/data.scad: OUTLINE, T1, T2, T3 (polygons).
"""
import math
import numpy as np
from shapely.geometry import Polygon

from gen_util import DESIGNS, scad_list, superset_regions, write

SEED = 3
W, H = 246, 196                 # pebble bounding size
SOURCES = [((-48, 22), 1.0), ((58, -30), 0.8)]
WAVELEN = 19.0                  # ring spacing
DECAY = 110.0                   # amplitude decay length
FRACTIONS = [0.42, 0.66, 0.86]  # area fractions below each terrace edge
STEP = 0.35


def pebble():
    rng = np.random.default_rng(SEED)
    ph = rng.uniform(0, 2 * math.pi, 3)
    pts = []
    for a in np.linspace(0, 2 * math.pi, 360, endpoint=False):
        # superellipse (n = 2.6) softened by two low harmonics
        n = 2.6
        c, s = math.cos(a), math.sin(a)
        r = (abs(c) ** n / 1.0 + abs(s) ** n / 1.0) ** (-1 / n)
        r *= 1 + 0.035 * math.cos(2 * a + ph[0]) + 0.025 * math.cos(3 * a + ph[1])
        pts.append((W / 2 * r * c, H / 2 * r * s))
    p = Polygon(pts)
    # rescale to the exact bounding size
    x0, y0, x1, y1 = p.bounds
    return Polygon([((x - (x0 + x1) / 2) * W / (x1 - x0), (y - (y0 + y1) / 2) * H / (y1 - y0)) for x, y in pts])


def main():
    outline = pebble()
    xs = np.arange(-W / 2 - 2, W / 2 + 2, STEP)
    ys = np.arange(-H / 2 - 2, H / 2 + 2, STEP)
    X, Y = np.meshgrid(xs, ys)
    k = 2 * math.pi / WAVELEN
    h = np.zeros_like(X)
    for (sx, sy), amp in SOURCES:
        r = np.hypot(X - sx, Y - sy)
        h += amp * np.cos(k * r) * np.exp(-r / DECAY)
    th = list(np.quantile(h, FRACTIONS))
    regs = superset_regions(h, xs[0], ys[0], STEP, th, clip=outline.buffer(-2.0), min_feat=1.6, min_gap=1.0)
    body = "".join(scad_list(n, [g]) for n, g in zip(("T1", "T2", "T3"), regs))
    write(DESIGNS / "03-ripple" / "data.scad", "tools/flux/gen_ripple.py",
          scad_list("OUTLINE", [outline], simplify=0.01) + body)
    print("03-ripple: terrace areas", [round(g.area) for g in regs], "of", round(outline.area))


if __name__ == "__main__":
    main()
