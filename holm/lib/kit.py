"""Geometry kit: soft skins from distance fields, exact bores from Manifold.

A skin is a numpy distance field sampled on a grid and turned into a closed
mesh (marching cubes). Every surface that touches wood or another part is
then cut with exact cylinders and prisms, so fits do not depend on the grid.
"""
import numpy as np
import manifold3d as mf
import shapely
from shapely.geometry import Polygon
from skimage.measure import marching_cubes

SEG = 128


# ---------------------------------------------------------------- fields
def grid(lo, hi, h):
    lo = np.asarray(lo, float) - 2 * h
    n = np.ceil((np.asarray(hi, float) + 2 * h - lo) / h).astype(int) + 1
    ax = [(lo[i] + h * np.arange(n[i])).astype(np.float32) for i in range(3)]
    return ax, lo


def skin(field, lo, hi, h=0.5):
    """field(x, y, z) -> signed distance (negative inside), as a Manifold."""
    ax, org = grid(lo, hi, h)
    X, Y, Z = np.meshgrid(*ax, indexing="ij", sparse=True)
    d = np.broadcast_to(field(X, Y, Z), [len(a) for a in ax]).astype(np.float32)
    d = d + np.float32(1e-4)          # keep the surface off the grid nodes
    v, f, _, _ = marching_cubes(d, 0.0, spacing=(h, h, h))
    return solid(v + org, f).simplify(0.01)


def solid(v, f):
    for tri in (f, f[:, ::-1]):
        m = mf.Manifold(mf.Mesh(vert_properties=np.asarray(v, np.float32),
                                tri_verts=np.ascontiguousarray(tri).astype(np.uint32)))
        m.status()
        if not m.is_empty() and m.volume() > 0:
            return m
    raise ValueError(f"not a closed solid: {m.status()}")


def smin(a, b, k):
    """Smooth union with fillet size k."""
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * k * 0.25


def smax(a, b, k):
    return -smin(-a, -b, k)


def sleeve(r2, t, half, r0, r1, edge=2.0):
    """Tube blank: radius r0 in the middle, r1 at the mouths, rounded rims.
    r2 = distance from the axis, t = position along it."""
    a = np.abs(t)
    R = r0 + (r1 - r0) * np.clip(a / half, 0, 1) ** 2
    q0, q1 = r2 - R + edge, a - half + edge
    return np.hypot(np.maximum(q0, 0), np.maximum(q1, 0)) + np.minimum(np.maximum(q0, q1), 0) - edge


def poly_distance(poly, u, v):
    """Signed distance of grid points (u, v) to a shapely polygon."""
    U, V = np.meshgrid(u, v, indexing="ij")
    p = shapely.points(U.ravel(), V.ravel())
    d = shapely.distance(p, poly.boundary)
    return np.where(shapely.contains(poly, p), -d, d).reshape(U.shape).astype(np.float32)


def soft_extrude(poly, half, edge=1.6, h=0.5, chamfer=False):
    """Extrude a (y, z) profile to x = +-half with softened edges."""
    y0, z0, y1, z1 = poly.bounds
    ax, org = grid((-half, y0, z0), (half, y1, z1), h)
    d2 = poly_distance(poly, ax[1], ax[2])[None]
    dx = np.abs(ax[0])[:, None, None] - half
    if chamfer:      # 45 degree edge: prints cleanly on the bed side
        d = np.maximum(np.maximum(d2, dx), (d2 + dx + edge) / np.sqrt(2))
    else:
        q0, q1 = d2 + edge, dx + edge
        d = np.hypot(np.maximum(q0, 0), np.maximum(q1, 0)) + np.minimum(np.maximum(q0, q1), 0) - edge
    d = np.broadcast_to(d, [len(a) for a in ax]).astype(np.float32) + np.float32(1e-4)
    v, f, _, _ = marching_cubes(d, 0.0, spacing=(h, h, h))
    return solid(v + org, f).simplify(0.01)


# ---------------------------------------------------------------- exact solids
def frame(axis, up=None):
    """3x3 rotation whose third column is `axis`."""
    a = np.asarray(axis, float)
    a = a / np.linalg.norm(a)
    u = np.asarray(up if up is not None else ([1, 0, 0] if abs(a[0]) < 0.9 else [0, 1, 0]), float)
    x = u - a * (u @ a)
    x /= np.linalg.norm(x)
    return np.c_[x, np.cross(a, x), a]


def place(m, R, t=(0, 0, 0)):
    return m.transform(np.c_[np.asarray(R, float), np.asarray(t, float)])


def cyl(r, p0, p1, r1=None, seg=SEG):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    L = np.linalg.norm(p1 - p0)
    return place(mf.Manifold.cylinder(L, r, r if r1 is None else r1, seg), frame(p1 - p0), p0)


def box(lo, hi):
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    return mf.Manifold.cube(hi - lo).translate(lo)


def hull(*clouds):
    return mf.Manifold.hull_points(np.vstack(clouds).astype(float))


def prism(poly, x0, x1):
    """Exact extrusion of a (y, z) profile along x."""
    polys = [np.asarray(poly.exterior.coords)[:-1]] + [np.asarray(i.coords)[:-1] for i in poly.interiors]
    cs = mf.CrossSection.even_odd(polys) if hasattr(mf.CrossSection, "even_odd") else mf.CrossSection(polys, mf.FillRule.EvenOdd)
    m = mf.Manifold.extrude(cs, x1 - x0)
    return place(m, np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]]), (x0, 0, 0))


def soft(poly, convex=0.0, concave=0.0):
    """Round the outer corners by `convex` and the inner ones by `concave`."""
    p = poly
    if convex:
        p = p.buffer(-convex, quad_segs=24).buffer(convex, quad_segs=24)
    if concave:
        p = p.buffer(concave, quad_segs=24).buffer(-concave, quad_segs=24)
    return p


def octagon(r, k=5.0):
    """Octagon around a circle of radius r, corners rounded by k: round to the
    eye, but it lies flat on the bed and never overhangs past 45 degrees."""
    a = np.radians(22.5 + 45 * np.arange(8))
    R = r / np.cos(np.radians(22.5))
    return Polygon(np.c_[R * np.cos(a), R * np.sin(a)]).buffer(-k).buffer(k, quad_segs=16)
