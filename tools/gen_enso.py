#!/usr/bin/env python3
"""12 ENSŌ — one brush stroke, simulated bristle by bristle.

Twenty-six bristles travel the circle together. Each starts loaded and runs dry
at its own moment (a seeded ink budget plus slow noise), so the stroke is solid
black where it begins, streaks halfway round, and ends in a few hairs before it
closes: the gap is twelve o'clock. Output: designs/12_enso/stroke.scad with
INK (silhouette), RIDGE (bristle marks on top) and PAPER (deckled sheet).
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

rng = np.random.default_rng(1768)
RC, A0, A1, NB = 82.0, 15.0, 343.0, 26
T = np.linspace(0, 1, 420)


def noise(freq, n=5):
    """smooth 1-D noise in about [-1, 1]"""
    f, ph, a = rng.uniform(0.4, 1.6, n) * freq, rng.uniform(0, 2 * np.pi, n), rng.uniform(0.5, 1, n)
    return lambda t: sum(ai * np.sin(fi * t * 2 * np.pi + pi) for ai, fi, pi in zip(a, f, ph)) / a.sum()


wob, swell = noise(2.2), noise(2.6)
rc = RC + 2.6 * wob(T)
W = 27 * (1 + 0.16 * swell(T)) * (0.86 + 0.14 * np.minimum(1, T / 0.06)) * (1 - 0.22 * np.clip((T - 0.72) / 0.28, 0, 1))
ang = np.radians(A0 + (A1 - A0) * T)


def ribbon(u, i0, i1, w):
    r = rc[i0:i1 + 1] + u[i0:i1 + 1] * W[i0:i1 + 1]
    line = LineString(np.c_[r * np.sin(ang[i0:i1 + 1]), r * np.cos(ang[i0:i1 + 1])])
    return line.buffer(w / 2, quad_segs=4)


ink, ridge = [], []
for k in range(NB):
    u0 = (k + 0.5) / NB - 0.5
    drift = noise(1.5)
    u = u0 + 0.012 * drift(T)
    edge = abs(u0) * 2
    dry = noise(5.5)(T) * 0.22 + noise(13)(T) * 0.10
    budget = 1.22 + rng.normal(0, 0.20) - 0.16 * edge
    wet = budget - 1.18 * T ** 1.35 + dry * np.clip(T * 2.2, 0, 1)
    on = wet > 0.28
    on[: int(4 + 10 * edge ** 2)] = False           # rounded, loaded start
    i = 0
    while i < len(T):
        if not on[i]:
            i += 1
            continue
        j = i
        while j + 1 < len(T) and on[j + 1]:
            j += 1
        if j - i > 7:
            w = 27 / NB
            ink.append(ribbon(u, i, j, w * 1.30))
            if k % 2 == 0:
                ridge.append(ribbon(u, i, j, w * 1.02))
        i = j + 1
# splatter: where the loaded brush lands, and flung off at the end
for a, r, d in [(9, 97, 2.6), (6, 90.5, 1.7), (11, 66, 1.5), (3.5, 101, 1.3), (350, 92, 1.6), (353, 78, 2.0), (356, 85, 1.2), (24, 101, 1.4)]:
    ink.append(Point(r * math.sin(math.radians(a)), r * math.cos(math.radians(a))).buffer(d / 2 + 0.3))
g = unary_union(ink).buffer(0.33).buffer(-0.33 - 0.45).buffer(0.45).simplify(0.05)
rg = unary_union(ridge).buffer(-0.42).buffer(0.42).intersection(g.buffer(-0.25)).buffer(-0.35).buffer(0.35).simplify(0.05)
dk = noise(9, 9), noise(40, 12)
th = np.linspace(0, 2 * np.pi, 720, endpoint=False)
# deckle: periodic noise = two noises cross-faded over the join
fade = th / (2 * np.pi)
n = lambda f, a: (f(fade) * (1 - fade) + f(fade - 1) * fade) * a  # noqa: E731
rr = 118.6 + n(dk[0], 0.9) + n(dk[1], 0.5)
paper = Polygon(np.c_[rr * np.sin(th), rr * np.cos(th)])
ent = lambda G, amin: ",\n".join(gc.poly_entry(p) for p in gc.polys_of(G) if p.area > amin)  # noqa: E731
out = Path(__file__).resolve().parent.parent / "designs/12_enso/stroke.scad"
gc.write(out, "tools/gen_enso.py", f"INK = [\n{ent(g, 1.2)}\n];\nRIDGE = [\n{ent(rg, 1.5)}\n];\nPAPER = [\n{ent(paper, 1)}\n];\n")
print(f"{len(gc.polys_of(g))} ink, {len(gc.polys_of(rg))} ridge polygons -> {out}")
