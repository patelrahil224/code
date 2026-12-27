"""Mesh toolkit for the sculptural designs (05-10).

Interface numbers come from lib/brushstand.scad (via probe.scad), so a
corrected charger() line updates these designs too. All units in mm.
Coordinates as in brushstand.scad: x width, y depth (front = -y), z up.
"""
import ast
import functools
import re
import subprocess
import tempfile
from pathlib import Path

import manifold3d as mf
import numpy as np
from shapely.affinity import rotate as srot, translate as stran
from shapely.geometry import Polygon, box

HERE = Path(__file__).resolve().parent


@functools.lru_cache(None)
def iface(brand):
    with tempfile.TemporaryDirectory() as td:
        out = Path(td, "x.echo")
        subprocess.run(["openscad", "-o", str(out), "-D", f'BRAND="{brand}"', str(HERE / "probe.scad")],
                       check=True, capture_output=True)
        text = out.read_text()
    res = {m.group(1): ast.literal_eval(m.group(2))
           for m in re.finditer(r"ECHO: (IFACE|PROC) = (.*)", text)}
    keys = ["brand", "cw", "cd", "n", "ch", "seat", "handle_d", "pw", "pd",
            "plinth_h", "collar_zc", "collar_ri", "collar_wrap", "lift",
            "brush_dy", "fit_clr", "wall"]
    f = dict(zip(keys, res["IFACE"]))
    p = dict(zip(["wall", "floor", "fit_clr", "cord_w", "cord_h", "flush_drop"], res["PROC"]))
    f.update(p)
    f["flush"] = f["ch"] - p["flush_drop"]
    return f


# ------------------------------------------------------------ 2D outlines
def superellipse(w, d, n, N=160):
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    c, s = np.cos(t), np.sin(t)
    return np.c_[w / 2 * np.sign(c) * np.abs(c) ** (2 / n),
                 d / 2 * np.sign(s) * np.abs(s) ** (2 / n)]


def polar_superellipse(phi, w, d, n):
    """Radius of the superellipse in direction phi."""
    return (np.abs(np.cos(phi) / (w / 2)) ** n + np.abs(np.sin(phi) / (d / 2)) ** n) ** (-1 / n)


def circle(r, x=0.0, y=0.0, N=96):
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    return np.c_[x + r * np.cos(t), y + r * np.sin(t)]


def rrect(x0, x1, y0, y1, r, N=12):
    pts = []
    for cx, cy, a0 in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)):
        for a in np.radians(np.linspace(a0, a0 + 90, N)):
            pts.append((cx + r * np.cos(a), cy + r * np.sin(a)))
    return np.array(pts)


def coords(poly):
    return np.asarray(poly.exterior.coords)[:-1]


def pocket_poly(f, x=0.0, y=0.0, angle=0.0, grow=0.0):
    p = Polygon(superellipse(f["cw"], f["cd"], f["n"])).buffer(f["fit_clr"] + grow, join_style=2)
    return stran(srot(p, angle, origin=(0, 0)), x, y)


# ------------------------------------------------------------ 3D solids
def ccw(poly):
    p = np.asarray(poly, dtype=float)
    x, y = p[:, 0], p[:, 1]
    return p if np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y) > 0 else p[::-1]


def extrude(poly, z0, z1, holes=()):
    cs = mf.CrossSection([ccw(poly)])
    for h in holes:
        cs -= mf.CrossSection([ccw(h)])
    return mf.Manifold.extrude(cs, z1 - z0).translate([0, 0, z0])


def hull(*layers):
    """Convex hull of horizontal outlines given as (polygon, z)."""
    pts = np.vstack([np.c_[p, np.full(len(p), z)] for p, z in layers])
    return mf.Manifold.hull_points(pts.astype(float))


def solid(verts, tris):
    m = mf.Manifold(mf.Mesh(vert_properties=np.asarray(verts, dtype=np.float32),
                            tri_verts=np.asarray(tris, dtype=np.uint32)))
    if m.volume() < 0:
        m = mf.Manifold(mf.Mesh(vert_properties=np.asarray(verts, dtype=np.float32),
                                tri_verts=np.asarray(tris, dtype=np.uint32)[:, ::-1]))
    if m.is_empty():
        raise ValueError(f"mesh is not a closed solid: {m.status()}")
    return m


def loft(rings):
    """Closed solid through rings (each an (N, 3) array, star-shaped about
    its own centroid). Ends are capped with fans."""
    rings = [np.asarray(r, dtype=float) for r in rings]
    N, M = len(rings[0]), len(rings)
    verts = np.vstack(rings + [rings[0].mean(0), rings[-1].mean(0)])
    tris = []
    for k in range(M - 1):
        a, b = k * N, (k + 1) * N
        for i in range(N):
            j = (i + 1) % N
            tris += [(a + i, a + j, b + j), (a + i, b + j, b + i)]
    c0, c1 = M * N, M * N + 1
    for i in range(N):
        j = (i + 1) % N
        tris += [(c0, j, i), (c1, (M - 1) * N + i, (M - 1) * N + j)]
    return solid(verts, tris)


