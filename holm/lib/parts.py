"""The HOLM parts. Every function returns a Part in its *use* position:

  rods run along x, y or z;  z is up;  boards rest on z = 0 where noted.
  part.up = the direction that points up on the print bed.
"""
from dataclasses import dataclass, field
import functools
import numpy as np
import manifold3d as mf
from shapely.affinity import rotate, translate
from shapely.geometry import Point, Polygon, box as rect, LineString
from shapely.ops import unary_union

import kit as k
from params import *          # noqa: F401,F403

A = OFFSET / 2
S2, S3 = 2 ** 0.5, 3 ** 0.5
DIAG = np.ones(3) / S3


@dataclass
class Part:
    name: str
    body: mf.Manifold
    up: tuple = (0, 0, 1)
    accent: bool = False                 # printed in the key colour
    extra: dict = field(default_factory=dict)

    def printable(self):
        R = k.frame(self.up).T
        m = k.place(self.body, R)
        b = m.bounding_box()
        return m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]])


# =================================================================== KEY
def key_section(r, shrink=0.0):
    """Rounded triangle; one face looks along +x."""
    a = np.radians([60, 180, 300])
    t = Polygon(np.c_[2 * r * np.cos(a), 2 * r * np.sin(a)])
    return np.asarray(t.buffer(-KEY_ROUND).buffer(KEY_ROUND - shrink, quad_segs=10).exterior.coords)[:-1]


def key_solid(s0=KEY_TIP, s1=KEY_HEAD, grow=0.0):
    """KEY along +z, contact point at z = 0, face normals at 0/120/240 deg."""
    def sec(s, shrink):
        p = key_section(KEY_R + KEY_TAPER * s + grow, shrink)
        return np.c_[p, np.full(len(p), s)]
    return k.hull(sec(s0, 2.0), sec(s0 + 0.6, 1.1), sec(s0 + 2, 0), sec(s1 - 1.5, 0), sec(s1 - 0.45, 0.45), sec(s1, 1.5))


KEY_S = (-20.0, 25.0)


def _key_part(name, s):
    # bed face: the face that looks along +x (tilted by the taper)
    n = np.array([1, 0, -KEY_TAPER])
    return Part(name, key_solid(*s), up=tuple(-n), accent=True)


def key_long():
    return _key_part("KEY", (KEY_TIP, KEY_HEAD))


def key_short():
    return _key_part("KEY-S", KEY_S)


# ================================================================== KNOT / LINK
AXES = {  # rod axis: point on it (base hand "R")
    "x": (np.array([0, A, -A]), np.array([1.0, 0, 0])),
    "y": (np.array([-A, 0, A]), np.array([0, 1.0, 0])),
    "z": (np.array([A, -A, 0]), np.array([0, 0, 1.0])),
}
KNOT_FILLET = 15.0       # blend between the three sleeves: this is where the strength is
LINK_FEET = 26.0        # a LINK has only two sleeves to stand on, so its feet are larger
KNOT_FEET = 30.0        # print face: three flats this far from the centre, on the tip side of the KEY
KEY_FRAME = k.frame(DIAG, AXES["z"][0])     # key +x face looks at the z rod


def _knot(rods):
    mouth = R_OUT - 1.3

    def f(x, y, z):
        ds = []
        for name, (p, _) in AXES.items():
            c = dict(x=x, y=y, z=z)
            t = c[name] if name in c else None
            o = [(c[q], p["xyz".index(q)]) for q in "xyz" if q != name]
            r2 = np.hypot(o[0][0] - o[0][1], o[1][0] - o[1][1])
            if name in rods:
                ds.append(k.sleeve(r2, t, SLEEVE, R_OUT, mouth, 2.2))
            else:           # solid stub: the third shoulder for the KEY
                ds.append(k.sleeve(r2, t - 4.5, 10.5, R_OUT - 2.3, R_OUT - 4.5, 4.0))     # short on the bed side
        d = k.smin(k.smin(ds[0], ds[1], KNOT_FILLET), ds[2], KNOT_FILLET)
        s = (x + y + z) / S3      # three small feet: a stable stance on the bed
        return k.smax(k.smax(d, -s - (KNOT_FEET if len(rods) == 3 else LINK_FEET), 0.6), s - 34.0, 1.0)

    m = k.skin(f, (-37,) * 3, (37,) * 3, 0.5)
    up = DIAG
    for n in rods:
        p, a = AXES[n]
        m -= k.cyl(BORE / 2, p - a * 60, p + a * 60)
        # lift the bore crown 0.5 mm: a drooping print line never touches the rod
        e = up - a * (up @ a)
        e /= np.linalg.norm(e)
        m -= k.cyl(BORE / 2 - 0.35, p + e * 0.85 - a * 60, p + e * 0.85 + a * 60)
    r = KEY_R + KEY_TAPER * 31 + KEY_CLR       # room for the KEY from either end
    sec = key_section(r)
    chan = k.hull(np.c_[sec, np.full(len(sec), -60)], np.c_[sec, np.full(len(sec), 60)])
    chan = k.place(chan, KEY_FRAME)
    for n in "xyz":
        if n not in rods:       # the stub keeps the exact surface a rod would have
            p, a = AXES[n]
            out = p / np.linalg.norm(p) * (BORE - ROD) / 2
            chan -= k.cyl(ROD / 2 - CRUSH + 0.1, p + out - a * 15, p + out + a * 15)
    return max((m - chan).decompose(), key=lambda q: q.volume())


@functools.lru_cache(None)
def knot(hand="R"):
    m = _knot("xyz")
    if hand == "L":
        m = m.mirror([1, -1, 0])          # mirror plane contains the diagonal
    return Part(f"KNOT-{hand}", m, up=tuple(DIAG))


@functools.lru_cache(None)
def link(hand="R"):
    """Two crossing rods (y and z in the base hand); x is a closed stub."""
    m = _knot("yz")
    if hand == "L":
        m = m.mirror([1, 0, 0])
    return Part(f"LINK-{hand}", m, up=tuple(DIAG * ([-1, 1, 1] if hand == "L" else 1)))


# ================================================================== lying parts
PHI = np.arctan(2 * KEY_TAPER)          # tilt that keeps the V ridge straight
_ef = np.array([-np.sin(PHI), -np.cos(PHI)])        # (x, u): face that meets the rod
_es = np.array([np.cos(PHI), -np.sin(PHI)])
_N = (_ef - KEY_TAPER * _es) / np.hypot(1, KEY_TAPER)
_P = np.array([0, -(BORE - ROD) / 2])
_O = _P - _N * (ROD / 2 - CRUSH) - _ef * KEY_R
RIDGE = (_O - 2 * KEY_R * _ef)[1]        # sharp apex, measured from the bore axis
NOSE = RIDGE - KEY_ROUND                 # real end of the KEY


