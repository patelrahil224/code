#!/usr/bin/env python3
"""Prove every check in check.py can fail. Each test takes a good, built
design (01_eclipse), breaks one thing on purpose, and expects that check
to report a problem. The unbroken design must pass every check.
A check that has never failed proves nothing.

usage: python3 magstand/tools/test_checks.py
"""
import copy
import json
import sys
from pathlib import Path

import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check as C  # noqa: E402
import morph_check  # noqa: E402

COLL = HERE.parent
GOOD = COLL / "designs" / "01_eclipse"


def fresh():
    return C.Design(GOOD)


def box(size, at):
    return trimesh.creation.box(size).apply_translation(at)


def world(D, p):
    return (C.head_matrix(D.head) @ [*p, 1])[:3]


def hbox(D, size, p):
    """Box given in the head frame."""
    return trimesh.creation.box(size).apply_translation(p).apply_transform(C.head_matrix(D.head))


def case(name, check, breaker):
    D = fresh()
    breaker(D)
    probs = check(D)
    ok = bool(probs)
    print(f"{'ok  ' if ok else 'MISS'} {name:34s} -> {probs[0] if probs else 'no problem reported'}")
    return ok


def main():
    D = fresh()
    base = C.check_design(D)
    results = []
    print(("ok  " if not base else "MISS") + f" good design passes all checks       -> {base[:1] or 'clean'}")
    results.append(not base)

    def holey(D):
        m = D.prints["ring"]
        D.prints["ring"] = trimesh.Trimesh(m.vertices, m.faces[20:], process=False)
    results.append(case("watertight: faces removed", C.c_watertight, holey))

    def huge(D):
        D.prints["horizon"] = D.prints["horizon"].copy().apply_scale([1.3, 1, 1])
    results.append(case("bed: part 265 mm long", C.c_bed, huge))

    def float_(D):
        D.prints["ring"] = D.prints["ring"].copy().apply_translation([0, 0, 2])
    results.append(case("bed: part floats 2 mm", C.c_bed, float_))

    def pocket(D):
        D.lib = dict(D.lib, pocket_d=D.lib["pocket_d"] + 0.8)
    results.append(case("head: pocket 0.8 mm off library", C.c_head, pocket))

    def depth(D):
        D.lib = dict(D.lib, pocket_depth=D.lib["pocket_depth"] + 0.6)
    results.append(case("head: pocket depth off library", C.c_head, depth))

    def recline(D):
        D.head = [*D.head[:3], 35]
    results.append(case("head: recline 35 deg", C.c_head, recline))

    def plug(D):
        D.parts["plug"] = hbox(D, [10, 10, 2], [10, 0, -2])
    results.append(case("puck: lump in the pocket", C.c_puck, plug))

    def relief(D):
        D.parts["plug"] = hbox(D, [4, 4, 2], [0, -32, -1])
    results.append(case("puck: strain relief blocked", C.c_puck, relief))

    def cable(D):
        p = np.asarray(D.iface["cable"])[-2]
        D.parts["plug"] = box([12, 12, 12], p)
    results.append(case("cable: obstacle on the route", C.c_cable, cable))

    def cable_short(D):
        D.iface = dict(D.iface, cable=D.iface["cable"][:4])
    results.append(case("cable: route stops mid-air", C.c_cable, cable_short))

    def phone(D):
        D.parts["plug"] = box([10, 10, 10], world(D, [0, 70, 6]))
    results.append(case("phone: post in the sweep", C.c_phone, phone))

    def camera(D):
        D.parts["plug"] = hbox(D, [6, 6, 1.6], [50, 30, -2.2])
    results.append(case("phone: lump in the camera zone", C.c_phone, camera))

    def low(D):
        D.head = [D.head[0], D.head[1], 80, D.head[3]]
    results.append(case("phone: head too low for the desk", C.c_phone, low))

    def dup(D):
        D.parts["ring2"] = D.parts["ring"].copy().apply_translation([0, 0, 1])
    results.append(case("overlap: colour bodies overlap", C.c_overlap, dup))

    def thin(D):
        a = trimesh.creation.box([40, 40, 30]).apply_translation([0, 0, 15])
        b = trimesh.creation.box([39, 39, 31]).apply_translation([0, 0, 17.5])
        D.prints["thin"] = trimesh.boolean.difference([a, b], engine="manifold")
    results.append(case("wall: 0.5 mm wall", C.c_wall, thin))

    def ledge(D):
        a = trimesh.creation.box([10, 10, 30]).apply_translation([0, 0, 15])
        b = trimesh.creation.box([40, 10, 4]).apply_translation([15, 0, 28])
        D.prints["ledge"] = trimesh.boolean.union([a, b], engine="manifold")
    results.append(case("overhang: flat ledge", C.c_overhang, ledge))

    def bridge(D):
        D.meta = copy.deepcopy(D.meta)
        D.meta["bridges"][0]["box"] = [-30, 30, -30, 30, 0, 10]
    results.append(case("overhang: bridge over 10 mm", C.c_overhang, bridge))

    def tippy(D):
        del D.parts["horizon"]
    results.append(case("stability: ring alone on its tenons", C.c_stability, tippy))

    def forward(D):
        D.head = [D.head[0], D.head[1] - 40, D.head[2], D.head[3]]
    results.append(case("stability: phone 40 mm further out", C.c_stability, forward))

    box_ = json.loads((COLL.parent / "docs" / "morph-magstand.json").read_text())
    b2 = copy.deepcopy(box_)
    first = next(iter(b2["designs"]))
    b2["designs"]["clone"] = dict(b2["designs"][first])
    p = morph_check.problems(b2)
    print(f"{'ok  ' if p else 'MISS'} {'morph: cloned design':34s} -> {p[0] if p else 'no problem reported'}")
    results.append(bool(p))

    n_bad = results.count(False)
    print("\nall checks proven" if not n_bad else f"\n{n_bad} test(s) did not behave")
    sys.exit(1 if n_bad else 0)


if __name__ == "__main__":
    main()
