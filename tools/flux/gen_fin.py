#!/usr/bin/env python3
"""10 FIN — parametric façade: fins bent in plan AND varied in height by one field.

Each fin starts as a straight line x = x0. A dune field F (sum of Gaussians)
pushes it sideways, x = x0 - A·∂F/∂x (lines spread over a dune like a lens,
so the form reads from the front), and sets its height H_MIN + ΔH·F.
Thickness is kept constant perpendicular to the fin.

Writes designs/flux/10-fin/data.scad: FINS = list of [points, faces].
"""
import math
import numpy as np
import trimesh

from gen_util import DESIGNS, fmt, write

W, H = 240, 150
MARGIN = 7.0
PITCH = 4.6
T_PERP = 1.3          # fin thickness perpendicular to its line (>= MIN_WALL)
MIN_CC = 2.4          # minimum centre-to-centre spacing (T + gap 1.1)
BASE_T = 8.0
H_MIN, H_MAX = 2.5, 16.0
DY = 0.8
DUNES = [(-50, -10, 46, 42, 1.0), (68, 24, 34, 30, 0.85), (12, 50, 60, 16, 0.35)]   # cx, cy, sx, sy, w
A = 580.0             # lens strength (mm²)


def F(x, y):
    return sum(w * np.exp(-(((x - cx) / sx) ** 2 + ((y - cy) / sy) ** 2)) for cx, cy, sx, sy, w in DUNES)


def dFdx(x, y):
    return sum(w * np.exp(-(((x - cx) / sx) ** 2 + ((y - cy) / sy) ** 2)) * (-2 * (x - cx) / sx ** 2)
               for cx, cy, sx, sy, w in DUNES)


def main():
    n = int((W - 2 * MARGIN) // PITCH)
    x0s = -n * PITCH / 2 + PITCH * np.arange(n + 1)
    ys = np.arange(-H / 2 + MARGIN, H / 2 - MARGIN + 1e-6, DY)
    X = np.array([[x0 - A * dFdx(x0, y) for y in ys] for x0 in x0s])     # [fin, y]
    inside = (X.min(axis=1) > -W / 2 + 4) & (X.max(axis=1) < W / 2 - 4)
    X, x0s = X[inside], x0s[inside]          # drop fins the lens pushes off the panel
    cc = np.diff(X, axis=0).min()
    assert cc >= MIN_CC, f"fins too close: {cc:.2f} mm"
    fins = []
    for i in range(len(x0s)):
        xs = X[i]
        slope = np.gradient(xs, ys)
        half = T_PERP / 2 * np.sqrt(1 + slope ** 2)                 # horizontal half-width
        top = BASE_T + H_MIN + (H_MAX - H_MIN) * np.clip(F(xs, ys), 0, 1)
        pts = []
        for side in (-1, 1):
            for x, y, h, t in zip(xs, ys, top, half):
                pts += [(x + side * t, y, BASE_T), (x + side * t, y, h)]
        N = len(ys)
        idx = lambda side, j, up: (0 if side < 0 else 2 * N) + 2 * j + up  # noqa: E731
        faces = []
        for j in range(N - 1):
            a0, a1, b0, b1 = idx(-1, j, 0), idx(-1, j + 1, 0), idx(1, j, 0), idx(1, j + 1, 0)
            A0, A1, B0, B1 = idx(-1, j, 1), idx(-1, j + 1, 1), idx(1, j, 1), idx(1, j + 1, 1)
            faces += [[A0, A1, B1, B0], [a0, b0, b1, a1], [a0, a1, A1, A0], [b0, B0, B1, b1]]
        faces += [[idx(-1, 0, 0), idx(-1, 0, 1), idx(1, 0, 1), idx(1, 0, 0)],
                  [idx(-1, N - 1, 0), idx(1, N - 1, 0), idx(1, N - 1, 1), idx(-1, N - 1, 1)]]
        tri = [[f[0], f[1], f[2]] for f in faces] + [[f[0], f[2], f[3]] for f in faces]
        if trimesh.Trimesh(pts, tri, process=False).volume > 0:
            faces = [f[::-1] for f in faces]       # OpenSCAD wants clockwise seen from outside
        fins.append((pts, faces))
    body = "FINS = [\n" + ",\n".join(
        "[[" + ",".join(f"[{fmt(a)},{fmt(b)},{fmt(c)}]" for a, b, c in p) + "],["
        + ",".join("[" + ",".join(map(str, f)) + "]" for f in fc) + "]]" for p, fc in fins) + "\n];\n"
    write(DESIGNS / "10-fin" / "data.scad", "tools/flux/gen_fin.py",
          f"// {len(fins)} fins, min centre spacing {cc:.2f} mm\n" + body)
    print(f"10-fin: {len(fins)} fins, min centre spacing {cc:.2f} mm, max shift {np.abs(X - x0s[:, None]).max():.1f} mm")


if __name__ == "__main__":
    main()