def seat_poly(grow=0.12):
    """KEY channel in (u, v): u from the bore axis towards the KEY, v along it."""
    u0, ap = 8.2, RIDGE + 2 * grow
    h = (ap - u0) * np.tan(np.pi / 6)
    t = Polygon([(ap, 0), (u0, h), (u0, -h)])
    return t.buffer(-3).buffer(3).union(Polygon([(ap - 12, 12 * np.tan(np.pi / 6)), (u0, h), (u0, -h), (ap - 12, -12 * np.tan(np.pi / 6))]))


def yz(poly, origin, u_dir):
    """Map a (u, v) polygon into the (y, z) plane. v_dir = u_dir turned +90."""
    c, s = u_dir
    from shapely.affinity import affine_transform
    return affine_transform(poly, [c, -s, s, c, origin[0], origin[1]])


def key_in_seat(origin, u_dir, side=1):
    """4x4 placement of a KEY in a seat (origin on the bore axis, in y/z)."""
    c, s = u_dir
    U, V, X = np.array([0, c, s]), np.array([0, -s, c]), np.array([1.0, 0, 0])
    ez = X * _es[0] * side + U * _es[1]
    ex = X * _ef[0] * side + U * _ef[1]
    ey = np.cross(ez, ex)
    R = np.c_[ex, ey, ez]
    t = np.array([0, *origin]) + X * _O[0] * side + U * _O[1]
    T = np.eye(4)
    T[:3, :3], T[:3, 3] = R, t
    return T


def dual(profile, plan, edge=1.6, h=0.5):
    """Body = (y, z) profile  AND  (x, y) plan, with soft edges."""
    x0, y0, x1, y1 = plan.bounds
    a0, z0, a1, z1 = profile.bounds
    lo, hi = (x0, max(y0, a0), z0), (x1, min(y1, a1), z1)
    ax, org = k.grid(lo, hi, h)
    d0 = k.poly_distance(profile, ax[1], ax[2])[None] + edge
    d1 = k.poly_distance(plan, ax[0], ax[1])[:, :, None] + edge
    d = np.hypot(np.maximum(d0, 0), np.maximum(d1, 0)) + np.minimum(np.maximum(d0, d1), 0) - edge
    d = np.broadcast_to(d, [len(a) for a in ax]).astype(np.float32) + np.float32(1e-4)
    v, f, _, _ = k.marching_cubes(d, 0.0, spacing=(h, h, h))
    return k.solid(v + org, f).simplify(0.01)


def nose_plan(y1, back_r=5.0):
    """Plan of a lying part: octagonal nose around the rod, straight behind."""
    o = k.octagon(R_OUT, 4.0)
    b = rect(-HALF_W, 0, HALF_W, y1)
    b = b.buffer(-back_r).buffer(back_r).union(rect(-HALF_W, 0, HALF_W, 12))
    return o.union(b)


def bore(p0, p1, crown=(1, 0, 0)):
    """Rod bore that prints lying: 45 degree roof with a 9 mm flat crown."""
    m = k.cyl(BORE / 2, p0, p1)
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    L = np.linalg.norm(p1 - p0)
    R = k.frame(p1 - p0, crown)
    r, t = BORE / 2, 15.6
    roof = Polygon([(r / S2, r / S2), (t, r * S2 - t), (t, -(r * S2 - t)), (r / S2, -r / S2)])
    pts = np.asarray(roof.exterior.coords)[:-1]
    m2 = k.place(k.hull(np.c_[pts, np.zeros(4)], np.c_[pts, np.full(4, L)]), R, p0)
    return m + m2


def screw(p, d, length, head_depth=40.0):
    """Clearance for the system screw (4 x 16): enters along d, head side open."""
    p, d = np.asarray(p, float), np.asarray(d, float)
    return (k.cyl(SCREW_D / 2, p - d * 1, p + d * (length + 1), seg=48)
            + k.cyl(SCREW_D / 2, p - d * 2.4, p, r1=SCREW_D / 2, seg=48)
            + k.cyl(SCREW_HEAD / 2, p - d * head_depth, p, seg=48)
            + k.cyl(SCREW_HEAD / 2, p - d * 0.01, p + d * 1.9, r1=SCREW_D / 2, seg=48))


def _seat_cut(origin, u_dir):
    return k.prism(yz(seat_poly(), origin, u_dir), -40, 40)


# ---------------------------------------------------------------- PERCH
PERCH_KEY_Z = -29.0


def _perch(reach, root, tip, name):
    sleeve = rect(-R_OUT, -47, R_OUT, 9)
    arm = Polygon([(0, -0.8), (reach, -0.8), (reach, -tip), (root[0], root[1]), (19, -47), (0, -47)])
    prof = k.soft(sleeve.union(arm), 3.2, 7.0)
    prof = prof.difference(rect(R_OUT + 0.6, -0.8, 400, 60))       # square seat for the board edge
    # the board sits on a raised pad far from the post: load there locks the grip
    pad = k.soft(rect(reach - 42, -5, reach - 5, 0.0), 0.7)
    prof = prof.union(pad)
    m = dual(prof, nose_plan(reach, 7.0), 1.6)
    m -= bore((0, 0, -80), (0, 0, 40))
    m -= _seat_cut((0, PERCH_KEY_Z), (1, 0))
    yb = reach - 22
    m -= screw((0, yb, -6.5), (0, 0, 1), 20)
    return Part(name, m, up=(1, 0, 0), extra={"seat": [((0, PERCH_KEY_Z), (1, 0))], "screw": (0, yb, -6.5)})


@functools.lru_cache(None)
def perch():
    return _perch(88, (40, -43), 9, "PERCH")


@functools.lru_cache(None)
def perch_xl():
    return _perch(188, (42, -45), 9, "PERCH-XL")


# ---------------------------------------------------------------- ANCHOR
WALL_Y = 45.0


