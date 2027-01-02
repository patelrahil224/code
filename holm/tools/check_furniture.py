#!/usr/bin/env python3
"""Furniture check: nothing overlaps except intended fits, everything stands
on the floor, drawers open and the door swings.

usage: check_furniture.py [PIECE ...]"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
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


def check(name):
    b = F.ALL[name]()
    msg = [f"{v} mm3 {x} / {y}" for v, x, y, *_ in b.clashes()]
    z = min(i.solid.bounding_box()[2] for i in b.items)
    if name not in ("wall_shelf", "trolley") and abs(z) > 0.3:
        msg.append(f"lowest point at z = {z:.1f}")
    return name, msg + motion(name), len(b.items)


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(F.ALL, key=lambda n: n not in ("drawers", "cabinet", "trolley", "shelf"))
    bad = 0
    with ProcessPoolExecutor(4) as ex:
        for n, msg, k in ex.map(check, names):
            bad += bool(msg)
            print(f"{'FAIL' if msg else 'ok  '} {n:13s} {k:3d} pieces  {'; '.join(msg[:6])}")
    sys.exit(bool(bad))
