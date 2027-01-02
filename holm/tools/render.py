#!/usr/bin/env python3
"""Render HOLM: studio shots, rooms, close-ups.

  BPY_PYTHON=/path/to/python-with-bpy-4.2  python3 tools/render.py SHOT [...] [--draft]
  python3 tools/render.py --list

Without BPY_PYTHON the blender binary is used (it needs OpenImageDenoise)."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
import numpy as np

HOME = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HOME / "lib"))
import furniture as F        # noqa: E402
import kit as k              # noqa: E402
import parts as P            # noqa: E402
from assembly import mat, rot, rotz, Build, FLIP      # noqa: E402,F401
from params import *         # noqa: E402,F401,F403

TMP = Path(os.environ.get("HOLM_TMP", tempfile.gettempdir())) / "holm_render"
_mesh = {}


def mesh_file(part):
    if part.name not in _mesh:
        g = part.body.to_mesh()
        f = TMP / f"{part.name}-{os.getpid()}.npz"
        np.savez(f, v=np.array(g.vert_properties)[:, :3], f=np.array(g.tri_verts))
        _mesh[part.name] = str(f)
    return _mesh[part.name]


class Placed:
    """A Build set down in the scene: x, y, z in metres, rz in degrees."""
    def __init__(self, b, x=0.0, y=0.0, z=0.0, rz=0.0, color=None):
        self.b, self.M, self.color = b, mat(rotz(rz), np.array([x, y, z]) * 1000), color

    def at(self, x, y, z):           # local mm -> scene m
        return ((self.M @ np.array([x, y, z, 1.0]))[:3] / 1000).round(5).tolist()

    def data(self):
        its = []
        for i in self.b.items:
            if i.kind == "rod":
                its.append(dict(kind="rod", p0=list(map(float, i.p0)), p1=list(map(float, i.p1)), r=ROD / 2))
            elif i.kind == "board":
                its.append(dict(kind="board", lo=i.lo.tolist(), hi=i.hi.tolist(), M=i.M.tolist(), grain=i.grain, shape=i.shape))
            else:
                u = np.asarray(i.part.up, float)
                its.append(dict(kind="part", name=i.name, npz=mesh_file(i.part), M=i.M.tolist(), accent=i.accent,
                                up=(u / np.linalg.norm(u)).tolist(), color=getattr(i, "color", None) or (None if i.accent else self.color)))
        return dict(M=self.M.tolist(), items=its)


def on(pl, typ, x, y, z, **kw):
    """Prop on a piece: local position in mm."""
    p = pl.at(x, y, z)
    return dict(type=typ, x=p[0], y=p[1], z=p[2], **kw)


def open_drawer(b, which, by):
    """Pull one drawer of the DRAWERS or MINI build out by `by` mm."""
    sys.path.insert(0, str(HOME / "tools"))
    from check_furniture import moving
    for i in moving(b)[which]:
        T = mat(t=(0, -by, 0))
        i.M = T @ i.M
        i.solid = i.solid.translate([0, -by, 0])
    return b


def pendant(pl, r=0.13, drop=0.42, **kw):
    b = pl.b
    o, ax, L = b.boom
    tip = pl.at(*b.cord_tip)
    yv = (b.cord_tip - (o + ax * (L - 50))) / np.linalg.norm(b.cord_tip - (o + ax * (L - 50))) * 24
    path = [pl.at(0, 60, 30), pl.at(0, 50, 300), pl.at(*(o + ax * 60 + yv))] + [pl.at(*(o + ax * s + yv)) for s in (90, 250, L - 170, L - 90, L - 52)]
    return dict(type="pendant", x=tip[0], y=tip[1], z=tip[2] - drop, r=r, cord=path[2:] + [[tip[0], tip[1], tip[2] - 0.05]], **kw)


def in_cup(pl, **kw):
    """Pens in the CUP of a piece."""
    c = next(i for i in pl.b.items if i.name == "CUP")
    return on(pl, "pens", *(c.M @ np.array([0, CLIP_R + CLIP_T - 0.6 + 34, 4, 1]))[:3], **kw)


def castors(pl):
    return [on(pl, "castor", i.M[0, 3], i.M[1, 3], i.M[2, 3] - 28, rz=0.5 + n) for n, i in enumerate(pl.b.items) if i.kind == "part" and i.name == "CASTOR"]


def rungs(pl):
    return [(np.minimum(i.p0, i.p1) + np.maximum(i.p0, i.p1)) / 2 for i in pl.b.items if i.kind == "rod" and abs(i.p0[2] - i.p1[2]) < 1]


def boards(pl, name):
    return sorted((i for i in pl.b.items if i.kind == "board" and i.name == name), key=lambda i: i.hi[2])


# ================================================================== shots
def shelf_props(p):
    z = [i.hi[2] for i in boards(p, "shelf board")]
    return [on(p, "books", -430, 10, z[0], n=9, seed=3), on(p, "basket", 250, 0, z[0], w=0.34, d=0.24, h=0.20),
            on(p, "stack", -300, -10, z[1], n=4, seed=2), on(p, "bowl", 20, 0, z[1], r=0.10, h=0.06, fruit=False, color="#C96A48"),
            on(p, "books", 190, 10, z[1], n=7, seed=8, lean=True),
            on(p, "books", -440, 10, z[2], n=12, seed=12, lean=True), on(p, "vase", 110, 0, z[2], h=0.19, r=0.06), on(p, "vase", 235, -20, z[2], h=0.11, r=0.055, color="#22312C", kind=1),
            on(p, "plant", -270, 0, z[3], h=0.30, pot=0.07, seed=9, big=True, n=20), on(p, "stack", 120, 0, z[3], n=3, seed=5), on(p, "vase", 340, 0, z[3], h=0.24, r=0.07, color="#C96A48", branch=dict(h=0.30, seed=4))]


def s_living():
    wy = 0.30
    sh = Placed(F.shelf(), -0.72, wy - 0.2155)
    ct = Placed(F.coffee_table(), 0.62, -0.92)
    la = Placed(F.lamp_stand(h=1500), 1.42, -0.18, rz=180)
    st = Placed(F.side_table(), -1.62, -0.35, rz=25)
    top = boards(ct, "round top")[0]
    zt = top.hi[2]
    return dict(pieces=[sh, ct, la, st], room="room", wall_y=wy, wall="#D8CFC0",
                props=shelf_props(sh) + [pendant(la, r=0.15, drop=0.30), dict(type="rug", x=0.45, y=-0.95, w=2.1, d=1.5, color="#B9AD99"),
                                         on(ct, "bowl", -120, 70, zt, r=0.13), on(ct, "stack", 130, -20, zt, n=2, seed=7), on(ct, "mug", -20, -170, zt),
                                         dict(type="art", x=0.24, y=wy, z=1.42, w=0.52, h=0.72), dict(type="plant", x=1.95, y=-0.02, z=0, h=0.85, pot=0.14, n=34, seed=3),
                                         on(st, "vase", 10, 20, 480, h=0.2, r=0.055, color="#EDE6DA", branch=dict(h=0.34, seed=8)), on(st, "mug", 90, -90, 480, color="#C96A48")],
                cam=dict(loc=(0.35, -4.25, 1.28), target=(0.10, 0, 0.86), lens=38, straight=True), window_x=-2.75, res=(1800, 1200))


def s_work():
    wy = 0.30
    de = Placed(F.desk(), -0.25, wy - 0.315)
    dr = Placed(open_drawer(F.drawers(), 2, 130), 0.66, wy - 0.24)
    ws = Placed(F.wall_shelf(z=1120, h=860), -0.25, wy - 0.045)
    md = Placed(F.mini_drawers(), -0.62, wy - 0.215, 0.740)
    b = boards(ws, "shelf board")
    wsz = [i.hi[2] for i in b]
    ws.b.on_post(P.cup(), (290, 0, 1510), 270)
    return dict(pieces=[de, dr, ws, md], room="room", wall_y=wy, wall="#C9CFC6", window_x=-2.3,
                props=[on(de, "laptop", 60, -60, 740, rz=0.06), on(de, "mug", 330, -90, 740, color="#C96A48"), on(de, "stack", 430, 120, 740, n=3, seed=3),
                       on(de, "vase", 250, 190, 740, h=0.17, r=0.05, branch=dict(h=0.30, seed=6)),
                       on(ws, "books", -360, -130, wsz[0], n=10, seed=21, lean=True), on(ws, "vase", 120, -130, wsz[0], h=0.12, r=0.05, kind=1, color="#22312C"),
                       on(ws, "stack", -210, -130, wsz[1], n=3, seed=9), on(ws, "bowl", 60, -130, wsz[1], r=0.07, h=0.045, fruit=False),
                       on(ws, "plant", -230, -130, wsz[2], h=0.24, pot=0.055, n=18, seed=2), on(ws, "books", 20, -130, wsz[2], n=8, seed=31),
                       on(md, "vase", -70, 0, 421, h=0.10, r=0.045, color="#DDB585", kind=1), on(md, "stack", 60, 10, 420, n=2, seed=12),
                       on(dr, "plant", 0, 20, 683, h=0.32, pot=0.075, seed=14, n=20), on(de, "headphones", -309, -222, 656), in_cup(ws, seed=2)],
                cam=dict(loc=(0.75, -3.75, 1.45), target=(0.08, 0, 1.06), lens=38, straight=True), res=(1800, 1200))


def s_hall():
    wy = 0.30
    cr = Placed(F.coat_rack(), -0.62, wy - 0.27)
    be = Placed(F.bench(), 0.66, wy - 0.20)
    la = Placed(F.ladder(), 1.62, wy - 0.345)
    z = 1620 - 33 + 15 + 14
    zr = 1620 - 33 + 15
    R = sorted(rungs(la), key=lambda q: q[2])
    lean = np.radians(11)
    g = [("#C9BBA5", 1), ("#33433D", 2), ("#E9E2D5", 3), ("#B65A3C", 4)]
    sb = boards(cr, "shoe board")[0].hi[2]
    return dict(pieces=[cr, be, la], room="room", wall_y=wy, wall="#E0D8CB", window_x=-2.5,
                props=[on(cr, "garment", -230 + 120 * i, -30, zr + 14, color=c, rz=1.25 + 0.1 * (-1) ** i, seed=s, h=0.86 if i in (0, 1) else 0.70, w=0.42) for i, (c, s) in enumerate(g)]
                + [on(cr, "shoes", -250, 0, sb, color="#EDE8DE"), on(cr, "shoes", -60, 10, sb, color="#33433D"), on(cr, "basket", 250, 0, sb, w=0.3, d=0.24, h=0.17),
                   on(be, "cushion", -240, 0, 450, color="#8FA89B"), on(be, "stack", 250, 0, 450, n=2, seed=4),
                   on(be, "shoes", -170, 10, 163, color="#B65A3C"), on(be, "shoes", 60, 10, 163, color="#D9CDBB"),
                   on(la, "throw", *R[3], w=0.33, front=0.52, back=0.40, color="#E5DCCB", lean=lean * 0), on(la, "throw", *R[1], w=0.33, front=0.34, back=0.25, color="#B65A3C", seed=4),
                   dict(type="art", x=0.66, y=wy, z=1.38, w=0.62, h=0.44, seed=1)],
                cam=dict(loc=(0.55, -4.1, 1.25), target=(0.42, 0, 0.86), lens=38, straight=True), res=(1800, 1200))


def s_kitchen():
    wy = 0.30
    tr = Placed(F.trolley(), -0.30, wy - 0.42, rz=0)
    ca = Placed(F.cabinet(open_deg=62), 0.78, wy - 0.225)
    ws = Placed(F.wall_shelf(z=1100), -0.45, wy - 0.045)
    z = [i.hi[2] for i in boards(tr, "shelf board")]
    wz = [i.hi[2] for i in boards(ws, "shelf board")]
    cf = boards(ca, "cabinet floor")[0].hi[2]
    cl = boards(ca, "lower shelf")[0].hi[2]
    return dict(pieces=[tr, ca, ws], room="room", wall_y=wy, wall="#D9CDBD", window_x=-2.3,
                props=castors(tr) + [on(tr, "cuttingboard", -110, -30, z[2]), on(tr, "bowl", 150, 40, z[2], r=0.12), on(tr, "bottle", -210, 130, z[2]),
                                     on(tr, "jar", -190, 0, z[1]), on(tr, "jar", -80, 20, z[1], fill="#E9DFC8"), on(tr, "jar", 30, 0, z[1], fill="#6B3E26"), on(tr, "bowl", 180, 0, z[1], r=0.10, h=0.06, fruit=False, color="#EDE6DA"),
                                     on(tr, "basket", -120, 0, z[0], w=0.30, d=0.30, h=0.17), on(tr, "bottle", 110, 30, z[0], color="#5A2E1E"), on(tr, "bottle", 200, 20, z[0], color="#2E4A35"),
                                     in_cup(tr),
                                     on(ws, "jar", -320, -130, wz[0], fill="#C98E4B"), on(ws, "jar", -215, -130, wz[0], fill="#EDE2C8"), on(ws, "jar", -110, -130, wz[0], fill="#7A4A2C"), on(ws, "mug", 90, -140, wz[0]), on(ws, "mug", 200, -130, wz[0], color="#C96A48"), on(ws, "mug", 310, -140, wz[0], color="#33433D"),
                                     on(ws, "vase", -270, -130, wz[1], h=0.17, r=0.055), on(ws, "bowl", -60, -130, wz[1], r=0.085, h=0.05, fruit=False, color="#33433D"), on(ws, "books", 110, -130, wz[1], n=6, seed=41),
                                     on(ws, "plant", 200, -130, wz[2], h=0.24, pot=0.055, n=18, seed=6), on(ws, "bottle", -260, -130, wz[2], color="#D9CDBB", glass=False),
                                     on(ca, "stack", -60, 20, 920, n=3, seed=6), on(ca, "vase", 130, 30, 920, h=0.22, r=0.065, color="#EDE6DA", branch=dict(h=0.36, seed=12)),
                                     on(ca, "bowl", 0, 0, cf, r=0.11, h=0.07, fruit=False, color="#C96A48"), on(ca, "jar", 110, 60, cf), on(ca, "basket", 0, 0, cl, w=0.34, d=0.25, h=0.16)],
                cam=dict(loc=(0.75, -3.55, 1.35), target=(0.15, 0, 0.93), lens=38, straight=True), res=(1800, 1200))


def studio(name, az=-28, el=13, lens=70, props=None, build=None, fill=0.80, top=None, **kw):
    """One piece, framed so that it fills `fill` of the picture."""
    pl = Placed(build or F.ALL[name]())
    bb = np.array([i.solid.bounding_box() for i in pl.b.items])
    lo, hi = bb[:, :3].min(0) / 1000, bb[:, 3:].max(0) / 1000
    if name == "wall_shelf":
        pl.M[2, 3] -= (lo[2] - 0.55) * 1000
        hi[2] -= lo[2] - 0.55
        lo[2] = 0.55
    hi = hi.copy()
    hi[2] += 0.22 if top is None and props else (top or 0)     # air for what stands on top
    a, e = np.radians(az), np.radians(el)
    d = np.array([np.sin(a) * np.cos(e), -np.cos(a) * np.cos(e), np.sin(e)])
    r = np.array([np.cos(a), np.sin(a), 0])
    u = np.cross(d, r)
    q = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
    c, R = (lo + hi) / 2, np.linalg.norm(hi - lo) / 2
    dist = 4 * R
    for _ in range(30):                     # centre the projected box, then scale to fit
        w = (c + d * dist - q) @ d
        px, py = ((q - c) @ r) / w * lens / 36, ((q - c) @ u) / w * lens / 36
        c = c + (r * (px.max() + px.min()) / 2 + u * (py.max() + py.min()) / 2) * dist * 36 / lens
        dist *= max(px.max() - px.min(), py.max() - py.min()) / fill
    out = dict(pieces=[pl], room="studio", props=props(pl) if props else [], cam=dict(loc=(c + d * dist).tolist(), target=c.tolist(), lens=lens),
               span=max(0.55, R * 1.25), depth=max(1.1, hi[1] + 1.2 * R + 0.5), res=(1200, 1200), samples=48, light=1.25, exposure=0.3, bg="#E2DCD1")
    out.update(kw)
    return out


def wall_studio():
    d = studio("wall_shelf", az=-24, el=6, props=lambda p: [
        on(p, "books", -350, -130, boards(p, "shelf board")[0].hi[2], n=9, seed=2, lean=True), on(p, "vase", 200, -130, boards(p, "shelf board")[1].hi[2], h=0.17, r=0.055, branch=dict(h=0.25, seed=3)),
        on(p, "stack", -180, -130, boards(p, "shelf board")[2].hi[2], n=3, seed=2)])
    d.update(room="room", wall_y=0.045, wall="#D9D4CB", sun=(0.72, 0.62, -0.52), window_x=-2.4, light=1.0, exposure=0.0)
    return d


def ladder_studio():
    def props(p):
        R = sorted(rungs(p), key=lambda q: q[2])
        return [on(p, "throw", *R[3], w=0.33, front=0.5, back=0.4, color="#E5DCCB"), on(p, "throw", *R[1], w=0.33, front=0.3, back=0.24, color="#B65A3C", seed=3)]
    d = studio("ladder", az=-24, el=5, props=props, top=0.0, fill=0.86)
    wy = max(i.solid.bounding_box()[4] for i in d["pieces"][0].b.items) / 1000
    d.update(room="room", wall_y=wy, wall="#C9CFC6", window_x=-2.4, light=1.0, exposure=0.0)
    return d


def explode(color=None):
    """KNOT, three rods and the KEY pulled apart along their own axes."""
    b = Build("exploded", "", "")
    for n, (p, a) in P.AXES.items():
        s = {"x": 1, "y": -1, "z": 1}[n]
        b.rod(p + a * s * 62, p + a * s * 230)
    b.put(P.knot("R"), np.eye(4))
    b.put(P.key_long(), mat(P.KEY_FRAME, P.DIAG * 88))
    return b


def joint():
    b = Build("joint", "", "")
    for n, (p, a) in P.AXES.items():
        s = {"x": (-33, 300), "y": (-300, 33), "z": (-300, 260)}[n]
        b.rod(p + a * s[0], p + a * s[1])
    b.put(P.knot("R"), np.eye(4))
    b.put(P.key_long(), mat(P.KEY_FRAME))
    return b


def s_exploded():
    pl = Placed(explode(), 0, 0, 0.30)
    return dict(pieces=[pl], room="studio", layers=True, span=0.42, depth=1.0, light=1.1, res=(1600, 1200), samples=72,
                cam=dict(loc=(0.62, -0.50, 0.70), target=(0.040, -0.015, 0.318), lens=84, fstop=9))


def s_joint():
    pl = Placed(joint(), 0, 0, 0.30)
    return dict(pieces=[pl], room="studio", layers=True, span=0.40, depth=1.0, light=1.1, res=(1600, 1200), samples=72,
                cam=dict(loc=(0.36, -0.22, 0.52), target=(0.004, -0.004, 0.303), lens=80, fstop=8))


WAYS = [("#2F4F44", "#F2542D"), ("#E6DED0", "#2F5FD0"), ("#B65A3C", "#F0E4CF"), ("#33415A", "#F0B429")]


def s_colourways():
    pcs = []
    for i, (c, a) in enumerate(WAYS):
        b = joint()
        for it in b.items:
            if it.kind == "rod":
                L = it.p1 - it.p0
                d = L / np.linalg.norm(L)
                it.p0, it.p1 = (it.p0 if it.p0 @ d > -100 else it.p0 + d * 165), (it.p1 if it.p1 @ d < 100 else it.p1 - d * 165)
            else:
                it.color = a if it.accent else c
        pcs.append(Placed(b, (i - 1.5) * 0.27, 0, 0.1355, rz=-112))
    return dict(pieces=pcs, room="studio", layers=True, span=0.62, depth=1.0, res=(1920, 900), samples=64,
                light=1.2, exposure=0.15,
                cam=dict(loc=(0.10, -1.72, 0.74), target=(0.0, 0, 0.125), lens=62))


GROUPS = [
    ("JOIN RODS", [("KNOT-R", "3 rods"), ("KNOT-L", "mirrored"), ("LINK-R", "2 rods"), ("LINK-L", "mirrored"), ("TEE", "T, one plane"), ("ELBOW", "corner"), ("BRACE", "45°"), ("SWIVEL", "any angle"), ("SPLICE", "longer"), ("TWIN", "side by side")]),
    ("CARRY BOARDS, HOLD WALLS", [("PERCH", "on a post"), ("PERCH-XL", "200 mm deep"), ("SADDLE", "on a rod"), ("LEG", "under a top"), ("CROWN", "slanted rod"), ("ANCHOR", "along a wall"), ("FLANGE", "off a wall"), ("BOX-L", "box corner"), ("BOX-T", "divider")]),
    ("STORE AND HANG", [("RUNNER", "drawer rail"), ("CORNER", "drawer box"), ("PULL", "handle"), ("BIN", "printed drawer"), ("CUP", "pens, pots"), ("TRAY", "round dish"), ("HOOK", "5 kg"), ("BOOKEND", "18 mm boards")]),
    ("CLOSE · STAND", [("PANEL", "6 mm skins"), ("HINGE", "door"), ("LATCH", "door stop"), ("COLLAR", "stop ring"), ("FOOT", "post end"), ("PAD", "levels 8 mm"), ("CASTOR", "11 mm stem"), ("CAP", "cap or TPU foot")]),
    ("LOCK · LIGHT · TOOLS", [("KEY", "locks KNOT, LINK"), ("KEY-S", "locks the rest"), ("LAMP", "E27 ring"), ("CORD", "cable clip"), ("SAW-GUIDE", "square cuts"), ("FIT-TEST", "print first")]),
]
VIEW = (-24.0, 48.0)                       # azimuth, elevation of the parts poster


def view_axes():
    a, e = np.radians(VIEW[0]), np.radians(VIEW[1])
    d = np.array([np.sin(a) * np.cos(e), -np.cos(a) * np.cos(e), np.sin(e)])
    r = np.array([np.cos(a), np.sin(a), 0.0])
    return d, r, np.cross(d, r)


def s_parts():
    """All parts, print side down, in rows that read straight in the picture."""
    cat = {p.name: p for p in P.catalogue()}
    d, r, u = view_axes()
    up = np.array([-r[1], r[0], 0.0])               # on the table, away from the viewer
    W, x_gap = 1500.0, 30.0
    b, labels, y = Build("parts", "", ""), [], 0.0
    for title, row in GROUPS:
        q = []
        for n, sub in row:
            m = cat[n].printable()
            v = np.array(m.to_mesh().vert_properties)[:, :3]
            sx, sy = v @ r, v @ u
            q.append((n, sub, sx.min(), sx.max(), sy.min(), sy.max()))
        high = max(a[5] - a[4] for a in q)
        free = (W - sum(max(a[3] - a[2], 92) for a in q)) / (len(q) - 1)
        x = 0.0
        y -= high + 40
        labels.append(("title", title, 0.0, y + high + 30))
        for n, sub, x0, x1, y0, y1 in q:
            w = max(x1 - x0, 92)
            cx = x + w / 2
            # table point whose picture position is (cx, y) for the part's lowest line
            t = r * (cx - (x0 + x1) / 2) + up * ((y - y0) / (up @ u))
            R = k.frame(cat[n].up).T
            raw = k.place(cat[n].body, R).bounding_box()
            b.put(cat[n], mat(R, np.array([-(raw[0] + raw[3]) / 2, -(raw[1] + raw[4]) / 2, -raw[2]]) + t))
            labels.append(("part", n, cx, y - 20, sub))
            x += w + free
        y -= 84
    # picture coordinates (along r, along u) -> centre
    cx, cy = W / 2, (y + 30) / 2
    tgt = (r * cx + up * (cy / (up @ u))) / 1000
    res, scale = (2200, 1950), 1.66
    return dict(pieces=[Placed(b)], room="studio", bg="#E9E3D8", depth=6.0, span=1.15, light=1.1, exposure=0.0, res=res, samples=56, ambient=0.55,
                cam=dict(loc=(tgt + d * 3).tolist(), target=tgt.tolist(), ortho=scale), labels=dict(items=labels, cx=cx, cy=cy, scale=scale * 1000))


def annotate(path, lab):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(path).convert("RGB")
    g, f = ImageDraw.Draw(im), im.width / lab["scale"]

    def font(sz, bold):
        for n in (("DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf") if bold else ("LiberationSans-Regular.ttf", "DejaVuSans.ttf")):
            try:
                return ImageFont.truetype(n, int(sz * im.width / 2200))
            except OSError:
                pass
        return ImageFont.load_default()
    for it in lab["items"]:
        X = im.width / 2 + (it[2] - lab["cx"]) * f
        Y = im.height / 2 - (it[3] - lab["cy"]) * f
        if it[0] == "title":
            g.text((X, Y), it[1], font=font(21, True), fill="#C2401F", anchor="ls")
        else:
            g.text((X, Y), it[1], font=font(23, True), fill="#22332D", anchor="ma")
            g.text((X, Y + 30 * im.width / 2200), it[4], font=font(21, False), fill="#5E665F", anchor="ma")
    im.save(path, quality=93)


def s_drawer_detail():
    b = open_drawer(F.drawers(), 2, 175)
    return dict(pieces=[Placed(b)], room="studio", layers=True, span=0.55, depth=1.4, res=(1600, 1200), samples=64,
                cam=dict(loc=(0.62, -0.98, 0.93), target=(0.02, -0.16, 0.515), lens=62, fstop=8),
                light=1.15, exposure=0.15,
                props=[dict(type="stack", x=-0.03, y=-0.20, z=0.487, n=2, seed=5)])


SHOTS = {
    "living": s_living, "work": s_work, "hall": s_hall, "kitchen": s_kitchen,
    "exploded": s_exploded, "joint": s_joint, "colourways": s_colourways, "parts": s_parts, "drawer_detail": s_drawer_detail,
    "shelf": lambda: studio("shelf", top=0.4, props=shelf_props),
    "desk": lambda: studio("desk", top=0.4, el=15, props=lambda p: [on(p, "laptop", 0, -40, 740), on(p, "mug", 260, -60, 740), on(p, "stack", 420, 90, 740, n=3), on(p, "vase", -420, 120, 740, h=0.2, branch=dict(h=0.3)), on(p, "headphones", -309, -222, 658)]),
    "coffee_table": lambda: studio("coffee_table", top=0.16, el=17, props=lambda p: [on(p, "bowl", -120, 70, boards(p, "round top")[0].hi[2], r=0.12), on(p, "stack", 130, -60, boards(p, "round top")[0].hi[2], n=2, seed=7)]),
    "side_table": lambda: studio("side_table", top=0.48, el=15, props=lambda p: [on(p, "vase", 20, 30, 480, h=0.2, r=0.055, branch=dict(h=0.3, seed=8)), on(p, "mug", 90, -90, 480, color="#C96A48")]),
    "bench": lambda: studio("bench", el=15, top=0.05, fill=0.86, props=lambda p: [on(p, "cushion", -240, 0, 450), on(p, "shoes", -170, 10, 163, color="#B65A3C"), on(p, "shoes", 80, 10, 163)]),
    "coat_rack": lambda: studio("coat_rack", top=0.0, props=lambda p: [on(p, "garment", -200 + 130 * i, -30, 1616, color=c, rz=1.25, seed=i, h=0.8) for i, c in enumerate(("#C9BBA5", "#33433D", "#B65A3C"))]
                                + [on(p, "shoes", -150, 0, boards(p, "shoe board")[0].hi[2])]),
    "drawers": lambda: studio("drawers", top=0.34, az=24, el=16, build=open_drawer(F.drawers(), 2, 130), props=lambda p: [on(p, "plant", -60, 30, 683, h=0.28, pot=0.07, n=18), on(p, "mug", 110, -80, 683)]),
    "wall_shelf": wall_studio,
    "trolley": lambda: studio("trolley", el=15, top=0.14, props=lambda p: castors(p) + [on(p, "cuttingboard", -110, -30, boards(p, "shelf board")[2].hi[2]), on(p, "bowl", 150, 40, boards(p, "shelf board")[2].hi[2], r=0.12),
                                                                            on(p, "jar", -120, 0, boards(p, "shelf board")[1].hi[2]), on(p, "jar", 0, 0, boards(p, "shelf board")[1].hi[2], fill="#6B3E26"), on(p, "basket", 0, 0, boards(p, "shelf board")[0].hi[2], w=0.38, d=0.3, h=0.18)]),
    "cabinet": lambda: studio("cabinet", top=0.46, az=26, el=13, build=F.cabinet(open_deg=108), props=lambda p: [on(p, "vase", 120, 20, 920, h=0.2, r=0.06, branch=dict(h=0.3, seed=5)), on(p, "basket", 0, 0, boards(p, "lower shelf")[0].hi[2], w=0.34, d=0.25, h=0.16),
                                                                                                 on(p, "stack", 0, 10, boards(p, "cabinet floor")[0].hi[2], n=4, seed=3)]),
    "cube": lambda: studio("cube", top=0.26, el=15, props=lambda p: [on(p, "books", -300, 150, 31, n=8, seed=6), on(p, "vase", 180, 150, 31, h=0.19, r=0.06), on(p, "plant", 200, 150, 380 - 12, h=0.28, pot=0.065, n=18)]),
    "lamp": lambda: studio("lamp", az=-18, el=9, top=0.0, props=lambda p: [pendant(p, r=0.14, drop=0.34)] + [on(p, "mug", i.M[0, 3] + 85 * np.cos(np.radians(200)), i.M[1, 3] + 85 * np.sin(np.radians(200)), i.M[2, 3] + 4) for i in p.b.items if i.name == "TRAY"]),
    "ladder": ladder_studio,
    "mini_drawers": lambda: studio("mini_drawers", top=0.3, az=24, el=18, build=open_drawer(F.mini_drawers(), 1, 90), props=lambda p: [on(p, "vase", -60, 20, 421, h=0.13, r=0.05, branch=dict(h=0.22, seed=3)), on(p, "stack", 60, 20, 421, n=2)]),
}


def main():
    a = sys.argv[1:]
    if "--list" in a:
        return print(" ".join(SHOTS))
    draft = "--draft" in a
    TMP.mkdir(parents=True, exist_ok=True)
    py = os.environ.get("BPY_PYTHON")
    for name in [x for x in a if not x.startswith("-")] or SHOTS:
        d = SHOTS[name]()
        d["pieces"] = [p.data() for p in d["pieces"]]
        out = (TMP / f"{name}.jpg") if draft else HOME / "renders" / f"{name}.jpg"
        d["out"] = str(out)
        d.setdefault("samples", 56)
        if draft:
            d["samples"], d["res"] = 24, [int(q * 0.5) for q in d["res"]]
        f = TMP / f"{name}.json"
        f.write_text(json.dumps(d))
        script = str(HOME / "tools" / "render_scene.py")
        r = subprocess.run([py, script, str(f)] if py else ["blender", "-b", "--factory-startup", "-P", script, "--", str(f)], capture_output=True, text=True)
        ok = r.returncode == 0 and "wrote" in r.stdout
        if ok and d.get("labels"):
            annotate(out, d["labels"])
        print(("ok   " if ok else "FAIL ") + str(out) + ("" if ok else "\n" + (r.stdout + r.stderr)[-1800:]), flush=True)


if __name__ == "__main__":
    main()
