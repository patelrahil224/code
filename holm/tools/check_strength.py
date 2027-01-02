#!/usr/bin/env python3
"""Strength check: linear-elastic finite elements on the real part shapes.

Each part becomes a voxel mesh (8-node bricks), gets the forces of its job and
reports the peak stress. Assumptions are in CASES. This is a calculation, not
a test: PETG, solid walls, room temperature, E = 1.9 GPa.

`check_strength.py beam` compares the solver with the textbook cantilever.

Design limit 10 MPa: about a quarter of PETG's short-term strength, to cover
layer bonding, infill and creep. usage: check_strength.py [CASE ...]"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
import shapely
from shapely.geometry import Polygon
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import parts as P           # noqa: E402
from params import *        # noqa: E402,F401,F403

E, NU, LIMIT = 1900.0, 0.38, 10.0
SURFACE = 1.2        # brick centres read a surface peak 17 % low (see the beam case)
A = OFFSET / 2


def voxels(m, h):
    b = np.array(m.bounding_box())
    n = np.ceil((b[3:] - b[:3]) / h).astype(int)
    g = [b[i] + h * (np.arange(n[i]) + 0.5) for i in range(3)]
    X, Y = np.meshgrid(g[0], g[1], indexing="ij")
    V = np.zeros(n, bool)
    for q, z in enumerate(g[2]):
        polys = [Polygon(p) for p in m.slice(float(z)).to_polygons() if len(p) > 2]
        # even-odd fill
        s = np.zeros(X.shape, bool)
        for p in polys:
            s ^= shapely.contains_xy(p, X, Y)
        V[:, :, q] = s
    return V, b[:3]


def brick(h):
    lam, mu = E * NU / ((1 + NU) * (1 - 2 * NU)), E / (2 * (1 + NU))
    D = np.diag([2 * mu] * 3 + [mu] * 3).astype(float)
    D[:3, :3] += lam
    c = np.array([[i, j, k_] for i in (0, 1) for j in (0, 1) for k_ in (0, 1)]) * 2 - 1

    def Bm(x):
        dN = np.array([[c[a, d] / 8 * np.prod([1 + c[a, e] * x[e] for e in range(3) if e != d]) for d in range(3)] for a in range(8)]) * 2 / h
        B = np.zeros((6, 24))
        for a in range(8):
            x_, y_, z_ = dN[a]
            B[:, 3 * a:3 * a + 3] = [[x_, 0, 0], [0, y_, 0], [0, 0, z_], [y_, x_, 0], [0, z_, y_], [z_, 0, x_]]
        return B
    g = 1 / np.sqrt(3)
    K = sum(Bm(x).T @ D @ Bm(x) for x in np.array(np.meshgrid([-g, g], [-g, g], [-g, g])).reshape(3, -1).T) * (h / 2) ** 3
    return K, D @ Bm(np.zeros(3))


def solve(m, load, fix, h=1.6):
    """load(points) -> force per node (N x 3, scaled later); fix(points) -> mask."""
    V, org = voxels(m, h)
    el = np.argwhere(V)
    nn = np.array(V.shape) + 1
    off = np.array([[i, j, q] for i in (0, 1) for j in (0, 1) for q in (0, 1)])
    ids = ((el[:, None] + off) @ [nn[1] * nn[2], nn[2], 1])
    uniq, conn = np.unique(ids, return_inverse=True)
    conn = conn.reshape(-1, 8)
    pts = np.c_[uniq // (nn[1] * nn[2]), (uniq // nn[2]) % nn[1], uniq % nn[2]] * h + org
    K, S = brick(h)
    dof = (conn[:, :, None] * 3 + np.arange(3)).reshape(-1, 24)
    N = len(pts) * 3
    Kg = sp.coo_matrix((np.tile(K.ravel(), len(el)), (np.repeat(dof, 24, 1).ravel(), np.tile(dof, (1, 24)).ravel())), (N, N)).tocsr()
    f = load(pts)
    pen = np.zeros(N)
    if fix is not None:
        w = fix(pts)
        pen += np.repeat(w, 3) * 1e5
    else:                       # free part: take out the last bit of net force and moment
        c = pts - pts.mean(0)
        Z = np.zeros((N, 6))
        for i in range(3):
            Z[i::3, i] = 1
            Z[:, 3 + i] = np.cross(np.eye(3)[i], c).ravel()
        Q = np.linalg.qr(Z)[0]
        r = Q @ (Q.T @ f.ravel())
        assert np.linalg.norm(r) < 0.35 * np.linalg.norm(f), "loads do not balance"
        f = f - r.reshape(-1, 3)
    Kg = Kg + sp.diags(pen)
    d = Kg.diagonal()
    u, info = spl.cg(Kg, f.ravel(), rtol=1e-6, maxiter=20000, M=sp.diags(1 / d))
    assert info == 0, "solver did not converge"
    s = u[dof] @ S.T
    vm = np.sqrt(0.5 * ((s[:, 0] - s[:, 1]) ** 2 + (s[:, 1] - s[:, 2]) ** 2 + (s[:, 2] - s[:, 0]) ** 2) + 3 * (s[:, 3:] ** 2).sum(1))
    return SURFACE * np.percentile(vm, 99.5), np.abs(u).max(), len(el), np.median(vm)


def spread(mask, F):
    F = np.asarray(F, float)
    assert mask.sum() > 3, "load patch is empty"
    return mask[:, None] * F / mask.sum()


def bore_arc(pts, axis_pt, axis, direction, tmin=-99, tmax=99, width=35):
    """Nodes on a bore wall, on the side the rod presses against."""
    q = pts - axis_pt
    t = q @ axis
    r = q - np.outer(t, axis)
    R = np.linalg.norm(r, axis=1)
    return (np.abs(R - BORE / 2 - 0.9) < 1.3) & (r @ direction > R * np.cos(np.radians(width))) & (t > tmin) & (t < tmax)


def knot_clamp():
    """KEY driven home: 900 N on each of the three rods."""
    def load(p):
        f = np.zeros_like(p)
        for c, a in P.AXES.values():
            n = c / np.linalg.norm(c)
            f += spread(bore_arc(p, c, a, n), 900 * n)
        return f
    return P.knot().body, load, None


def _couple(p, c, a, n, M):
    """Moment M (N mm) of a rod on its sleeve, as two opposite end loads."""
    lo, hi = bore_arc(p, c, a, -n, tmax=-12), bore_arc(p, c, a, n, tmin=12)
    arm = 2 * 23.0
    return spread(hi, n * M / arm) + spread(lo, -n * M / arm)


def knot_rail():
    """Shelf or desk corner: 300 N down on the rail plus 10 Nm rail end moment;
    the post holds."""
    def load(p):
        c, a = P.AXES["y"]
        return spread(bore_arc(p, c, a, np.array([0, 0, -1.0])), [0, 0, -300]) + _couple(p, c, a, np.array([0, 0, -1.0]), 10000)

    def fix(p):
        c, a = P.AXES["z"]
        return bore_arc(p, c, a, c / np.linalg.norm(c), width=60)
    return P.knot().body, load, fix


def knot_coffee():
    """Coffee table: 10 kg on the top bends every rod in the single KNOT."""
    def load(p):
        f = np.zeros_like(p)
        for c, a in P.AXES.values():
            d = np.ones(3) / 3 ** 0.5
            n = d - a * (d @ a)
            n /= np.linalg.norm(n)
            f += _couple(p, c, a, -n, 10 * 9.81 / 3 * 506)
        return f
    return P.knot().body, load, None


def link_rail():
    """Drawer rail on a LINK: 100 N down plus 4 Nm."""
    def load(p):
        c, a = P.AXES["y"]
        return spread(bore_arc(p, c, a, np.array([0, 0, -1.0])), [0, 0, -100]) + _couple(p, c, a, np.array([0, 0, -1.0]), 4000)

    def fix(p):
        c, a = P.AXES["z"]
        return bore_arc(p, c, a, c / np.linalg.norm(c), width=60)
    return P.link().body, load, fix


def _perch(part, y, F):
    def load(p):
        return spread((np.abs(p[:, 1] - y) < 9) & (p[:, 2] > -2.2), [0, 0, -F])

    def fix(p):
        z = np.array([0, 0, 1.0])
        top = bore_arc(p, np.zeros(3), z, np.array([0, -1.0, 0]), tmin=-15, width=50)
        low = (p[:, 1] > P.NOSE - 9) & (p[:, 1] < P.NOSE + 3) & (np.abs(p[:, 2] - P.PERCH_KEY_Z) < 7)
        return top | low
    return part.body, load, fix


def perch():
    """25 kg on one PERCH (100 kg on a shelf board)."""
    return _perch(P.perch(), 62, 250)


def perch_xl():
    """10 kg on one PERCH-XL, load at the middle of a 200 mm board."""
    return _perch(P.perch_xl(), 120, 100)


def hook():
    """5 kg on a HOOK."""
    def load(p):
        return spread((p[:, 2] < -60) & (np.abs(p[:, 1] + 1) < 6), [0, 0, -50])

    def fix(p):
        r = np.hypot(p[:, 1], p[:, 2])
        return (r < CLIP_R + 1.2) & (p[:, 2] > 6)
    return P.hook().body, load, fix, 1.1


def leg():
    """Side table leg: 200 N along the leg and 8 Nm sideways."""
    L = P.leg()
    d = np.array([0, *L.extra["dir"]])
    n = np.array([0, -d[2], d[1]])

    def load(p):
        t = p @ d
        end = (np.abs(t - 7.5) < 1.6) & (np.linalg.norm(p - np.outer(t, d), axis=1) < 13)
        lo = bore_arc(p, np.zeros(3), d, -n, tmin=45, tmax=66)
        hi = bore_arc(p, np.zeros(3), d, n, tmin=8, tmax=26)
        return spread(end, -d * 200) + spread(lo, -n * 8000 / 38) + spread(hi, n * 8000 / 38)

    def fix(p):
        return (p[:, 2] > -1.7) & (np.minimum(np.abs(p[:, 1] + 37.5), np.abs(p[:, 1] - 60)) < 7)
    return L.body, load, fix


def beam():
    """Solver check, cantilever 80 x 12 x 12 mm, 50 N: theory 13.9 MPa, 2.63 mm."""
    import kit
    return kit.box((0, 0, 0), (80, 12, 12)), lambda p: spread(p[:, 0] > 78.9, [0, 0, -50.0]), lambda p: p[:, 0] < 0.01, 1.0


CASES = [beam, knot_clamp, knot_rail, knot_coffee, link_rail, perch, perch_xl, hook, leg]


def run(name):
    fn = globals()[name]
    m, load, fix, *h = fn()
    s, u, n, med = solve(m, load, fix, *(h or [1.6]))
    return name, s, u, n, " ".join(fn.__doc__.split())


if __name__ == "__main__":
    names = sys.argv[1:] or [f.__name__ for f in CASES]
    bad = 0
    with ProcessPoolExecutor(4) as ex:
        for name, s, u, n, doc in ex.map(run, names):
            if name == "beam":
                good = abs(s / 13.9 - 1) < 0.1 and abs(u / 2.63 - 1) < 0.05
                bad += not good
                print(f"{'ok  ' if good else 'FAIL'} solver check: {s:.1f} MPa (theory 13.9), {u:.2f} mm (theory 2.63)")
                continue
            bad += s > LIMIT
            print(f"{'ok  ' if s <= LIMIT else 'FAIL'} {name:12s} peak {s:5.1f} MPa (limit {LIMIT:.0f})  moves {u:5.2f} mm  {n} bricks  {doc}")
    sys.exit(bool(bad))
