"""Furniture as data: rods, boards, parts. Cut list, print list and the
collision check all come from the same placed geometry."""
from collections import Counter, defaultdict
import numpy as np

import kit as k
import parts as P
from params import *          # noqa: F401,F403

A = OFFSET / 2
I4 = np.eye(4)
AX = {"x": 0, "y": 1, "z": 2}


def mat(R=None, t=(0, 0, 0)):
    M = np.eye(4)
    if R is not None:
        M[:3, :3] = R
    M[:3, 3] = t
    return M


def rotz(deg):
    a = np.radians(deg)
    return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])


def rot(axis, deg):
    a = np.asarray(axis, float)
    a /= np.linalg.norm(a)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    t = np.radians(deg)
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K


CYC = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)          # x -> y -> z -> x
FLIP = np.array([[0, -1, 0], [-1, 0, 0], [0, 0, -1]], float)      # KNOT onto itself, diagonal reversed
FLIP_X = np.array([[-1, 0, 0], [0, 0, -1], [0, -1, 0]], float)    # same, and keeps the x stub of a LINK


class Item:
    def __init__(self, kind, name, solid, **kw):
        self.kind, self.name, self.solid = kind, name, solid
        self.__dict__.update(kw)


def _fits(a, b):
    """Does part a grip b on purpose (press fit, snap fit, wedge)?"""
    j = getattr(a, "joins", None)
    j = j if isinstance(j, tuple) else (j,)
    return (b.kind if b.kind != "part" else b.name) in j