@functools.lru_cache(None)
def anchor():
    """Holds a rod parallel to a wall (wall at y = +45)."""
    prof = unary_union([rect(-R_OUT, -24, R_OUT, 24),
                        Polygon([(0, -24), (20, -24), (WALL_Y - 3, -17), (WALL_Y - 3, 17), (20, 24), (0, 24)]),
                        rect(WALL_Y - 6.5, -46, WALL_Y, 46)])
    prof = k.soft(prof, 2.4, 7.0).intersection(rect(-50, -60, WALL_Y, 60))
    m = dual(prof, nose_plan(WALL_Y + 4, 1.0), 1.2)
    m = m.trim_by_plane([0, -1, 0], -WALL_Y + 0.0)
    m -= bore((0, 0, -50), (0, 0, 50))
    m -= _seat_cut((0, 0), (1, 0))
    for z in (-36, 36):
        m -= k.cyl(2.6, (0, 20, z), (0, 60, z), seg=48)
        m -= k.cyl(5.2, (0, 10, z), (0, WALL_Y - 5.2, z), seg=48)
        m -= k.cyl(5.2, (0, WALL_Y - 5.21, z), (0, WALL_Y - 2.6, z), r1=2.6, seg=48)
    return Part("ANCHOR", m, up=(1, 0, 0), extra={"seat": [((0, 0), (1, 0))]})


# ---------------------------------------------------------------- SPLICE
@functools.lru_cache(None)
def splice():
    """Joins two rods end to end."""
    H, K = 64, 30
    prof = unary_union([rect(-R_OUT, -H, R_OUT, H),
                        Polygon([(0, -H + 6), (20, -H + 6), (NOSE + 5, -K - 8), (NOSE + 5, K + 8), (20, H - 6), (0, H - 6)])])
    m = dual(k.soft(prof, 4, 8), nose_plan(NOSE + 5, 5.0), 1.6)
    for s in (-1, 1):
        m -= bore((0, 0, s * 1.2), (0, 0, s * 80))
        m -= _seat_cut((0, s * K), (1, 0))
    return Part("SPLICE", m, up=(1, 0, 0), extra={"seat": [((0, -K), (1, 0)), ((0, K), (1, 0))]})


# ---------------------------------------------------------------- LEG
LEG_TILT = 12.0
LEG_DEPTH = 8.0      # rod end below the board


@functools.lru_cache(None)
def leg():
    """Screws under a board and holds one leg, splayed 12 degrees (foot to -y)."""
    t = np.radians(LEG_TILT)
    d = np.array([-np.sin(t), -np.cos(t)])              # (y, z) down the leg
    u = np.array([np.cos(t), -np.sin(t)])               # towards the KEY
    K, L = 42.0, 66.0

    def q(a, b):                                        # a along u, b down the leg
        return tuple(a * u + b * d)
    body = Polygon([q(-R_OUT, 0), q(R_OUT + 4, 0), q(NOSE + 5, 26), q(NOSE + 5, K + 8), q(R_OUT, L), q(-R_OUT, L)])
    prof = k.soft(unary_union([rect(-46, -7, 70, 4), body]), 3.0, 9.0).intersection(rect(-90, -90, 90, 0))
    m = dual(prof, rect(-HALF_W, -46, HALF_W, 70).buffer(-5).buffer(5), 1.2)
    m -= bore((0, *(d * LEG_DEPTH / np.cos(t))), (0, *(d * 90)))
    o = d * K
    m -= k.prism(yz(seat_poly(), o, u), -40, 40)
    for y in (-37.5, 60):
        for x in (-11, 11):
            m -= screw((x, y, -6.2), (0, 0, 1), 20)
    return Part("LEG", m, up=(1, 0, 0), extra={"seat": [(tuple(o), tuple(u))], "dir": d})


CROWN_TILT = float(np.degrees(np.arccos(1 / S3)))     # rods of a KNOT stood on its diagonal
CROWN_L0 = 26.0


@functools.lru_cache(None)
def crown():
    """Screws a table top onto a rod that leans at 54.7 degrees: with a KNOT stood
    on its diagonal, three of them make a table. Board at z = 0, the rod runs
    down towards -y. No KEY: the KNOT already holds the rod."""
    t = np.radians(CROWN_TILT)
    d, n = np.array([-np.sin(t), -np.cos(t)]), np.array([np.cos(t), -np.sin(t)])
    L1, R = CROWN_L0 + 32, BORE / 2 + 4.2

    def q(a, b):
        return tuple(a * n + b * d)
    body = Polygon([q(-R, 0), q(-R, L1), q(R, L1), q(R, 4), (26, 0)])
    prof = k.soft(unary_union([body, rect(-52, -4, 48, 4), rect(0, -7, 48, 4)]), 2.5, 8.0).intersection(rect(-90, -90, 90, 0))
    b = prof.bounds
    m = dual(prof, _plan(b[0], b[2], 5), 1.2)
    p0, p1 = (0, *(d * CROWN_L0)), (0, *(d * 120))
    rib = k.place(_ribs(BORE / 2, 0, 31), k.frame(np.subtract(p1, p0)), p0)
    m -= bore(p0, p1) - rib
    for x in (-11, 11):
        m -= screw((x, 37, -6.2), (0, 0, 1), 20)
    m = max(m.decompose(), key=lambda g: g.volume())
    return Part("CROWN", m, up=(1, 0, 0), extra={"dir": d})


# ================================================================== snap parts
def clip_poly(open_dir=-90.0, wrap=CLIP_WRAP, t=CLIP_T):
    """C-clip around a rod; open_dir = direction of the mouth in degrees."""
    half = wrap / 2
    c = open_dir + 180
    a = np.radians(np.linspace(c - half, c + half, 80))
    rm = CLIP_R + t / 2
    arc = LineString(np.c_[rm * np.cos(a), rm * np.sin(a)]).buffer(t / 2, quad_segs=12)
    tips = []
    for s in (-1, 1):        # flared tips lead the rod in
        e = np.radians(c + s * (half + 1))
        tips.append(Point((rm + 0.9) * np.cos(e), (rm + 0.9) * np.sin(e)).buffer(t / 2 + 0.55, quad_segs=12))
    return unary_union([arc, *tips]).difference(Point(0, 0).buffer(CLIP_R, quad_segs=48))


def snap(profile, half, edge=1.0):
    return k.soft_extrude(profile, half, edge=edge, h=0.45, chamfer=True)


@functools.lru_cache(None)
def saddle():
    """Board rest on a rod along x. Board underside at z = 14 + SADDLE_H."""
    top = ROD / 2 + SADDLE_H
    pad = unary_union([rect(-29, top - 7, 29, top),
                       Polygon([(-16, top - 4), (16, top - 4), (13, 6), (-13, 6)]).difference(Point(0, 0).buffer(CLIP_R))])
    prof = k.soft(unary_union([clip_poly(), pad]), 0.9, 5.0).difference(Point(0, 0).buffer(CLIP_R, quad_segs=48))
    m = snap(prof, 12.0)
    for y in (-22.5, 22.5):
        m -= screw((0, y, top - 6.2), (0, 0, 1), 20, 30)
    return Part("SADDLE", m, up=(1, 0, 0), extra={"top": top})