def polar_loft(zs, rfun, cx=0.0, cy=0.0, N=216):
    phi = np.linspace(0, 2 * np.pi, N, endpoint=False)
    return loft([np.c_[cx + rfun(phi, z) * np.cos(phi), cy + rfun(phi, z) * np.sin(phi),
                       np.full(N, z)] for z in zs])


def sweep_wall(inner, outer, z0, z1):
    """A wall along a path: inner/outer are (M, 2) polylines, z0/z1 (M,)."""
    M = len(inner)
    z0 = np.broadcast_to(z0, M)
    z1 = np.broadcast_to(z1, M)
    v = []
    for i in range(M):
        v += [(*inner[i], z0[i]), (*outer[i], z0[i]), (*outer[i], z1[i]), (*inner[i], z1[i])]
    t = []
    for i in range(M - 1):
        a, b = 4 * i, 4 * (i + 1)
        for k in range(4):
            j = (k + 1) % 4
            if k == 2:   # top face: same diagonal as the bottom face, so a
                # wall stacked on this one shares its (non-planar) surface
                t += [(a + k, b + k, a + j), (b + k, b + j, a + j)]
            else:
                t += [(a + k, b + k, b + j), (a + k, b + j, a + j)]
    t += [(0, 1, 2), (0, 2, 3)]
    e = 4 * (M - 1)
    t += [(e, e + 2, e + 1), (e, e + 3, e + 2)]
    return solid(v, t)


def cord_slot(f, x, y, angle, length):
    """Cable channel running from the pocket centre towards +y (rotated by
    angle), with a 45 degree pointed roof so it needs no bridging."""
    w, h = f["cord_w"], f["cord_h"]
    prof = np.array([(-w / 2, -1), (w / 2, -1), (w / 2, h), (0, h + w / 2 * 1.05), (-w / 2, h)])
    m = extrude(prof, 0, length).rotate([90, 0, 0]).translate([0, length, 0])
    return m.rotate([0, 0, angle]).translate([x, y, 0])


def pocket_from_below(f, x, y, top, bore_r, roof_ratio=1.15, N=216):
    """Void for a fully enclosed charger: the pocket, a roof that closes at
    less than 45 degrees to the brush bore, and the bore above `top`.
    Returns (void up to the end of the roof, z where the bore starts)."""
    phi = np.linspace(0, 2 * np.pi, N, endpoint=False)
    pts = coords(pocket_poly(f))
    ang = np.arctan2(pts[:, 1], pts[:, 0]) % (2 * np.pi)
    o = np.argsort(ang)
    rp = np.interp(phi, ang[o], np.hypot(*pts[o].T), period=2 * np.pi)
    zp = f["ch"] + 4.0                       # headroom above the charger
    roof = max(rp.max() - bore_r, 0) * roof_ratio + 0.5
    zr = zp + roof

    def ring(r, z):
        return np.c_[x + r * np.cos(phi), y + r * np.sin(phi), np.full(N, z)]
    return loft([ring(rp, -1), ring(rp, zp), ring(np.full(N, bore_r), zr)]), zr


# ------------------------------------------------------------ 2D placement
def fit_rect(region, w, d, step=3.0):
    """Find (x, y, angle) where a w x d rectangle lies inside region, as far
    from the boundary as possible. None if it does not fit."""
    best = None
    x0, y0, x1, y1 = region.bounds
    for ang in range(0, 180, 15):
        r = srot(box(-w / 2, -d / 2, w / 2, d / 2), ang, origin=(0, 0))
        for x in np.arange(x0, x1, step):
            for y in np.arange(y0, y1, step):
                p = stran(r, x, y)
                if region.contains(p):
                    m = region.exterior.distance(p)
                    if best is None or m > best[0]:
                        best = (m, float(x), float(y), float(ang))
    return None if best is None else best[1:]


def fit_shape(region, shape, angles, step=2.5):
    """Best (x, y, angle) placing `shape` (centred at the origin) inside region."""
    best = None
    x0, y0, x1, y1 = region.bounds
    for ang in angles:
        r = srot(shape, ang, origin=(0, 0))
        for x in np.arange(x0, x1, step):
            for y in np.arange(y0, y1, step):
                p = stran(r, x, y)
                if region.contains(p):
                    m = region.exterior.distance(p)
                    if best is None or m > best[0]:
                        best = (m, float(x), float(y), float(ang))
    return None if best is None else best[1:]
