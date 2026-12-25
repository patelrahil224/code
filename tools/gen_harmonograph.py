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
TURNS = 5.2
W = 1.8
t = np.linspace(0, 2 * math.pi * TURNS, 9000)
d = math.log((A + B) / 34.0) / t[-1]          # decays to ~34 mm at the end
z = np.exp(-d * t) * (A * np.exp(1j * t) + B * np.exp(-1j * (11 + DET) * t))
z *= cmath.exp(1j * math.pi / 2)               # first lobe at 12 o'clock
pts = list(zip(z.real, z.imag))
line = LineString(pts).buffer(W / 2, resolution=6, cap_style=1, join_style=1)
hub = Point(0, 0).buffer(30, 128)
shape = unary_union([line, hub]).simplify(0.05)
ents = [gc.poly_entry(p) for p in gc.polys_of(shape)]
out = Path(__file__).resolve().parent.parent / "designs/19_harmonograph/trace.scad"
out.parent.mkdir(parents=True, exist_ok=True)
gc.write(out, "tools/gen_harmonograph.py", "TRACE = [\n" + ",\n".join(ents) + "\n];\n")
print(f"{len(ents)} polygon(s), max r {np.abs(z).max():.1f} -> {out}")