@functools.lru_cache(None)
def runner():
    """Drawer rail on a rod along x; the channel opens towards -y."""
    f, s = RUN_FLOOR, RUN_SLOT
    block = rect(-13.5, f - 6, RUN_OUT + 4.0, f + s + 4.2)
    web = Polygon([(-13.5, f - 4), (RUN_OUT + 4, f - 4), (14, 4), (-14, 4)]).difference(Point(0, 0).buffer(CLIP_R))
    prof = k.soft(unary_union([clip_poly(), block, web]), 1.0, 4.0)
    slot = rect(-20, f, RUN_OUT + 0.6, f + s).union(Polygon([(-20, f - 1), (-12.4, f), (-12.4, f + s), (-20, f + s + 1)]))
    prof = prof.difference(Point(0, 0).buffer(CLIP_R, quad_segs=48)).difference(slot)
    return Part("RUNNER", snap(prof, RUN_LEN / 2, 1.0), up=(1, 0, 0))


@functools.lru_cache(None)
def hook():
    """Coat hook on a rod along x; the front is +y."""
    t, zb, r = 8.5, -46.0, 16.0
    a = np.radians(np.linspace(180, 372, 60))
    arc = np.c_[-1 + r * np.cos(a), zb + r * np.sin(a)]
    path = np.vstack([[(-CLIP_R - t / 2, 0)], [(-CLIP_R - t / 2 + 0.6, -14)], arc])
    j = LineString(path).buffer(t / 2, quad_segs=16)
    tip = Point(arc[-1]).buffer(t / 2 + 1.1, quad_segs=16)
    prof = k.soft(unary_union([clip_poly(-38), j, tip]), 1.2, 4.0).difference(Point(0, 0).buffer(CLIP_R, quad_segs=48))
    return Part("HOOK", snap(prof, 11.0, 1.2), up=(1, 0, 0))


@functools.lru_cache(None)
def cup():
    """Cup on a post along z (pens, a 60 mm plant pot, cutlery); front +y."""
    R, H, w = 34.0, 62.0, 2.4
    yc = CLIP_R + CLIP_T - 0.6 + R
    clip = clip_poly(-90, 240)
    outer = k.soft(unary_union([clip, Point(0, yc).buffer(R, quad_segs=48)]), 0.9, 6.0).difference(Point(0, 0).buffer(CLIP_R, quad_segs=48))
    # soft_extrude runs along x with a (y, z) profile: turn it upright
    m = k.soft_extrude(outer, H / 2, edge=1.0, h=0.5, chamfer=True)
    m = k.place(m, np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]]), (0, 0, H / 2))
    m -= k.cyl(R - w, (0, yc, 2.6), (0, yc, H + 5))
    return Part("CUP", m, up=(0, 0, 1))


# ================================================================== ends
def _ribs(r, z0, z1, n=6, h=0.35):
    ms = []
    for i in range(n):
        a = 2 * np.pi * i / n
        c = np.array([np.cos(a), np.sin(a), 0]) * (r + 1.0 - h)
        ms.append(k.cyl(1.0, c + [0, 0, z0], c + [0, 0, z1], seg=24))
    return mf.Manifold.batch_boolean(ms, mf.OpType.Add)


CAP_SKIRT = 9.0


def _turn(pts, r=0.0, seg=120):
    """Revolve an (r, z) outline around z; convex corners softened by r."""
    o = Polygon([(-x, z) for x, z in reversed(pts)] + list(pts))
    o = k.soft(o, r) if r else o
    half = o.intersection(rect(0, -999, 999, 999))
    return mf.Manifold.revolve(mf.CrossSection([k_ccw(np.asarray(half.exterior.coords)[:-1])]), seg)


@functools.lru_cache(None)
def cap():
    """Bevelled end cap: hides the saw cut. In TPU it is a non-slip foot that
    also works on slanted legs. The rod end is at z = 0, the rod below."""
    R, H, B = ROD / 2 + 2.3, 6.5, 6.0
    m = _turn([(0, -CAP_SKIRT), (R, -CAP_SKIRT), (R, H - B), (R - B, H), (0, H)], 1.2)
    m -= k.cyl(ROD / 2 + 0.25, (0, 0, -30), (0, 0, 0)) - _ribs(ROD / 2 + 0.25, -7.5, 0)
    return Part("CAP", m, up=(0, 0, -1))


THREAD = dict(r=9.5, e=0.9, p=6.0)


def thread(r, length):
    """Round self-supporting thread: an off-centre circle, twisted."""
    cs = mf.CrossSection.circle(r, 72).translate([THREAD["e"], 0])
    return mf.Manifold.extrude(cs, length, int(length / 0.25), 360 * length / THREAD["p"])


@functools.lru_cache(None)
def foot():
    """Post end, rod bottom at z = 0. The PAD screws in from below."""
    m = _turn([(0, -22), (17.3, -22), (19.3, -20), (18.2, 24), (0, 24)], 0.8)
    m -= k.cyl(ROD / 2 + 0.3, (0, 0, 0), (0, 0, 40)) - _ribs(ROD / 2 + 0.3, 0, 23)
    m -= thread(THREAD["r"] + 0.35, 14.5).translate([0, 0, -22])
    m -= k.cyl(10.9, (0, 0, -22.1), (0, 0, -20.7), r1=9.4, seg=72)
    m -= k.cyl(11.0, (0, 0, -7.9), (0, 0, -2.6), r1=5.6, seg=72)      # 45 degree roof
    return Part("FOOT", m, up=(0, 0, 1))


@functools.lru_cache(None)
def pad():
    """Levelling pad, 0 to 8 mm. Top of the disc at z = 0. Flat underside for felt."""
    m = _turn([(0, -7), (18.5, -7), (20, -5.5), (20, -1.5), (18.5, 0), (0, 0)], 0.6)
    bolt = thread(THREAD["r"], 14.0).translate([0, 0, -0.5])
    m += bolt ^ k.cyl(23, (0, 0, -1), (0, 0, 13.5), r1=8.6)
    return Part("PAD", m, up=(0, 0, 1))


# ================================================================== drawer
C_SIZE, C_IN, C_DEPTH = 22.0, 2.6, 10.0


