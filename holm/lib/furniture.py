"""The HOLM pieces. Every function takes sizes, so each one is a family:
shelf(w=800, levels=5) is as valid as shelf()."""
import numpy as np

import parts as P
from params import *          # noqa: F401,F403
from assembly import Build, mat, rot, rotz, A

G = OFFSET                                # 30 mm rod offset
TOP = ROD / 2 + SADDLE_H                  # rail axis to board underside
OVER = SLEEVE - 1.5                       # rod ends sit 1.5 mm inside the sleeve
Z0 = 31.0                                 # rod bottom on FOOT + PAD
RAIL = 998.0                              # two long rails out of one 2 m rod
GAP = R_OUT + 1.2                         # post axis to a board edge


def ring(b, px, py, zc, upper="y", caps=False, lx=None, ly=None, key_out=None, xrails=(-1, 1)):
    """Four posts tied by two y rails and two x rails at height zc."""
    zx, zy = (zc - A, zc + A) if upper == "y" else (zc + A, zc - A)
    X, Y = px - G, py - G
    lx = lx or X + A + OVER
    ly = ly or Y + A + OVER
    c = "01" if caps else ""
    for s in (-1, 1):
        b.rod((s * X, -ly, zy), (s * X, ly, zy), c)
        if s in xrails:
            b.rod((-lx, s * Y, zx), (lx, s * Y, zx), c)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kw = dict(ry=(sx * X, zy), rz=(sx * px, sy * py), out=key_out or (0, -1, 0))
            if sy in xrails:
                b.node(rx=(sy * Y, zx), **kw)
            else:
                b.link(free=(1, -sy, 1 if upper == "y" else -1), **kw)
    return zx, zy


def saddles(b, axis, lines, at, z, screws=0):
    for c in lines:
        for a in at:
            pos = (c, a, z) if axis == "y" else (a, c, z)
            b.on_rail(P.saddle(), pos, axis, screws=screws)


