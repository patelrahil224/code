#!/usr/bin/env python3
"""Furniture check: nothing overlaps except intended fits, everything stands
on the floor, drawers open, the door swings, and nothing tips: TIP gives the
load in kg that each piece must take on the worst point of its top edge.

usage: check_furniture.py [PIECE ...]"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import shapely
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import furniture as F        # noqa: E402


def moving(b):
    """Item indices of every drawer, lowest first."""
    out = []
    if b.name == "drawers":
        floors = [i for i in b.items if i.name == "drawer floor"]
        for fl in floors:
            z0 = fl.lo[2] - 1
            grp = [i for i in b.items if i.name in ("drawer floor", "drawer side", "drawer front/back", "CORNER", "PULL")
                   and z0 <= i.solid.bounding_box()[2] and i.solid.bounding_box()[5] < z0 + 130]
            out.append(grp)
    if b.name == "mini-drawers":
        out = [[i] for i in b.items if i.name == "BIN"]
    return out


def motion(name):
    res = []
    b = F.ALL[name]()
    for grp in moving(b):
        rest = [i for i in b.items if all(i is not g for g in grp)]
        # closed: 1 mm further in must hit a stop
        push = sum((g.solid.translate([0, 6, 0]) ^ r.solid).volume() for g in grp for r in rest if _near(g, r, 6))
        if push < 3:
            res.append("drawer has no closing stop")
        for d in (40, 90, 140, 190):
            for g in grp:
                s = g.solid.translate([0, -d, 0])
                for r in rest:
                    if _near(g, r, d) and (s ^ r.solid).volume() > 15:
                        res.append(f"drawer hits {r.name} when {d} mm open")
    if name == "cabinet":
        for a in (20, 45, 90, 105):
            res += [f"door at {a} deg: {c}" for c in F.cabinet(open_deg=a).clashes()]
    return res


def _near(g, r, d):
    a, b = g.solid.bounding_box(), r.solid.bounding_box()
    return a[0] < b[3] and b[0] < a[3] and a[2] < b[5] and b[2] < a[5] and a[1] - d < b[4] and b[1] < a[4] + d


# wall pieces and the leaning ladder hold by the wall, the shelf is screwed to it
TIP = dict(desk=30, coffee_table=4, side_table=6, bench=30, coat_rack=5, drawers=20, trolley=20, cabinet=20, cube=20, mini_drawers=5)
KG = dict(rod=0.68e-6, board=0.50e-6, part=0.85e-6)         # per mm3: beech, spruce, 2/3 solid PETG


def weigh(b):
    m = np.array([i.solid.volume() * KG[i.kind] for i in b.items])
    bb = np.array([i.solid.bounding_box() for i in b.items])
    return m, (bb[:, :3] + bb[:, 3:]) / 2


def tipping(name, b):
    """Load (kg) on the rim of the highest board that starts to lift a foot."""
    m, c = weigh(b)
    cg = (m[:, None] * c).sum(0) / m.sum()
    top = max((i for i in b.items if i.kind == "board" and i.size[2] > 10), key=lambda i: i.solid.bounding_box()[5])
    v = np.array(top.solid.to_mesh().vert_properties)[:, :2]
    rim = np.vstack([v, [[(v[:, 0].min() + v[:, 0].max()) / 2, y] for y in (v[:, 1].min(), v[:, 1].max())],
                     [[x, (v[:, 1].min() + v[:, 1].max()) / 2] for x in (v[:, 0].min(), v[:, 0].max())]])
    low = []
    for i in b.items:
        if i.solid.bounding_box()[2] < 3 or (b.name == "trolley" and i.name == "CASTOR"):
            w = np.array(i.solid.to_mesh().vert_properties)[:, :3]
            low.append(w[w[:, 2] < w[:, 2].min() + 2.5][:, :2])
    hull = np.array(shapely.MultiPoint(np.vstack(low)).convex_hull.exterior.coords)
    worst = 1e9
    for a, e in zip(hull, hull[1:]):
        L = np.hypot(*(e - a))
        if L < 1e-6:
            continue
        n = np.array([-(e - a)[1], (e - a)[0]]) / L
        if (cg[:2] - a) @ n < 0:
            n = -n
        out = -((rim - a) @ n).min()                      # how far the rim reaches past this edge
        if out > 1:
            worst = min(worst, m.sum() * ((cg[:2] - a) @ n) / out)
    return m.sum(), worst


def lamp_margin(b, shade=0.8):
    """Boom lamp: righting moment over tipping moment with a 0.8 kg shade."""
    m, c = weigh(b)
    edge = max(i.hi[0] for i in b.items if i.name == "base")
    tip = b.cord_tip[0]
    return ((m * np.maximum(edge - c[:, 0], 0)).sum()) / ((m * np.maximum(c[:, 0] - edge, 0)).sum() + shade * (tip - edge))


def check(name):
    b = F.ALL[name]()
    msg = [f"{v} mm3 {x} / {y}" for v, x, y, *_ in b.clashes()]
    z = min(i.solid.bounding_box()[2] for i in b.items)
    if name not in ("wall_shelf", "trolley") and abs(z) > 0.3:
        msg.append(f"lowest point at z = {z:.1f}")
    note = ""
    if name in TIP:
        kg, load = tipping(name, b)
        note = f"{kg:4.1f} kg, tips at " + (f"{load:.0f} kg on the rim" if load < 500 else "nothing: rim inside the feet")
        if load < TIP[name]:
            msg.append(f"tips at {load:.1f} kg on the rim, needs {TIP[name]}")
    if name == "lamp":
        r = lamp_margin(b)
        note = f"stability {r:.1f} with a 0.8 kg shade"
        if r < 2:
            msg.append("boom lamp tips")
    return name, msg + motion(name), f"{len(b.items):3d} pieces  {note}"


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(F.ALL, key=lambda n: n not in ("drawers", "cabinet", "trolley", "shelf"))
    bad = 0
    with ProcessPoolExecutor(4) as ex:
        for n, msg, k in ex.map(check, names):
            bad += bool(msg)
            print(f"{'FAIL' if msg else 'ok  '} {n:13s} {k}  {'; '.join(msg[:6])}")
    sys.exit(bool(bad))