@functools.lru_cache(None)
def corner():
    """Drawer corner for 6 mm plywood; stands at the origin corner, panels run
    along +x and +y. Same part on all four corners."""
    s = PLY + 0.3
    body = rect(0, 0, C_SIZE, C_SIZE)
    body = body.buffer(-9).buffer(9, quad_segs=24).intersection(rect(0, 0, 14, 14)).union(
        k.soft(unary_union([rect(0, 9, C_SIZE, C_SIZE), rect(9, 0, C_SIZE, C_SIZE)]), 2.0).difference(rect(-1, -1, 9, 9)))
    body = body.difference(Point(C_SIZE, C_SIZE).buffer(5.5))
    a = rect(C_SIZE - C_DEPTH, C_IN, C_SIZE + 5, C_IN + s)
    b = rect(C_IN, C_SIZE - C_DEPTH, C_IN + s, C_SIZE + 5)
    bumps = [Point(17, C_IN - 0.55).buffer(0.9), Point(C_IN - 0.55, 17).buffer(0.9)]   # grip the panel
    prof = body.difference(a).difference(b).union(unary_union(bumps).intersection(body.buffer(0.1).union(a).union(b)))
    prof = max(getattr(prof, "geoms", [prof]), key=lambda g: g.area)
    m = k.soft_extrude(prof, DRAWER_H / 2, edge=0.8, h=0.4, chamfer=True)
    m = k.place(m, np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]]), (0, 0, DRAWER_H / 2))
    c = 13.4
    for z0, z1 in ((-1, 15), (DRAWER_H - 15, DRAWER_H + 1)):
        m -= k.cyl(1.6, (c, c, z0), (c, c, z1), seg=32)
    return Part("CORNER", m, up=(0, 0, 1), extra={"hole": c})


@functools.lru_cache(None)
def pull():
    """Handle that clips over the top edge of a 6 mm panel. The panel's top edge
    is at z = 0, its front face at y = -PLY/2, front = -y; runs along x."""
    s = PLY + 0.15
    u = rect(-s / 2 - 2.6, -20, s / 2 + 2.2, 3.0)
    lip = LineString([(-3, 1.2), (-11, 1.0), (-16.5, -2.0), (-18.5, -8)]).buffer(1.9, quad_segs=12)
    prof = k.soft(unary_union([u, lip]), 0.9, 5.0)
    prof = prof.difference(rect(-s / 2, -30, s / 2, 0))
    prof = prof.union(Point(s / 2 + 0.6, -14).buffer(0.95)).union(Point(-s / 2 - 0.6, -14).buffer(0.95))
    return Part("PULL", snap(prof, 45.0, 0.8), up=(1, 0, 0), accent=True)


# ================================================================== in-plane joints
def _lying(name, prof, bores, seats, plan, holes=(), edge=1.6, **extra):
    m = dual(prof, plan, edge)
    for p0, p1 in bores:
        m -= bore((0, *p0), (0, *p1))
    for o, u in seats:
        m -= _seat_cut(o, u)
    for h in holes:
        m -= h
    m = max(m.decompose(), key=lambda q: q.volume())
    return Part(name, m, up=(1, 0, 0), extra={"seat": list(seats), **extra})


def _plan(y0, y1, c=6.0):
    """Plan of a lying part with 45 degree chamfered ends."""
    w = HALF_W
    return Polygon([(-w + c, y0), (w - c, y0), (w, y0 + c), (w, y1 - c), (w - c, y1), (-w + c, y1), (-w, y1 - c), (-w, y0 + c)]).buffer(-3).buffer(3)


SOCKET = 17.0        # a butting rod starts this far from the axis it meets
REACH = 80.0         # mouth of a butt socket


def _butt(name, through):
    """Two rods in ONE plane: along z (through or butting) and butting along +y."""
    z0 = -R_OUT
    prof = unary_union([rect(-R_OUT, z0, R_OUT, REACH), rect(0, z0, REACH, R_OUT),
                        Polygon([(0, 0), (REACH - 4, 0), (REACH - 9, 24), (62, NOSE + 5), (50, NOSE + 5), (34, 34), (NOSE + 5, 50), (NOSE + 5, 62), (24, REACH - 9), (0, REACH - 4)])])
    prof = k.soft(prof, 4.0, 9.0)
    seats = [((0, 56), (1, 0)), ((56, 0), (0, 1))]
    bz = ((0, -60), (0, 120)) if through else ((0, SOCKET), (0, 120))
    return _lying(name, prof, [bz, ((SOCKET, 0), (120, 0))], seats, _plan(-R_OUT, REACH))


@functools.lru_cache(None)
def tee():
    return _butt("TEE", True)


@functools.lru_cache(None)
def elbow():
    return _butt("ELBOW", False)


BRACE0 = 41.0


@functools.lru_cache(None)
def brace():
    """Diagonal at 45 degrees on a through rod: stops a tall frame swaying."""
    d, n = np.array([1, 1]) / S2, np.array([1, -1]) / S2

    def q(a, b):
        return tuple(a * d + b * n)
    sock = Polygon([q(0, -R_OUT), q(98, -R_OUT), q(98, R_OUT), q(86, NOSE + 5), q(64, NOSE + 5), q(40, R_OUT + 2), q(0, R_OUT)])
    prof = unary_union([rect(-R_OUT, -50, R_OUT, 34), sock,
                        Polygon([(0, -50), (20, -50), (NOSE + 5, -36), (NOSE + 6, -20), (52, 14), (0, 14)])])
    prof = k.soft(prof, 4.0, 7.0)
    b = prof.bounds
    return _lying("BRACE", prof, [((0, -80), (0, 80)), (tuple(d * BRACE0), tuple(d * 140))],
                  [((0, -28), (1, 0)), (tuple(d * 73), tuple(n))], _plan(-R_OUT, b[2]), start=BRACE0)


@functools.lru_cache(None)
def flange():
    """Rod square to a wall, a ceiling or under a board (mounting face z = 0)."""
    K, L = 40.0, 62.0
    prof = unary_union([rect(-46, -7, 70, 0), rect(-R_OUT, -L, R_OUT, 0),
                        Polygon([(0, 0), (24, 0), (NOSE + 5, -24), (NOSE + 5, -K - 8), (R_OUT, -L), (0, -L)])])
    prof = k.soft(prof.union(rect(-46, -3, 70, 6)), 3.0, 9.0).intersection(rect(-90, -90, 90, 0))
    holes = []
    for y in (-35, 58):
        holes += [k.cyl(2.6, (0, y, -20), (0, y, 5), seg=48), k.cyl(5.2, (0, y, -40), (0, y, -5.2), seg=48),
                  k.cyl(5.2, (0, y, -5.21), (0, y, -2.6), r1=2.6, seg=48)]
    return _lying("FLANGE", prof, [((0, -5), (0, -90))], [((0, -K), (1, 0))], _plan(-46, 70, 4), holes, 1.2)