class Build:
    """One piece of furniture. Floor z = 0, front = -y."""

    def __init__(self, name, title, note=""):
        self.name, self.title, self.note = name, title, note
        self.items, self.props, self.screws = [], [], 0
        self.extra_hw = Counter()

    # ------------------------------------------------ wood
    def rod(self, p0, p1, caps="", cap_part="CAP"):
        p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
        L = float(np.linalg.norm(p1 - p0))
        self.items.append(Item("rod", "rod", k.cyl(ROD / 2, p0, p1, seg=64), length=round(L), p0=p0, p1=p1))
        d = (p1 - p0) / L
        for c in caps:
            e, v = (p0, -d) if c == "0" else (p1, d)
            self.put(P.cap(), mat(k.frame(v), e), joins="rod")
        return self.items[-1]

    def board(self, lo, hi, label="board", grain=None, shape=None):
        lo, hi = np.asarray(lo, float), np.asarray(hi, float)
        s = hi - lo
        grain = int(np.argmax(s)) if grain is None else grain
        if shape == "round":
            c = (lo + hi) / 2
            m = k.cyl(s[0] / 2, (c[0], c[1], lo[2]), (c[0], c[1], hi[2]), seg=180)
        else:
            m = k.box(lo, hi)
        t = int(np.argmin(s))
        dims = sorted((round(float(s[i]), 1) for i in range(3) if i != t), reverse=True)
        self.items.append(Item("board", label, m, size=(*dims, round(float(s[t]), 1)), grain=grain, lo=lo, hi=hi, shape=shape, M=np.eye(4)))
        return self.items[-1]

    # ------------------------------------------------ parts
    def put(self, part, M, joins=None, name=None, screws=0):
        self.items.append(Item("part", name or part.name, part.body.transform(np.asarray(M)[:3]), accent=part.accent, joins=joins, M=np.asarray(M), part=part))
        self.screws += screws
        return self.items[-1]

    def key(self, part, M, side=1):
        """KEY-S in every seat of a lying part."""
        for o, u in part.extra["seat"]:
            self.put(P.key_short(), M @ P.key_in_seat(o, u, side), joins="rod")

    def lock(self, part, M, side=1, screws=0):
        self.put(part, M, screws=screws)
        self.key(part, M, side)

    def node(self, rx=None, ry=None, rz=None, out=(0, -1, 0.3), key=True):
        """KNOT (three rods) or LINK (two). rx = (y, z) of the rod along x,
        ry = (x, z), rz = (x, y). The hand follows from the offsets."""
        def mid(a, b, want):
            vals = [v for v in (a, b) if v is not None]
            if len(vals) == 2:
                if abs(abs(a - b) - OFFSET) > 0.01:
                    raise ValueError(f"{self.name}: rods must sit {OFFSET} mm apart, got {a - b:.2f}")
                return (a + b) / 2, np.sign(a - b)
            return (a - want * A, want) if a is not None else (b + want * A, want)
        # LINK: the missing rod leaves one free sign per axis it shares
        sx = self._free[0]; sy = self._free[1]; sz = self._free[2]
        cx, mx = mid(rz[0] if rz else None, ry[0] if ry else None, sx)
        cy, my = mid(rx[0] if rx else None, rz[1] if rz else None, sy)
        cz, mz = mid(ry[1] if ry else None, rx[1] if rx else None, sz)
        D = np.diag([mx, my, mz])
        hand = "R" if np.linalg.det(D) > 0 else "L"
        missing = [n for n, r in (("x", rx), ("y", ry), ("z", rz)) if r is None]
        c = np.array([cx, cy, cz])
        # the KEY head shows towards `out`; the flat print face hides behind it
        turn = (D @ np.ones(3)) @ np.asarray(out, float) < 0
        F = FLIP if turn else np.eye(3)
        if not missing:
            self.put(P.knot("R"), mat(D @ F, c), name=f"KNOT-{hand}")
        else:
            C = np.linalg.matrix_power(CYC, "xyz".index(missing[0]))
            self.put(P.link("R"), mat(D @ C @ (FLIP_X if turn else np.eye(3)), c), name=f"LINK-{hand}")
        if key:
            self.put(P.key_long(), mat(D @ F @ P.KEY_FRAME, c), joins="rod")
        return c

    _free = (1, 1, 1)

    def link(self, free=(1, 1, 1), **kw):
        self._free = free
        try:
            return self.node(**kw)
        finally:
            self._free = (1, 1, 1)

    def foot(self, x, y, z, gap=2.0):
        self.put(P.foot(), mat(t=(x, y, z)), joins="rod")
        self.put(P.pad(), mat(t=(x, y, z - 22 - gap)), joins="FOOT")

    # clip-on helpers: rod axis and the direction the part faces
    def on_rail(self, part, pos, axis, face=None, screws=0, side=1):
        """Parts drawn on a rod along local x: map x to `axis`, z stays up."""
        a = np.zeros(3)
        a[AX[axis]] = 1.0
        y = np.cross([0, 0, 1.0], a)
        R = np.c_[a, y, [0, 0, 1.0]]
        if face is not None and np.dot(R[:, 1], face) < 0:
            R = R @ rotz(180)
        return self.put(part, mat(R, pos), joins="rod", screws=screws)

    def on_post(self, part, pos, face_deg):
        """Parts drawn on a rod along z that face +y: turn to face_deg (0 = +x)."""
        return self.put(part, mat(rotz(face_deg - 90), pos), joins="rod")

    # ------------------------------------------------ lists
    def cut_list(self):
        rods = Counter(i.length for i in self.items if i.kind == "rod")
        boards = Counter((i.name, *i.size, i.shape or "") for i in self.items if i.kind == "board")
        return rods, boards

    def print_list(self):
        c = Counter(i.name for i in self.items if i.kind == "part")
        return dict(sorted(c.items(), key=lambda kv: (-kv[1], kv[0])))

    def stock(self, length, kerf=3):
        """First-fit-decreasing: how many bars of `length` to buy."""
        rods = sorted((i.length for i in self.items if i.kind == "rod"), reverse=True)
        if rods and rods[0] > length:
            return None
        bars = []
        for r in rods:
            for b in bars:
                if sum(b) + kerf * len(b) + r <= length:
                    b.append(r)
                    break
            else:
                bars.append([r])
        return bars

    def clashes(self, tol=15.0):
        """Overlaps in mm3 that are not intended fits."""
        its = self.items
        bb = [np.array(i.solid.bounding_box()) for i in its]
        bad = []
        for a in range(len(its)):
            for b in range(a + 1, len(its)):
                if (bb[a][:3] > bb[b][3:] - 0.01).any() or (bb[b][:3] > bb[a][3:] - 0.01).any():
                    continue
                A_, B_ = its[a], its[b]
                if _fits(A_, B_) or _fits(B_, A_):
                    continue
                v = (A_.solid ^ B_.solid).volume()
                if v > tol:
                    bad.append((round(v, 1), A_.name, B_.name, a, b))
        return bad
