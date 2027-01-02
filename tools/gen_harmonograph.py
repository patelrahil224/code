#!/usr/bin/env python3
"""19 HARMONOGRAPH — a decaying rotary-harmonograph trace as one line.

z(t) = e^{-d t} (A e^{i t} + B e^{-i (11+δ) t}): the two pendula beat 12
times per revolution, so the outer turn has exactly twelve lobes on the
hour angles; the slight detune δ makes inner turns precess into a woven
rosette. The trace is buffered into a 1.8 mm line (self-intersections make
it one connected lattice). Output: designs/19_harmonograph/trace.scad.
"""
import cmath
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import LineString, Point
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

A, B = 92.0, 24.0
DET = 0.045
TURNS = 7.15
W = 1.7
t = np.linspace(0, 2 * math.pi * TURNS, 9000)
d = math.log((A + B) / 34.0) / t[-1]          # decays to ~34 mm at the end
z = np.exp(-d * t) * (A * np.exp(1j * t) + B * np.exp(-1j * (11 + DET) * t))
z *= cmath.exp(1j * math.pi / 2)               # first lobe at 12 o'clock
# no loose end: start the line where it first crosses itself
STEP = 4
c = np.c_[z.real, z.imag]
start = None
for i in range(0, 1500, STEP):
    for j in range(i + 60, 1500, STEP):
        if np.hypot(*(c[i] - c[j])) < 0.45:
            start = (i, j)
            break
    if start:
        break
c = c[start[0]:]
line = LineString(c).buffer(W / 2, quad_segs=6, cap_style="round", join_style="round")
hub = Point(0, 0).buffer(30, 128)
# foot pads sit ON the line, at the lobe tips next to 12, 4 and 8 o'clock
pads = []
for h in (0, 4, 8):
    a = math.pi / 2 - h * math.pi / 6
    ang = np.angle(np.exp(1j * (np.arctan2(c[:, 1], c[:, 0]) - a)))
    near = np.where(np.abs(ang) < 0.16)[0]
    k = near[np.argmax(np.hypot(c[near, 0], c[near, 1]))]
    pads.append(tuple(c[k] * (1 - 3.4 / np.hypot(*c[k]))))
shape = unary_union([line, hub] + [Point(p).buffer(5.4, 32) for p in pads]).buffer(0.25).buffer(-0.25).simplify(0.04)
ents = [gc.poly_entry(p) for p in gc.polys_of(shape)]
out = Path(__file__).resolve().parent.parent / "designs/19_harmonograph/trace.scad"
out.parent.mkdir(parents=True, exist_ok=True)
gc.write(out, "tools/gen_harmonograph.py", "TRACE = [\n" + ",\n".join(ents) + "\n];\nPADS = ["
         + ",".join(f"[{gc.fmt(x)},{gc.fmt(y)}]" for x, y in pads) + "];\n")
print(f"{len(ents)} polygon(s), max r {np.abs(z).max():.1f} -> {out}")