TEETH, GEAR_R0, GEAR_R1, GEAR_Y, GEAR_H = 24, 6.5, 17.5, -31.0, 2.2


def _gear():
    """Face gear (Hirth): two identical halves mesh in 15 degree steps."""
    ms = []
    for i in range(TEETH):
        a = 2 * np.pi * (i + 0.25) / TEETH      # quarter pitch: the halves mesh at 0, 15, 30 ...
        pts = []
        for r in (GEAR_R0, GEAR_R1 + 1):
            f = r / GEAR_R1
            for da, h in ((-0.116, -1.0), (0.116, -1.0), (-0.116, 0.0), (0.116, 0.0), (-0.012, GEAR_H * f), (0.012, GEAR_H * f)):
                pts.append([h, r * np.cos(a + da), r * np.sin(a + da)])
        ms.append(k.hull(np.array(pts)))
    g = mf.Manifold.batch_boolean(ms, mf.OpType.Add)
    return g ^ k.cyl(GEAR_R1, (-5, 0, 0), (9, 0, 0))


@functools.lru_cache(None)
def swivel():
    """Half of an any-angle joint (15 degree steps). Two halves + one M8 x 90
    bolt with a wing nut. Mating face at x = HALF_W."""
    prof = unary_union([rect(-R_OUT, -26, R_OUT, 26), Point(GEAR_Y, 0).buffer(20, quad_segs=32),
                        Polygon([(0, -26), (20, -26), (NOSE + 5, -9), (NOSE + 5, 9), (20, 26), (0, 26)]), rect(GEAR_Y, -18, 0, 18)])
    b = k.soft(prof, 3.0, 8.0)
    m = dual(b, _plan(-52, NOSE + 5, 5), 1.4)
    m = m.trim_by_plane([-1, 0, 0], -HALF_W + GEAR_H / 2)
    m += _gear().translate([HALF_W - GEAR_H / 2, GEAR_Y, 0])
    m -= bore((0, 0, -60), (0, 0, 60), crown=(1, 0, 0)).trim_by_plane([-1, 0, 0], -(HALF_W - GEAR_H / 2 - 2.0))
    m -= _seat_cut((0, 0), (1, 0))
    m -= k.cyl(4.3, (-40, GEAR_Y, 0), (40, GEAR_Y, 0), seg=48)
    hexa = k.cyl(7.7, (-HALF_W - 1, GEAR_Y, 0), (-HALF_W + 7, GEAR_Y, 0), seg=6)       # captive M8 head or nut
    m -= hexa
    m = max(m.decompose(), key=lambda q: q.volume())
    return Part("SWIVEL", m, up=(1, 0, 0), extra={"seat": [((0, 0), (1, 0))]})


@functools.lru_cache(None)
def saw_guide():
    """Square cuts with any hand saw: lock the rod with a KEY-S and saw in the slot."""
    prof = unary_union([rect(-R_OUT, -40, R_OUT, 58), Polygon([(0, -40), (22, -40), (NOSE + 5, -28), (NOSE + 5, 0), (22, 14), (0, 14)])])
    m = dual(k.soft(prof, 4, 6), _plan(-R_OUT, NOSE + 5), 1.4)
    m -= bore((0, 0, -80), (0, 0, 80)) + _seat_cut((0, -14), (1, 0))
    m -= k.box((-15.2, -60, 36), (60, 60, 37.6))
    return Part("SAW-GUIDE", m, up=(1, 0, 0), extra={"seat": [((0, -14), (1, 0))]})


# ================================================================== boards to boards
BOARD = 18.0
BX_W, BX_D, BX_T = BOARD + 0.4, 34.0, 3.4


def _rib(x, y):
    return Point(x, y).buffer(0.9, quad_segs=12)


def _slot(y0, z0, along, depth):
    """Slot for an 18 mm board: 'along' = +y or +z (unit tuple), with grip bumps."""
    if along[0]:
        s = rect(y0, z0, y0 + 60, z0 + BX_W)
        b = [_rib(y0 + depth - 7, z0 - 0.45), _rib(y0 + depth - 7, z0 + BX_W + 0.45)]
    else:
        s = rect(y0, z0, y0 + BX_W, z0 + 60)
        b = [_rib(y0 - 0.45, z0 + depth - 7), _rib(y0 + BX_W + 0.45, z0 + depth - 7)]
    return s.difference(unary_union(b))


BX_R = BORE / 2 + 3.6            # outer radius around the edge rod
BX_START = BORE / 2 + 2.4        # boards start this far from the rod axis
BX_FACE = 3.0                    # closed front


@functools.lru_cache(None)
def box_l():
    """Corner of a box made of 18 mm boards. A rod runs along every edge (here
    along x, axis at 0,0); the boards leave it along +y and +z. The closed face
    is at x = -BX_FACE, the boards start at x = 0."""
    W, T, D, s0 = BX_W, BX_T, BX_D, BX_START
    h = W / 2 + T
    prof = unary_union([Point(0, 0).buffer(BX_R, quad_segs=48), rect(0, -h, s0 + D, h), rect(-h, 0, h, s0 + D),
                        Polygon([(h, h), (h + 16, h), (h, h + 16)])])
    prof = k.soft(prof, 1.5, 8.0)
    L = 27.0
    m = k.soft_extrude(prof, (L + BX_FACE) / 2, edge=0.9, h=0.4, chamfer=True).translate([(L - BX_FACE) / 2, 0, 0])
    m -= k.prism(_slot(s0, -W / 2, (1, 0), D), 0, 60) + k.prism(_slot(-W / 2, s0, (0, 1), D), 0, 60)
    m -= k.cyl(BORE / 2, (0, 0, 0), (60, 0, 0)) - k.place(_ribs(BORE / 2, 0, 60), k.frame((1, 0, 0)))
    for p, d in (((14, s0 + 22, h - 1.7), (0, 0, -1)), ((14, h - 1.7, s0 + 22), (0, -1, 0))):
        m -= screw(p, d, 20)
    return Part("BOX-L", m, up=(1, 0, 0), extra={"start": s0, "r": BX_R})


@functools.lru_cache(None)
def box_t():
    """Shelf or divider meets a continuous 18 mm side (the side runs along z)."""
    T, W, D = BX_T, BX_W, BX_D
    h = W / 2 + T
    prof = unary_union([rect(-T, -h - 16, 0, h + 16), rect(-T, -h, D, h)])
    prof = k.soft(prof, 1.5, 8.0)
    prof = prof.intersection(rect(-T, -99, 99, 99)).difference(_slot(0.0, -W / 2, (1, 0), D))
    m = k.soft_extrude(prof, 15.0, edge=0.9, h=0.4, chamfer=True)
    m -= screw((0, 25, -W / 2 - 1.7), (0, 0, 1), 20)
    for z in (-h - 8.5, h + 8.5):
        m -= screw((0, -1.2, z), (0, -1, 0), 20)
    return Part("BOX-T", m, up=(1, 0, 0), extra={"t": T})


