#!/usr/bin/env python3
"""01 STREAM — curl-noise flow field, Jobard–Lefer evenly spaced streamlines.

Writes designs/flux/01-stream/data.scad: STREAM_PLAIN, STREAM_ACCENT (ridge polygons).
"""
import math
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union

from gen_util import DESIGNS, Perlin, scad_list, write

SEED = 7
W = H = 240          # panel
INSET = 7.0          # streamlines stay this far from the edge
D_SEP = 4.4          # separating distance (density)
D_TEST = 0.56 * D_SEP
STEP = 0.5
W_MID, W_END, TAPER = 1.5, 0.95, 14.0   # ridge width (mm) mid / ends, taper length
MIN_LEN = 18.0
N_ACCENT = 4

noise = Perlin(SEED)
TH = math.radians(-28)     # overall current direction


def psi(x, y):
    """Stream function: uniform current + two octaves of noise (eddies)."""
    return (1.0 * (y * math.cos(TH) - x * math.sin(TH)) / 60
            + 0.9 * noise(x / 70 + 3.1, y / 70 + 1.7) + 0.35 * noise(x / 28 + 9.2, y / 28 + 4.4))


def vel(p):
    e = 0.05
    x, y = p
    vx = (psi(x, y + e) - psi(x, y - e)) / (2 * e)
    vy = -(psi(x + e, y) - psi(x - e, y)) / (2 * e)
    n = math.hypot(vx, vy) + 1e-12
    return np.array([vx / n, vy / n])


class Grid:
    def __init__(self, cell):
        self.c, self.d = cell, {}

    def key(self, p):
        return (int(math.floor(p[0] / self.c)), int(math.floor(p[1] / self.c)))

    def add(self, p, lid):
        self.d.setdefault(self.key(p), []).append((p, lid))

    def near(self, p, r, ignore=None, ignore_tail=None):
        kx, ky = self.key(p)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for q, lid in self.d.get((kx + i, ky + j), ()):
                    if lid == ignore:
                        continue
                    if (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 < r * r:
                        return True
        return False


def inside(p):
    return abs(p[0]) < W / 2 - INSET and abs(p[1]) < H / 2 - INSET


def trace(seed, grid, lid):
    pts = {+1: [], -1: []}
    for sgn in (+1, -1):
        p = np.array(seed, float)
        own = [p]
        for _ in range(int(400 / STEP)):
            k1 = vel(p); k2 = vel(p + sgn * STEP / 2 * k1)
            k3 = vel(p + sgn * STEP / 2 * k2); k4 = vel(p + sgn * STEP * k3)
            q = p + sgn * STEP / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            if not inside(q) or grid.near(q, D_TEST):
                break
            # self-approach (closing loops): compare with own points far back along the line
            if len(own) > 30 and min(np.hypot(*(np.array(own[:-25]) - q).T)) < D_TEST:
                break
            pts[sgn].append(q); own.append(q); p = q
    line = pts[-1][::-1] + [np.array(seed, float)] + pts[+1]
    return np.array(line)


def main():
    grid = Grid(D_SEP)
    lines, queue = [], []
    seed = (0.0, 0.0)
    rng = np.random.default_rng(SEED)
    fallback = [tuple(rng.uniform(-W / 2 + INSET, W / 2 - INSET, 2)) for _ in range(4000)]
    while True:
        if seed is None:
            while fallback:
                s = fallback.pop()
                if not grid.near(s, D_SEP):
                    seed = s
                    break
            if seed is None:
                break
        line = trace(seed, grid, len(lines))
        seed = None
        if len(line) * STEP < MIN_LEN:
            continue
        lid = len(lines)
        lines.append(line)
        for p in line:
            grid.add(p, lid)
        queue.append(lid)
        while queue and seed is None:
            l = lines[queue[0]]
            for i in range(0, len(l), 4):
                t = l[min(i + 1, len(l) - 1)] - l[max(i - 1, 0)]
                n = np.array([-t[1], t[0]]) / (np.hypot(*t) + 1e-12)
                for s in (+1, -1):
                    c = l[i] + s * D_SEP * n
                    if inside(c) and not grid.near(c, D_SEP * 0.98):
                        seed = tuple(c)
                        break
                if seed is not None:
                    break
            if seed is None:
                queue.pop(0)

    def ridge(line):
        seg = np.hypot(*np.diff(line, axis=0).T)
        s = np.concatenate([[0], np.cumsum(seg)])
        L = s[-1]
        d = np.minimum(s, L - s)
        w = W_END + (W_MID - W_END) * np.clip(d / TAPER, 0, 1) ** 0.7
        t = np.gradient(line, axis=0)
        n = np.stack([-t[:, 1], t[:, 0]], 1) / (np.hypot(t[:, 0], t[:, 1])[:, None] + 1e-12)
        left = line + n * (w[:, None] / 2)
        right = line - n * (w[:, None] / 2)
        body = Polygon(np.vstack([left, right[::-1]])).buffer(0)
        caps = [Polygon(line[0] + (W_END / 2) * np.array([[math.cos(a), math.sin(a)] for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)])),
                Polygon(line[-1] + (W_END / 2) * np.array([[math.cos(a), math.sin(a)] for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)]))]
        return unary_union([body, *caps])

    order = sorted(range(len(lines)), key=lambda i: -len(lines[i]))
    accent_ids = set(order[:N_ACCENT])
    plain = [ridge(lines[i]) for i in range(len(lines)) if i not in accent_ids]
    accent = [ridge(lines[i]) for i in accent_ids]
    out = DESIGNS / "01-stream" / "data.scad"
    write(out, "tools/flux/gen_stream.py",
          f"// {len(lines)} streamlines, d_sep {D_SEP} mm, seed {SEED}\n"
          + scad_list("STREAM_PLAIN", [unary_union(plain)]) + scad_list("STREAM_ACCENT", [unary_union(accent)]))
    print(f"01-stream: {len(lines)} streamlines, accent lengths "
          f"{[round(len(lines[i]) * STEP) for i in order[:N_ACCENT]]} mm")


if __name__ == "__main__":
    main()