def perches(b, px, py, z, screws=0):
    """Four PERCHes carry a board underside at height z."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            M = mat(rotz(0 if sy < 0 else 180), (sx * px, sy * py, z))
            b.lock(P.perch(), M, side=sx * (1 if sy < 0 else -1), screws=screws)


def drawer(b, rx, yf, zr, length):
    """Plywood drawer on two y rails at x = +-rx (rail axis height zr)."""
    w, z = rx + RUN_OUT - 0.75, zr + RUN_FLOOR + 0.1
    b.board((-w, yf, z), (w, yf + length, z + PLY), "drawer floor", grain=0)
    i, zt = w - 20.5, z + PLY
    for (x, y, a) in ((-i, yf, 0), (i, yf, 90), (i, yf + length, 180), (-i, yf + length, 270)):
        b.put(P.corner(), mat(rotz(a), (x, y, zt)), joins="board", screws=1)
    c = P.C_IN + 0.15
    for y0 in (yf + c, yf + length - c - PLY):
        b.board((-i + 12.5, y0, zt), (i - 12.5, y0 + PLY, zt + DRAWER_H), "drawer front/back", grain=0)
    for x0 in (-i + P.C_IN + 0.15, i - P.C_IN - 0.15 - PLY):
        b.board((x0, yf + 12.5, zt), (x0 + PLY, yf + length - 12.5, zt + DRAWER_H), "drawer side", grain=1)
    b.put(P.pull(), mat(t=(0, yf + P.C_IN + 0.15 + PLY / 2, zt + DRAWER_H)), joins="board")


def runners(b, rx, zr, ys, stop_y=None):
    for s in (-1, 1):
        for y in ys:
            b.on_rail(P.runner(), (s * rx, y, zr), "y", face=(s, 0, 0))
        if stop_y is not None:
            b.on_rail(P.saddle(), (s * rx, stop_y, zr), "y")


# ======================================================================= pieces
def shelf(w=1000, d=300, h=1650, levels=4, t=18, anchor=True, brace=False):
    """Bookshelf: one board length = one rod length, so the long rods are uncut."""
    b = Build("shelf", "Shelf", "anchored to the wall with two screws")
    rail = RAIL if w == 1000 else w
    px, py = rail / 2 - OVER + A, d / 2 + GAP
    z1, z2 = 130.0, h - 6.5 - t - TOP - A      # joint heights
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.rod((sx * px, sy * py, Z0), (sx * px, sy * py, h - 6.5), "1")
            b.foot(sx * px, sy * py, Z0)
    lo = z1 + A + TOP
    hi = z2 + A + TOP
    for zc in (z1, z2):
        ring(b, px, py, zc)
        saddles(b, "y", (-(px - G), px - G), (-90, 90), zc + A, screws=1)
    for i in range(levels):
        z = lo + (hi - lo) * i / (levels - 1)
        b.board((-w / 2, -d / 2, z), (w / 2, d / 2, z + t), "shelf board")
        if 0 < i < levels - 1:
            perches(b, px, py, z)
    if anchor:
        for s in (-1, 1):
            b.lock(P.anchor(), mat(t=(s * px, py, z2 - 110)), side=s)
    if brace:
        # one diagonal in the plane of the back posts
        run = 2 * px - np.sqrt(2) * 2 * P.BRACE0
        za = z1 + 130
        R1 = rotz(-90)
        b.lock(P.brace(), mat(R1, (-px, py, za)), side=-1)
        b.lock(P.brace(), mat(rot((0, 1, 0), 180) @ rotz(-90), (px, py, za + 2 * px)), side=1)
        u = np.array([1, 0, 1]) / np.sqrt(2)
        p0 = np.array([-px, py, za]) + u * (P.BRACE0 + 1)
        p1 = np.array([px, py, za + 2 * px]) - u * (P.BRACE0 + 1)
        b.rod(p0, p1)
    return b


def desk(w=1200, d=600, h=740, t=18):
    """Posts run up to the board, so the load goes straight into the floor."""
    b = Build("desk", "Desk", "posts touch the table top; saddles only hold it down")
    px, py = w / 2 - 85, d / 2 - 60
    zc = h - t - TOP - A
    top = zc + A + TOP
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.rod((sx * px, sy * py, Z0), (sx * px, sy * py, top))
            b.foot(sx * px, sy * py, Z0)
    ring(b, px, py, zc, upper="x")
    saddles(b, "x", (-(py - G), py - G), (-px + 110, 0, px - 110), zc + A, screws=1)
    b.board((-w / 2, -d / 2, top), (w / 2, d / 2, top + t), "table top")
    ring(b, px, py, 150, upper="y", xrails=(1,))
    b.on_rail(P.hook(), (-px + 190, -(py - G), zc + A), "x", face=(0, -1, 0))
    for x in (-200, 70, 260):
        b.on_rail(P.cord(), (x, py - G, zc + A), "x", face=(0, 1, 0))
    return b


def coffee_table(foot=380, arm=270, top=600, t=27):
    """One KNOT, one KEY, three rods: `foot` and `arm` are the rod lengths below
    and above the joint. Light duty: see the load notes."""
    b = Build("coffee-table", "Coffee table", "one joint carries everything; light duty")
    for p, a in P.AXES.values():
        b.rod(p - a * foot, p + a * arm, "0")
    b.node(rx=(A, -A), ry=(-A, A), rz=(A, -A), out=(1, 1, 1))
    ang = np.degrees(np.arccos(1 / np.sqrt(3)))
    R = rot((1, -1, 0), ang)
    if (R @ np.ones(3))[2] < 1.7:
        R = rot((1, -1, 0), -ang)
    move(b, mat(rotz(20) @ R))
    move(b, mat(t=(0, 0, -min(i.solid.bounding_box()[2] for i in b.items))))
    for r in [i for i in b.items if i.kind == "rod"]:
        e = (r.p1 - r.p0) / np.linalg.norm(r.p1 - r.p0)
        o = r.p1 + e * (P.CROWN_L0 + 0.5)
        h = np.array([e[0], e[1], 0]) / np.hypot(e[0], e[1])
        b.put(P.crown(), mat(np.c_[np.cross(h, [0, 0, 1]), h, [0, 0, 1]], o), joins="rod", screws=2)
        z = o[2]
    b.board((-top / 2, -top / 2, z), (top / 2, top / 2, z + t), "round top", shape="round")
    return b


def move(b, M):
    for i in b.items:
        i.solid = i.solid.transform(M[:3])
        if i.kind == "rod":
            i.p0, i.p1 = (M[:3, :3] @ i.p0 + M[:3, 3]), (M[:3, :3] @ i.p1 + M[:3, 3])
        if i.kind in ("part", "board"):
            i.M = M @ i.M


def side_table(top=420, h=480, t=18, legs=4):
    b = Build("side-table", "Side table", "four screws per leg, no frame")
    zb = h - t
    b.board((-top / 2, -top / 2, zb), (top / 2, top / 2, h), "round top", shape="round")
    tilt, r = np.radians(P.LEG_TILT), top / 2 - 62
    for i in range(legs):
        a = 45 + 360 * i / legs
        M = mat(rotz(a + 90), (r * np.cos(np.radians(a)), r * np.sin(np.radians(a)), zb))
        b.lock(P.leg(), M, screws=4)
        d = np.array([0, -np.sin(tilt), -np.cos(tilt)])
        p0 = M[:3, :3] @ (d * (P.LEG_DEPTH / np.cos(tilt) + 1)) + M[:3, 3]
        dw = M[:3, :3] @ d
        # domed CAP: rod end sits about 6 mm above the floor
        n = (p0[2] - 7.5 - ROD / 2 * np.sin(tilt) * 0.35) / -dw[2]
        b.rod(p0, p0 + dw * n, "1")
    move(b, mat(t=(0, 0, -min(i.solid.bounding_box()[2] for i in b.items))))
    return b


def bench(w=1000, d=300, h=450, t=27):
    b = Build("bench", "Bench with shoe rack", "27 mm seat; load-test before sitting")
    px, py = w / 2 - 55, d / 2 - 20
    zc = h - t - TOP - A
    top = zc + A + TOP
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.rod((sx * px, sy * py, Z0), (sx * px, sy * py, top))
            b.foot(sx * px, sy * py, Z0)
    ring(b, px, py, zc, upper="x")
    saddles(b, "x", (-(py - G), py - G), (-px + 130, px - 130), zc + A, screws=1)
    zx, zy = ring(b, px, py, 130, upper="x")
    X = px - G
    b.rod((-(X + A + OVER), 0, zx), (X + A + OVER, 0, zx))       # third shoe rail
    for s in (-1, 1):
        b.link(free=(s, 1, 1), rx=(0, zx), ry=(s * X, zy), out=(0, -1, 0))
    b.board((-w / 2, -d / 2, top), (w / 2, d / 2, top + t), "seat")
    return b


def coat_rack(w=1000, h=1620, d=480, t=18):
    b = Build("coat-rack", "Coat rack", "")
    w = RAIL if w == 1000 else w
    px = w / 2 - OVER + A
    X, zc = px - G, 120.0
    zy, zx = zc + A, zc - A
    for s in (-1, 1):
        b.rod((s * px, 0, 62), (s * px, 0, h))
        b.rod((s * X, -d / 2, zy), (s * X, d / 2, zy))
        b.node(rx=(s * 0 + G, zx), ry=(s * X, zy), rz=(s * px, 0), out=(0, -1, 0))
        for sy in (-1, 1):
            y = sy * (d / 2 - OVER - A)
            b.rod((s * px, y, Z0), (s * px, y, zc + OVER))
            b.foot(s * px, y, Z0)
            b.link(free=(1, sy, 1), ry=(s * X, zy), rz=(s * px, y), out=(0, -1, 0))
        # top: hanging rail plus a side arm
        zt = h - OVER
        b.rod((s * X, -190, zt - A), (s * X, OVER - A, zt - A), "0")
        b.node(rx=(-G, zt + A), ry=(s * X, zt - A), rz=(s * px, 0), out=(0, -1, 0))
        b.on_rail(P.hook(), (s * X, -130, zt - A), "y", face=(s, 0, 0))
    b.rod((-w / 2, G, zx), (w / 2, G, zx))
    b.rod((-w / 2, -G, h - OVER + A), (w / 2, -G, h - OVER + A))
    saddles(b, "y", (-X, X), (-85, 85), zy, screws=1)
    bw = 2 * (px - GAP)
    b.board((-bw / 2, -150, zy + TOP), (bw / 2, 150, zy + TOP + t), "shoe board")
    return b


def drawers(n=3, t=18):
    """Bedside or desk pedestal: the rails are also the drawer slides."""
    b = Build("drawers", "Drawer unit", "drawers run on the frame itself")
    px, py = 190.0, 150 + GAP
    pitch, zr = 154.0, 150.0
    X = px - G
    top_y = zr + n * pitch                                     # y rails of the top ring
    zc = top_y + A
    top = zc + A + TOP
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.rod((sx * px, sy * py, Z0), (sx * px, sy * py, top))
            b.foot(sx * px, sy * py, Z0)
    ring(b, px, py, zr - A, upper="y")
    ring(b, px, py, zc, upper="x")
    ly = py - G + A + OVER
    for i in range(1, n):
        z = zr + i * pitch
        for s in (-1, 1):
            b.rod((s * X, -ly, z), (s * X, ly, z))
            for sy in (-1, 1):
                b.link(free=(1, -sy, 1), ry=(s * X, z), rz=(s * px, sy * py), out=(s, 0, 0))
    for i in range(n):
        z = zr + i * pitch
        runners(b, X, z, (-67.5, 38.0), 104.0)
        drawer(b, X, -186, z, 276)
    saddles(b, "x", (-(py - G), py - G), (-70, 70), zc + A, screws=1)
    b.board((-220, -200, top), (220, 200, top + t), "top")
    return b


def wall_shelf(w=800, d=200, h=900, z=900, t=18, levels=3):
    b = Build("wall-shelf", "Wall shelf", "eight wall screws")
    px = w / 2 - 110
    zs = [z + 190 + (h - 345) * i / max(1, levels - 1) for i in range(levels)]
    for s in (-1, 1):
        b.rod((s * px, 0, z), (s * px, 0, z + h), "01")
        for za in (z + 60, z + h - 70):
            b.lock(P.anchor(), mat(t=(s * px, 0, za)), side=s)
        for zb in zs:
            b.lock(P.perch_xl(), mat(rotz(180), (s * px, 0, zb)), side=-s, screws=1)
    for zb in zs:
        b.board((-w / 2, -d - GAP, zb), (w / 2, -GAP, zb + t), "shelf board")
    b.extra_hw["wall screw 5 x 60 + plug"] = 8
    return b


def trolley(w=600, d=400, h=880, t=18):
    b = Build("trolley", "Kitchen trolley", "rolls on four standard castors")
    px, py = w / 2 - 30, d / 2 + GAP
    zb = 88.0
    z1, z3 = 170.0, h - 6.5 - t - TOP - A
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.rod((sx * px, sy * py, zb), (sx * px, sy * py, h - 6.5), "1")
            b.put(P.castor(), mat(t=(sx * px, sy * py, zb)), joins="rod")
    ring(b, px, py, z1)
    X, Y = px - G, py - G
    hx = X + A + OVER + 110                                     # the rails run on into a handle
    zx, zy = z3 - A, z3 + A
    for s in (-1, 1):
        b.rod((s * X, -(Y + A + OVER), zy), (s * X, Y + A + OVER, zy))
        b.rod((-(X + A + OVER), s * Y, zx), (hx, s * Y, zx))
        for sx in (-1, 1):
            b.node(rx=(s * Y, zx), ry=(sx * X, zy), rz=(sx * px, s * py), out=(0, -1, 0))
        b.link(free=(1, s, 1), rx=(s * Y, zx), ry=(hx - OVER - A, zy), out=(0, -1, 0))
    b.rod((hx - OVER - A, -(Y - A + OVER), zy), (hx - OVER - A, Y - A + OVER, zy))
    lo, hi = z1 + A + TOP, z3 + A + TOP
    for zc in (z1, z3):
        saddles(b, "y", (-X, X), (-130, 130), zc + A, screws=1)
    for i, z in enumerate((lo, (lo + hi) / 2, hi)):
        b.board((-w / 2, -d / 2, z), (w / 2, d / 2, z + t), "shelf board")
        if i == 1:
            perches(b, px, py, z)
    for y in (-60, 0, 60):
        b.on_rail(P.hook(), (hx - OVER - A, y, zy), "y", face=(1, 0, 0))
    b.on_post(P.cup(), (-px, -py, (lo + hi) / 2 + 100), 200)
    b.extra_hw["castor, 11 mm grip-ring stem"] = 4
    return b


def cabinet(w=560, h=920, d=300, t=18, door=True, open_deg=0):
    """Panels and doors always fill one bay: from one rail level to the next."""
    b = Build("cabinet", "Cabinet with door", "6 mm plywood clipped between the posts")
    px, py = w / 2 - 40, d / 2 + GAP
    X = px - G
    z1, z2 = 130.0, h - t - TOP - A
    top = z2 + A + TOP
    zm = 455.0                                                # rail level under the closed bay
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.rod((sx * px, sy * py, Z0), (sx * px, sy * py, top))
            b.foot(sx * px, sy * py, Z0)
    ring(b, px, py, z1)
    ring(b, px, py, z2, upper="x")
    saddles(b, "y", (-X, X), (-90, 90), z1 + A, screws=1)
    saddles(b, "x", (-(py - G), py - G), (-100, 100), z2 + A, screws=1)
    inner = px - 9.0
    b.board((-px - 10, -d / 2, z1 + A + TOP), (px + 10, d / 2, z1 + A + TOP + t), "lower shelf")
    b.board((-w / 2, -py - 25, top), (w / 2, py + 25, top + t), "top")
    ly = py - G + A + OVER
    for s in (-1, 1):
        b.rod((s * X, -ly, zm), (s * X, ly, zm))
        for sy in (-1, 1):
            b.link(free=(1, -sy, 1), ry=(s * X, zm), rz=(s * px, sy * py), out=(0, -1, 0))
    saddles(b, "y", (-X, X), (-80, 80), zm, screws=1)
    b.board((-inner, -d / 2, zm + TOP), (inner, d / 2, zm + TOP + t), "cabinet floor")
    # skins
    lo, hi = zm + TOP + 1.5, z2 - SLEEVE - 3
    e = P.panel().extra["edge"] + 0.5
    b.board((-px + e, py - PLY / 2, lo), (px - e, py + PLY / 2, hi), "back panel", grain=2)

    def clip(part, x, y, z, toward, flip=False, **kw):
        """Part drawn on a rod along x with its panel towards +y, put on a post."""
        y_ = np.array([*toward, 0.0])
        x_ = np.array([0, 0, -1.0 if flip else 1.0])
        return b.put(part, mat(np.c_[x_, y_, np.cross(x_, y_)], (x, y, z)), joins=kw.pop("joins", "rod"), **kw)
    zs = (lo + 45, hi - 75)
    for s in (-1, 1):
        b.board((s * px - PLY / 2, -py + e, lo), (s * px + PLY / 2, py - e, hi), "side panel", grain=2)
        for z in zs:
            clip(P.panel(), s * px, py, z, (-s, 0), joins=("rod", "board"))
            clip(P.panel(), s * px, py, z + 27, (0, -1), joins=("rod", "board"))
        for z in (lo + 80, hi - 105):
            clip(P.panel(), s * px, -py, z, (0, 1), joins=("rod", "board"))
    if door:
        eh = P.hinge().extra["edge"] + 0.5
        dx0, dx1 = -px + eh, px - P.latch().extra["edge"] - 0.3
        zc = zm - A + SLEEVE + 0.5                            # top of the LINK sleeve
        dz0, dz1 = zc + 12.5 + 3.0, hi - 6
        n0 = len(b.items)
        b.board((dx0, -py - PLY / 2, dz0), (dx1, -py + PLY / 2, dz1), "door", grain=2)
        clip(P.hinge(), -px, -py, dz0 + 17.0, (1, 0), joins=("rod", "board"))
        clip(P.hinge(), -px, -py, dz1 - 17.0, (1, 0), flip=True, joins=("rod", "board"))
        b.put(P.pull(), mat(t=(dx1 - 70, -py, dz1)), joins="board")
        M = mat(t=(-px, -py, 0)) @ mat(rotz(-open_deg)) @ mat(t=(px, py, 0))
        for i in b.items[n0:]:
            i.solid = i.solid.transform(M[:3])
            i.M = M @ i.M
        clip(P.collar(), -px, -py, zc + 6.0, (0, 1))
        clip(P.latch(), px, -py, (lo + hi) / 2, (-1, 0))
    return b


def cubes(w=720, h=380, d=300):
    """Box of 18 mm boards with a rod in every edge: stack, hang or line up."""
    b = Build("cube", "Box unit", "rods in the edges, boards cut square")
    r, S, W = P.BX_R, P.BX_START + 0.5, 18.0
    X, z0, z1 = w / 2 - r, r, h - r
    for x in (-X, X):
        for z in (z0, z1):
            b.rod((x, 0.3, z), (x, d - 0.3, z))
        b.board((x - W / 2, 0.3, z0 + S), (x + W / 2, d - 0.3, z1 - S), "side", grain=2)
    for z in (z0, z1):
        b.board((-X + S, 0.3, z - W / 2), (X - S, d - 0.3, z + W / 2), "bottom / top", grain=0)
    zi = z0 + W / 2 + P.BX_T + 0.2
    zj = z1 - W / 2 - P.BX_T - 0.2
    b.board((-9, 0.3, zi), (9, d - 0.3, zj), "divider", grain=2)
    for back in (0, 1):
        for sx in (-1, 1):
            for up in (0, 1):
                xv = np.array([0, -1.0 if back else 1.0, 0])              # into the box
                e1, e2 = np.array([-sx, 0, 0.0]), np.array([0, 0, -1.0 if up else 1.0])
                # one part fits all corners: swap the two legs where the hand would flip
                yv, zv = (e1, e2) if np.dot(np.cross(xv, e1), e2) > 0 else (e2, e1)
                b.put(P.box_l(), mat(np.c_[xv, yv, zv], (sx * X, d if back else 0, z1 if up else z0)), joins=("board", "rod"), screws=2)
        for up in (1, -1):
            yv, zv = np.array([0, 0, up * 1.0]), np.array([1.0, 0, 0])
            b.put(P.box_t(), mat(np.c_[np.cross(yv, zv), yv, zv], (0, d - 15.5 if back else 15.5, zi if up > 0 else zj)), joins="board", screws=3)
    return b


def lamp_stand(h=1500, boom=820, tilt=60):
    b = Build("lamp", "Boom lamp with tray", "any angle in 15 degree steps")
    b.board((-110, -200, 0), (290, 200, 27), "base")          # reaches out under the boom
    F = mat(rot((1, 0, 0), 180), (0, 0, 27))
    b.lock(P.flange(), F, screws=2)
    b.rod((0, 0, 33), (0, 0, h), "1")
    zs = h - 75
    b.lock(P.swivel(), mat(rotz(90), (0, 0, zs)), side=-1)
    # second half: turned face to face, then tilted about the pivot
    H, Y = HALF_W, P.GEAR_Y
    FF = mat(np.diag([-1, -1, 1.0]), (2 * H, 2 * Y, 0))
    Pv = mat(t=(0, Y, 0))
    T = mat(rotz(90), (0, 0, zs)) @ Pv @ mat(rot((1, 0, 0), tilt)) @ np.linalg.inv(Pv) @ FF
    b.lock(P.swivel(), T, side=-1)
    ax, o = T[:3, 2], T[:3, 3]
    if ax[2] < 0:
        ax = -ax
    b.rod(o - ax * 200, o + ax * (boom - 200), "01")
    b.boom = (o, ax, boom - 200)
    e = o + ax * (boom - 250)
    yv = np.array([0, 0, -1.0]) - ax * (np.array([0, 0, -1.0]) @ ax)
    yv /= np.linalg.norm(yv)
    for s in (boom - 250, boom - 420, 90):
        b.put(P.cord(), mat(np.c_[ax, yv, np.cross(ax, yv)], o + ax * s), joins="rod")
    b.cord_tip = e + yv * P.cord().extra["y"]
    b.on_post(P.tray(), (0, 0, 560), 200)
    b.extra_hw["M8 x 80 bolt + wing nut + 2 washers"] = 1
    b.extra_hw["pendant lamp, E27, LED"] = 1
    return b


def ladder(w=480, h=1700, rungs=4, lean=11):
    """Everything in one plane: TEE and ELBOW."""
    b = Build("ladder", "Towel ladder", "leans on the wall; TPU caps do not slip")
    px = w / 2
    zt = h - 20
    for s in (-1, 1):
        b.rod((s * px, 0, 8), (s * px, 0, zt - P.SOCKET - 0.5), "0")
        M = mat(rotz(90 if s > 0 else -90), (s * px, 0, 0))
        E = M.copy()
        E[:3, :3] = M[:3, :3] @ np.diag([-1, 1, -1.0])            # sockets down and inwards
        E[2, 3] = zt
        b.lock(P.elbow(), E, side=s)
        for i in range(rungs - 1):
            Ti = M.copy()
            Ti[2, 3] = 330 + i * 400
            b.lock(P.tee(), Ti, side=-s)
    for z in [zt] + [330 + i * 400 for i in range(rungs - 1)]:
        b.rod((-px + P.SOCKET + 0.5, 0, z), (px - P.SOCKET - 0.5, 0, z))
    move(b, mat(rot((1, 0, 0), -lean)))
    lo = min(i.solid.bounding_box()[2] for i in b.items)
    move(b, mat(t=(0, 0, -lo)))
    return b


def mini_drawers(n=2, t=18):
    """Desktop organiser: all-printed BIN drawers."""
    b = Build("mini-drawers", "Desktop drawers", "one-piece printed drawers")
    X = P.BIN_RAILS / 2
    px, py = X + G, 150 + GAP
    pitch, zr = 138.0, 74.0
    ly = py - G + A + OVER
    zc = zr + n * pitch + A
    top = zc + A + TOP
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.rod((sx * px, sy * py, 6.5), (sx * px, sy * py, top), "0")
    for i in range(n):
        z = zr + i * pitch
        for s in (-1, 1):
            b.rod((s * X, -ly, z), (s * X, ly, z))
            for sy in (-1, 1):
                b.link(free=(1, -sy, 1), ry=(s * X, z), rz=(s * px, sy * py), out=(s, 0, 0))
        runners(b, X, z, (-67.5, 38.0), None)
        b.put(P.bin_(), mat(t=(0, -186, z + RUN_FLOOR + 0.1)), joins="RUNNER")
    ring(b, px, py, zc, upper="x")
    saddles(b, "x", (-(py - G), py - G), (-50, 50), zc + A, screws=1)
    b.board((-175, -200, top), (175, 200, top + t), "top")
    return b


ALL = dict(shelf=shelf, desk=desk, coffee_table=coffee_table, side_table=side_table, bench=bench, coat_rack=coat_rack,
           drawers=drawers, wall_shelf=wall_shelf, trolley=trolley, cabinet=cabinet, cube=cubes, lamp=lamp_stand,
           ladder=ladder, mini_drawers=mini_drawers)
