#!/usr/bin/env python3
"""Grip check: does the KEY press on every rod, and on nothing else, for the
rods you can really buy (27.4 to 28.5 mm)?  Prints the KEY travel needed."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import kit as k              # noqa: E402
import parts as P            # noqa: E402
from params import *         # noqa: E402,F401,F403

A = OFFSET / 2
bad = 0
print("rod mm | KNOT: KEY travel, bite in rod 1/2/3, touching KNOT | PERCH: KEY-S travel, bite, touching PERCH walls")
for d in (27.4, 27.7, 28.0, 28.3, 28.5):
    play = (BORE - d) / 2
    s = (ROD - d) / KEY_TAPER                       # KNOT: every face gains KEY_TAPER per mm
    key = k.place(P.key_solid(), P.KEY_FRAME, -P.DIAG * s)
    bites = []
    for c, a in P.AXES.values():
        c2 = c + c / np.linalg.norm(c) * play       # rod pushed against the far wall
        bites.append((key ^ k.cyl(d / 2, c2 - a * 60, c2 + a * 60)).volume())
    hit = (key ^ P.knot().body).volume()
    # lying parts: the KEY slides along the straight V ridge
    gain = (KEY_TAPER * 3) / (1 + 2 * KEY_TAPER ** 2)
    t = (ROD - d) / gain * 1.0
    M = P.key_in_seat((0, P.PERCH_KEY_Z), (1, 0))
    ks = k.place(P.key_solid(*P.KEY_S), M[:3, :3], M[:3, 3] - np.array([t, 0, 0]))
    rod = k.cyl(d / 2, (0, -play, -80), (0, -play, 60))
    b2 = (ks ^ rod).volume()
    h2 = (ks ^ P.perch().body).volume()
    ok = min(bites) > 20 and max(bites) < 260 and hit < 5 and 20 < b2 < 400 and h2 < 60
    bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {d:5.1f} | {s:+5.1f} mm  {bites[0]:4.0f} {bites[1]:4.0f} {bites[2]:4.0f} mm3  {hit:4.1f} | {t:+5.1f} mm  {b2:4.0f} mm3  {h2:4.1f}")
sys.exit(bool(bad))