@functools.lru_cache(None)
def bookend():
    """Grips the front edge of an 18 mm shelf board (top of the board at z = 0,
    its front edge at y = 0); stands anywhere along the shelf."""
    fin = k.soft(Polygon([(-3, 0), (150, 0), (150, 24), (70, 130), (30, 130), (-3, 60)]), 12.0)
    fin = fin.union(rect(-3, 0, 146, 10))
    hole = k.soft(Polygon([(14, 16), (112, 16), (62, 84), (44, 84), (14, 50)]), 9.0)
    clipu = k.soft(unary_union([rect(-3.6, -BX_W - 3.6, 0, 8), rect(-3.6, -BX_W - 3.6, 46, -BX_W), rect(-3.6, 0, 60, 3.0)]), 1.0, 2.0)
    clipu = clipu.union(Point(40, -BX_W + 0.3).buffer(1.1)).difference(rect(0, -BX_W, 45, 0).difference(Point(40, -BX_W + 0.3).buffer(1.1)))
    a = k.soft_extrude(clipu, 13.0, edge=0.9, h=0.5, chamfer=True)
    b = k.soft_extrude(fin.difference(hole).difference(rect(0, -50, 200, 0)), 2.0, edge=0.8, h=0.5, chamfer=True).translate([-11.0, 0, 0])
    return Part("BOOKEND", a + b, up=(1, 0, 0))


# ================================================================== panels and doors
def _panel(clip):
    """Clip plus a 6 mm slot: returns outline, slot and where the panel edge sits."""
    s = PLY + 0.25
    y0 = CLIP_R + CLIP_T - 0.8
    prof = unary_union([clip, rect(y0, -s / 2 - 2.6, y0 + 17, s / 2 + 2.6), rect(CLIP_R + 1, -7.5, y0 + 2, 7.5)])
    prof = k.soft(prof, 0.9, 5.0)
    slot = rect(y0 + 3.4, -s / 2, y0 + 40, s / 2)
    bumps = [Point(y0 + 13, q * (s / 2 + 0.55)).buffer(0.9) for q in (1, -1)]
    prof = prof.union(Point(y0 + 15, s / 2 + 1.3).buffer(1.3)).union(Point(y0 + 15, -s / 2 - 1.3).buffer(1.3))
    return prof, slot.difference(unary_union(bumps)), y0 + 3.4


@functools.lru_cache(None)
def panel():
    """Holds the edge of a 6 mm panel beside a rod (along x); panel towards +y."""
    prof, slot, y = _panel(clip_poly(180))
    hole = Point(0, 0).buffer(CLIP_R, quad_segs=48)
    m = snap(prof.difference(slot).difference(hole), 12.0)
    return Part("PANEL", m, up=(1, 0, 0), extra={"edge": y})


@functools.lru_cache(None)
def hinge():
    """Turns freely on a post (along x here); carries a 6 mm door on a closed floor."""
    r = BORE / 2 + 0.15
    c = clip_poly(180, 236, 4.0)
    c = c.buffer(r - CLIP_R).difference(Point(0, 0).buffer(r, quad_segs=48))
    prof, slot, y = _panel(c)
    hole = Point(0, 0).buffer(r, quad_segs=48)
    prof = prof.difference(hole)
    m = k.soft_extrude(prof, 20.0, edge=1.0, h=0.45, chamfer=True)
    m -= k.prism(slot, -20 + 3.0, 30)
    return Part("HINGE", m, up=(1, 0, 0), extra={"edge": y, "floor": -17.0})


@functools.lru_cache(None)
def latch():
    """Keeps a 6 mm door shut: stop behind it, spring nib in front (front = +z)."""
    prof = k.soft(unary_union([clip_poly(180), rect(CLIP_R + 1, -7.2, 19.5, 3.0), rect(17.5, -7.4, 35, -3.3)]), 0.9, 2.5)
    nib = LineString([(18.8, -4), (19.4, 3.2), (20.2, 5.2)]).buffer(1.25).union(Point(20.9, 5.1).buffer(1.9))
    prof = prof.union(nib).difference(Point(0, 0).buffer(CLIP_R, quad_segs=48)).buffer(0.3).buffer(-0.3)
    return Part("LATCH", snap(prof, 10.0, 0.8), up=(1, 0, 0), extra={"edge": 21.2})


@functools.lru_cache(None)
def collar():
    """Snap ring: a stop on any rod (under a HINGE, beside a hanger)."""
    prof = clip_poly(-90, 240, 4.4)
    return Part("COLLAR", snap(prof, 6.0, 1.2), up=(1, 0, 0))


@functools.lru_cache(None)
def twin():
    """Clips two parallel rods together: joins finished units side by side."""
    c = 21.0
    a = translate(clip_poly(0), c, 0)
    b = translate(clip_poly(180), -c, 0)
    prof = k.soft(unary_union([a, b, rect(-7, -9, 7, 9)]), 0.9, 6.0)
    for s in (-1, 1):
        prof = prof.difference(Point(s * c, 0).buffer(CLIP_R, quad_segs=48))
    return Part("TWIN", snap(prof, 12.0), up=(1, 0, 0), extra={"c": c})


@functools.lru_cache(None)
def cord():
    """Leads a cable along a rod, or hangs a pendant lamp from it."""
    r = 3.7
    yc = CLIP_R + CLIP_T + r + 0.6
    ring = Point(yc, 0).buffer(r + 2.2).difference(Point(yc, 0).buffer(r))
    mouth = Polygon([(yc, 0), (yc + 12, 8.5), (yc + 12, -1.0)])
    prof = unary_union([clip_poly(180), ring, rect(CLIP_R + 1, -4, yc - r - 0.6, 4)])
    prof = k.soft(prof, 0.0, 2.0).difference(Point(yc, 0).buffer(r)).difference(mouth).buffer(-0.6).buffer(0.6)
    prof = prof.difference(Point(0, 0).buffer(CLIP_R, quad_segs=48))
    return Part("CORD", snap(prof, 6.0, 0.8), up=(1, 0, 0), extra={"y": yc})


# ================================================================== upright snap-ons (rod along z)
def _upright(outline, H, edge=1.0, h=0.5):
    m = k.soft_extrude(outline, H / 2, edge=edge, h=h, chamfer=True)
    return k.place(m, np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]]), (0, 0, H / 2))


