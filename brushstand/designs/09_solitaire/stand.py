"""09 SOLITAIRE: the brush set like a gemstone. An emerald-cut plinth with
a hobnail (clous de Paris) girdle holds the charger flush; four faceted
prongs rise from its corner facets and close in around the handle without
touching it. The prong tips are a gold filament change."""
import manifold3d as mf
import numpy as np

import luxe

MARGIN = 10.0          # plinth beyond the pocket
CORNER = 15.0          # emerald corner cut
PAVILION = 10.0        # height of the lower facets
CROWN = 9.0            # height of the upper facets
TIP_UP = 82.0          # prong tips above the brush seat
TIP_R = 19.0           # inner radius at the tips (handle radius 15.5)
GOLD = 22.0            # gold length of each prong tip
GAP = 16.0


def octagon(a, b, c):
    return np.array([(a, -b + c), (a, b - c), (a - c, b), (-a + c, b),
                     (-a, b - c), (-a, -b + c), (-a + c, -b), (a - c, -b)], dtype=float)


def hobnail(a, b, c, z0, z1):
    """Diamond-based pyramids on the flat girdle facets."""
    ring = octagon(a, b, c)
    pts = []
    s, h = 2.6, 1.2
    out = None
    for i in range(8):
        p0, p1 = ring[i], ring[(i + 1) % 8]
        e = p1 - p0
        L = np.linalg.norm(e)
        u = e / L
        nrm = np.array([u[1], -u[0]])
        rows = int((z1 - z0 - 2 * s) // s) + 1
        for r in range(max(rows, 0)):
            z = (z0 + z1) / 2 - (rows - 1) * s / 2 + r * s
            d = 3.4 + (s if r % 2 else 0)
            while d <= L - 3.4:
                q = p0 + u * d
                corners = [(*(q + u * du - nrm * 0.3), z + dz) for du, dz in ((s, 0), (0, s), (-s, 0), (0, -s))]
                corners += [(*(q + u * du), z + dz) for du, dz in ((s, 0), (0, s), (-s, 0), (0, -s))]
                corners.append((*(q + nrm * h), z))
                py = mf.Manifold.hull_points(np.array(corners, dtype=float))
                out = py if out is None else out + py
                d += 2 * s
    return out


def prong(x, ang, ri0, z0, zt):
    rings = []
    a = np.radians(ang)
    u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])

    def ring(ri, t, w, z):
        rc = ri + t / 2
        prof = ((-t / 2, 0), (-t / 4, w / 2), (t / 4, w / 2), (t / 2, 0), (t / 4, -w / 2), (-t / 4, -w / 2))
        return np.array([(*(np.array([x, 0]) + u * (rc + du) + v * dv), z) for du, dv in prof])

    for s in np.linspace(0, 1, 36):
        ri = ri0 - (ri0 - TIP_R) * s ** 1.6 + 4.0 * np.sin(np.pi * s)
        t, w = 9.0 - 4.6 * s, 17.0 - 11.0 * s
        rings.append(ring(ri, t, w, z0 + (zt - z0) * s))
    rings.append(ring(TIP_R + 0.6, 3.0, 3.4, zt + 3.0))
    rings.append(ring(TIP_R + 1.4, 1.2, 1.4, zt + 4.5))
    return luxe.loft(rings)


def build(brand, n):
    f = luxe.iface(brand)
    flush, seat = f["flush"], f["seat"]
    a1, b = f["pw"] / 2 + MARGIN, f["pd"] / 2 + MARGIN
    pitch = 2 * a1 + GAP - 8
    xs = [0.0] if n == 1 else [-pitch / 2, pitch / 2]
    a = a1 if n == 1 else pitch / 2 + a1
    g0, g1 = PAVILION, flush - CROWN
    body = luxe.hull((octagon(a - 8, b - 8, CORNER - 3), 0), (octagon(a, b, CORNER), g0),
                     (octagon(a, b, CORNER), g1), (octagon(a - 6, b - 6, CORNER - 3), flush))
    nail = hobnail(a, b, CORNER, g0, g1)
    if nail is not None:
        body += nail
    zt = seat + TIP_UP
    corner = np.array([a1 - CORNER / 2, b - CORNER / 2])
    r0 = np.linalg.norm(corner) - 7.0
    base_ang = np.degrees(np.arctan2(corner[1], corner[0]))
    for x in xs:
        for ang in (base_ang, 180 - base_ang, 180 + base_ang, -base_ang):
            body += prong(x, ang, r0 - 4.5, flush - 7.0, zt)
    for x in xs:
        pk = luxe.pocket_poly(f, x, 0, 0)
        body -= luxe.extrude(luxe.coords(pk), -1, flush + 1)
        body -= luxe.hull((luxe.coords(pk), flush - 0.8),
                          (luxe.coords(pk.buffer(0.8, join_style=2)), flush + 0.05))
        body -= luxe.extrude(luxe.coords(pk), flush, flush + 30)     # nothing over the charger
        body -= luxe.cord_slot(f, x, 0, 0, b + 20)
    return {"parts": {"stand": body}, "brushes": [[x, 0, 0] for x in xs],
            "removal": "up", "bays": [], "split_z": float(zt - GOLD)}
