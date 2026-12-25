#!/usr/bin/env python3
"""06 WEAVE — triaxial (kagome) weave as relief.

Three strand families at 0°, 120°, 240°. Over/under is cyclic (A over B,
B over C, C over A), so every strand alternates over/under along its length.
Each strand is a prism whose top follows a cosine between crossings
(HIGH where it passes over, LOW where it passes under).

Writes designs/flux/06-weave/data.scad:
  HEX (outline), FOOT_A/B/C (visible footprint per colour, 2D),
  STRAND_A/B/C (list of [points, faces] prisms with the height profile).
"""
import math
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union

from gen_util import DESIGNS, fmt, scad_list, write

R_HEX = 124.0          # circumradius (across corners 248 mm)
BORDER = 7.0           # plain ground border inside the outline
S = 30.0               # strand spacing (normal distance between parallel strands)
WIDTH = 8.4            # strand width; WIDTH/2 < S/6 leaves real triangular holes (inradius S/6 - WIDTH/2 = 0.8 mm)
BASE_T = 8.0
LOW, HIGH = 1.4, 5.6   # strand top above the ground: under / over crossings
DS = 1.0               # sampling along strands
DIRS = [0, 120, 240]   # strand directions (deg)
OFFS = [0.0, 0.0, S / 2]   # sum = S/2 -> kagome (no triple crossings)
OVER = {0: 1, 1: 2, 2: 0}  # family k passes over family OVER[k]


def hexagon(r):
    return Polygon([(r * math.cos(math.radians(60 * i)), r * math.sin(math.radians(60 * i))) for i in range(6)])


def frame(k):
    a = math.radians(DIRS[k])
    u = np.array([math.cos(a), math.sin(a)])
    n = np.array([-u[1], u[0]])
    return u, n


def strands(k, reach):
    u, n = frame(k)
    m0 = math.ceil((-reach - OFFS[k]) / S)
    m1 = math.floor((reach - OFFS[k]) / S)
    return [OFFS[k] + m * S for m in range(m0, m1 + 1)]


def crossings(k, c, reach):
    """[(s, is_over)] along strand (family k, normal offset c)."""
    u, n = frame(k)
    out = []
    for j in range(3):
        if j == k:
            continue
        uj, nj = frame(j)
        for cj in strands(j, reach):
            # point p = c*n + s*u with nj.p = cj
            den = nj @ u
            s = (cj - c * (nj @ n)) / den
            if abs(s) <= reach:
                out.append((s, OVER[k] == j))
    return sorted(out)


def profile(cr, s):
    """Cosine interpolation of the strand top between crossings."""
    ss = np.array([x for x, _ in cr]); hh = np.array([HIGH if o else LOW for _, o in cr])
    i = np.clip(np.searchsorted(ss, s) - 1, 0, len(ss) - 2)
    t = np.clip((s - ss[i]) / (ss[i + 1] - ss[i]), 0, 1)
    w = 0.5 - 0.5 * np.cos(math.pi * t)
    return hh[i] * (1 - w) + hh[i + 1] * w


def prism(k, c, reach):
    """Closed polyhedron: strand footprint × [BASE_T - 0.01, BASE_T + top(s)]."""
    u, n = frame(k)
    cr = crossings(k, c, reach)
    s = np.arange(-reach, reach + DS / 2, DS)
    top = BASE_T + profile(cr, s)
    pts = []
    for side in (-1, 1):
        for si, ti in zip(s, top):
            p = c * n + si * u + side * (WIDTH / 2) * n
            pts.append((p[0], p[1], BASE_T - 0.01))
            pts.append((p[0], p[1], ti))
    N = len(s)
    idx = lambda side, i, up: (0 if side < 0 else 2 * N) + 2 * i + up  # noqa: E731
    faces = []
    for i in range(N - 1):
        a0, a1 = idx(-1, i, 0), idx(-1, i + 1, 0)
        b0, b1 = idx(1, i, 0), idx(1, i + 1, 0)
        A0, A1 = idx(-1, i, 1), idx(-1, i + 1, 1)
        B0, B1 = idx(1, i, 1), idx(1, i + 1, 1)
        faces += [[A0, A1, B1, B0],      # top
                  [a0, b0, b1, a1],      # bottom
                  [a0, a1, A1, A0],      # side -1
                  [b0, B0, B1, b1]]      # side +1
    faces += [[idx(-1, 0, 0), idx(-1, 0, 1), idx(1, 0, 1), idx(1, 0, 0)],
              [idx(-1, N - 1, 0), idx(1, N - 1, 0), idx(1, N - 1, 1), idx(-1, N - 1, 1)]]
    return pts, [f[::-1] for f in faces]   # OpenSCAD: clockwise seen from outside


def band(k, c, reach):
    u, n = frame(k)
    q = [c * n + s * u + side * (WIDTH / 2) * n for s, side in ((-reach, -1), (reach, -1), (reach, 1), (-reach, 1))]
    return Polygon(q)


def poly_scad(pts, faces):
    p = ",".join(f"[{fmt(x)},{fmt(y)},{fmt(z)}]" for x, y, z in pts)
    f = ",".join("[" + ",".join(map(str, fc)) + "]" for fc in faces)
    return f"[[{p}],[{f}]]"


def main():
    reach = R_HEX + 10
    inner = hexagon(R_HEX).buffer(-BORDER, join_style=2)
    # exact over/under footprints (the three colours tile with no gaps), then keep only
    # whole strand pieces that lie inside the border: a woven selvedge, no clipped slivers
    bands = {k: unary_union([band(k, c, reach) for c in strands(k, reach)]) for k in range(3)}
    feet, prisms = {}, {}
    for k in range(3):
        over_me = [j for j in range(3) if OVER[j] == k][0]
        f = bands[k].difference(bands[over_me])
        keep = [g for g in getattr(f, "geoms", [f]) if g.within(inner.buffer(0.01))]
        feet[k] = keep
    # keep only pieces woven into BOTH other families (no loose or half-hanging ends)
    allp = [(k, g) for k in range(3) for g in feet[k]]
    for k in range(3):
        feet[k] = unary_union([g for g in feet[k]
                               if all(any(j == o and g.buffer(0.05).intersects(h) for j, h in allp)
                                      for o in range(3) if o != k)])
    for k in range(3):
        prisms[k] = [prism(k, c, reach) for c in strands(k, reach)
                     if band(k, c, reach).intersects(feet[k])]
    body = scad_list("HEX", [hexagon(R_HEX)], simplify=0.0)
    for k, nm in enumerate("ABC"):
        body += scad_list(f"FOOT_{nm}", [feet[k]])
        body += f"STRAND_{nm} = [\n" + ",\n".join(poly_scad(*p) for p in prisms[k]) + "\n];\n"
    write(DESIGNS / "06-weave" / "data.scad", "tools/flux/gen_weave.py", body)
    print("06-weave:", {nm: round(feet[k].area) for k, nm in enumerate("ABC")}, "mm² visible per colour")


if __name__ == "__main__":
    main()