def _clip_tower(H, neck=16.0):
    """Clip for a post plus the neck that carries a plate at z = 0."""
    c = clip_poly(-90, 240, 4.0)
    return _upright(k.soft(unary_union([c, rect(-neck / 2, CLIP_R + 1, neck / 2, CLIP_R + 7)]), 0.8, 4.0).difference(Point(0, 0).buffer(CLIP_R, quad_segs=48)), H)


def _gusset(w, y0, y1, h, t):
    return k.hull(np.array([[sx * w, y, z] for sx in (-1, 1) for y, z in ((y0, t - 1), (y1, t - 1), (y0, h))]))


@functools.lru_cache(None)
def tray():
    """Round dish on a post: keys, a plant, a cup beside the sofa."""
    R, yc, H = 75.0, CLIP_R + CLIP_T + 72.5, 52.0
    plate = _upright(Point(0, yc).buffer(R, quad_segs=64).difference(Point(0, 0).buffer(CLIP_R + 2)), 14.0, 1.4, 0.6)
    plate -= k.cyl(R - 3.0, (0, yc, 4.0), (0, yc, 30), r1=R - 2.2, seg=160)
    m = plate + _clip_tower(H, 20) + _gusset(4.0, CLIP_R + 3, CLIP_R + 44, H - 4, 4.5)
    m -= k.cyl(CLIP_R, (0, 0, -1), (0, 0, 90))
    return Part("TRAY", m, up=(0, 0, 1), extra={"yc": yc})


LAMP_D = 40.6


@functools.lru_cache(None)
def lamp():
    """Arm with a 40.6 mm ring for a standard E27 lamp holder (LED only)."""
    yc, H = 105.0, 58.0
    o = unary_union([Point(0, yc).buffer(29, quad_segs=48), Polygon([(-12, 12), (12, 12), (17, yc), (-17, yc)])])
    o = k.soft(o.difference(Point(0, 0).buffer(CLIP_R + 2)), 1.0, 12.0)
    m = _upright(o, 5.0, 1.0) + _clip_tower(H, 20) + _gusset(4.0, CLIP_R + 3, yc - 30, H - 4, 4.5)
    m -= k.cyl(CLIP_R, (0, 0, -1), (0, 0, 90)) + k.cyl(LAMP_D / 2, (0, yc, -1), (0, yc, 90))
    return Part("LAMP", m, up=(0, 0, 1), extra={"yc": yc})


CASTOR_D = 11.0


@functools.lru_cache(None)
def castor():
    """Post end for a standard castor with an 11 mm grip-ring stem."""
    R0, R1 = 18.2, 19.3

    def f(x, y, z):
        r = np.hypot(x, y)
        R = R1 + (R0 - R1) * np.clip((z + 28) / 52, 0, 1)
        q0, q1 = r - R + 2.0, np.abs(z + 2) - 26 + 2.0
        return np.hypot(np.maximum(q0, 0), np.maximum(q1, 0)) + np.minimum(np.maximum(q0, q1), 0) - 2.0
    m = k.skin(f, (-20, -20, -28), (20, 20, 24), 0.5)
    m -= k.cyl(ROD / 2 + 0.3, (0, 0, 0), (0, 0, 40)) - _ribs(ROD / 2 + 0.3, 0, 23)
    m -= k.cyl(CASTOR_D / 2 + 0.15, (0, 0, -29), (0, 0, -5.5), seg=64) + k.cyl(CASTOR_D / 2 + 0.15, (0, 0, -5.51), (0, 0, -2.2), r1=2.2, seg=64)
    return Part("CASTOR", m, up=(0, 0, 1))


# ================================================================== one-piece drawer
BIN_RAILS = 222.0        # rail axis distance the BIN is made for
BIN_STOP = 64.0          # behind this the flange is thin enough for the channel


@functools.lru_cache(None)
def bin_():
    """Printed drawer for the RUNNER: no wood, no screws. Floor at z = 0,
    front at y = 0, centred on x."""
    W, D, H, t = BIN_RAILS + 2 * RUN_OUT - 1.5, 236.0, 84.0, 2.0
    fl = RUN_OUT + 12.4 + 0.8                                   # flange that runs in the channel
    out = rect(-W / 2 + fl, 0, W / 2 - fl, D).buffer(-8).buffer(8, quad_segs=24)
    m = _upright(out, H, 0.8, 0.8)
    inner = out.buffer(-t)
    pts = np.asarray(inner.exterior.coords)[:-1]
    m -= mf.Manifold.extrude(mf.CrossSection([k_ccw(pts)]), H).translate([0, 0, 2.0])
    for s in (-1, 1):
        a, b = sorted((s * (W / 2 - fl - 0.5), s * W / 2))
        m += k.box((a, 6, 0), (b, D, PLY)) + k.box((a, 6, 0), (b, BIN_STOP, PLY + 6))
    # scooped front: a thumb cut instead of a handle
    scoop = k.soft(Polygon([(-45, H + 9), (-38, H - 20), (38, H - 20), (45, H + 9)]), 8.0)
    pr = k.place(k.prism(scoop, -4, 10), np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]]))
    return Part("BIN", m - pr, up=(0, 0, 1), extra={"W": W, "D": D, "H": H})


def k_ccw(p):
    a = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
    return p if a > 0 else p[::-1]


# ================================================================== fit test
@functools.lru_cache(None)
def fit_test():
    """One grip, nothing else: checks rod, bore and KEY-S in 40 minutes."""
    prof = k.soft(unary_union([rect(-R_OUT, -19, R_OUT, 19), Polygon([(0, -19), (22, -19), (NOSE + 5, -8), (NOSE + 5, 8), (22, 19), (0, 19)])]), 4, 5)
    m = dual(prof, nose_plan(NOSE + 5, 5.0), 1.4)
    m -= bore((0, 0, -50), (0, 0, 50))
    m -= _seat_cut((0, 0), (1, 0))
    return Part("FIT-TEST", m, up=(1, 0, 0), extra={"seat": [((0, 0), (1, 0))]})


def catalogue():
    return [key_long(), key_short(), knot("R"), knot("L"), link("R"), link("L"), perch(), perch_xl(),
            anchor(), splice(), leg(), crown(), saddle(), runner(), hook(), cup(), foot(), pad(), cap(), corner(), pull(), bin_(),
            tee(), elbow(), brace(), flange(), swivel(), box_l(), box_t(), bookend(), panel(), hinge(), latch(), collar(),
            twin(), cord(), tray(), lamp(), castor(), saw_guide(), fit_test()]
