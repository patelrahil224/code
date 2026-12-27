#!/usr/bin/env python3
"""Prove every check in check.py can fail: feed each one a deliberately
broken sample and expect at least one problem. Also prove a good sample
passes. A check that has never failed proves nothing.

usage: python3 brushstand/tools/test_checks.py
"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build  # noqa: E402
import check as C  # noqa: E402

COLL = HERE.parent
MIN = COLL / "designs/01_minimal/stand.scad"
ORG = COLL / "designs/02_organizer/stand.scad"


def built(scad, extra=(), brand="oralb", n=1):
    with tempfile.TemporaryDirectory() as td:
        stl = Path(td, "x.stl")
        meta = build.build_one(scad, build.defines(brand, n, extra=extra), stl)
        return trimesh.load(stl, force="mesh"), meta


def box(x, y, z, at=(0, 0, 0)):
    return trimesh.creation.box([x, y, z]).apply_translation(np.add(at, [0, 0, z / 2]))


def main():
    good, gmeta = built(MIN)
    org, ometa = built(ORG)
    gi = gmeta["iface"]
    blank = {"brush_x": [], "bridges": [], "bays": []}

    holey = good.copy()
    holey.update_faces(np.arange(len(holey.faces)) > 10)

    thin = trimesh.boolean.difference([box(40, 40, 30), box(38.8, 38.8, 31, (0, 0, 2))], engine="manifold")
    ledge = trimesh.boolean.union([box(10, 10, 30), box(40, 10, 4, (15, 0, 26))], engine="manifold")
    tower = box(20, 20, 200)
    # vertical knife edge: a 10 deg wedge in plan, extruded 30 mm
    wedge = trimesh.creation.extrude_polygon(
        __import__("shapely.geometry", fromlist=["Polygon"]).Polygon(
            [(0, 0), (40, -3.5), (40, 3.5)]), 30)

    def b(extra):
        m, meta = built(MIN, extra)
        return m, meta["iface"], meta

    sonic_iface = dict(gi, cw=52.0, cd=52.0, n=2.0, pw=53.5, pd=53.5)

    cases = [
        ("watertight", C.c_watertight, holey, gi, gmeta),
        ("bed", C.c_bed, box(300, 20, 20), gi, blank),
        ("bed (floating)", C.c_bed, box(20, 20, 20, (0, 0, 5)), gi, blank),
        ("pocket (wrong brand)", C.c_pocket, good, sonic_iface, gmeta),
        ("charger (clearance 0.2)", C.c_charger, *b(["FIT_CLR=0.2"])),
        ("handle (collar too small)", C.c_handle, *b(["COLLAR_RI=12"])),
        ("removal (collar closed)", C.c_removal, *b(["COLLAR_WRAP=0.95"])),
        ("wall (0.6 mm shell)", C.c_wall, thin, gi, blank),
        ("wall (10 deg knife edge)", C.c_wall, wedge, gi, blank),
        ("overhang (ledge)", C.c_overhang, ledge, gi, blank),
        ("bays (paste bay too small)", C.c_bays, org, gi,
         dict(ometa, bays=[b[:3] + [70, 40] + b[5:] if b[0] == "toothpaste" else b for b in ometa["bays"]])),
        ("stability (tall tower)", C.c_stability, tower, gi, blank),
    ]
    ok = True
    for row in cases:
        name, fn, m, iface, meta = row
        probs = fn(m, iface, meta)
        hit = bool(probs)
        ok &= hit
        print(f"{'ok  ' if hit else 'MISS'} {name:30s} -> {probs[0] if probs else 'no failure reported'}")

    # accent part: sunk 1 mm into the body (overlap), lifted 1 mm (floating)
    fl = COLL / "designs/03_flute/stand.scad"
    fbody, _ = built(fl)
    with tempfile.TemporaryDirectory() as td:
        bz = Path(td, "bz.stl")
        build.build_one(fl, build.defines("oralb", 1, "bezel"), bz)
        bezel = trimesh.load(bz, force="mesh")
    for name, dz in (("accent (sunk into body)", -1.0), ("accent (floating)", 1.0)):
        probs = C.c_accent(fbody, bezel.copy().apply_translation([0, 0, dz]), "bezel")
        ok &= bool(probs)
        print(f"{'ok  ' if probs else 'MISS'} {name:30s} -> {probs[0] if probs else 'no failure reported'}")
    probs = C.c_accent(fbody, bezel, "bezel")
    ok &= not probs
    print(f"{'ok  ' if not probs else 'BAD '} good sample flute-oralb-1 bezel passes {probs or ''}")

    # round-3 behaviours: lift straight out, rotated pockets and bays, and
    # overhang of a second-colour part
    lid = trimesh.boolean.union([good, box(60, 60, 4, (0, 0, 150))], engine="manifold")
    up = dict(gmeta, removal="up")
    rot = dict(gmeta, brushes=[[0.0, 0.0, 90.0]])
    ledge_acc = box(30, 10, 3, (32, 0, 14))
    turned = dict(ometa, bays=[b[:7] + [90] for b in ometa["bays"] if b[0] == "floss"])
    for name, probs in (
            ("removal up (lid over bore)", C.c_removal(lid, gi, up)),
            ("pocket (rotated 90 deg)", C.c_pocket(good, gi, rot)),
            ("bays (rectangle turned 90)", C.c_bays(org, gi, turned)),
            ("accent overhang (ledge)", [p for p in C.c_accent(good, ledge_acc, "ledge", gmeta)
                                         if "overhang" in p])):
        ok &= bool(probs)
        print(f"{'ok  ' if probs else 'MISS'} {name:30s} -> {probs[0] if probs else 'no failure reported'}")
    probs = C.c_removal(good, gi, up)
    ok &= not probs
    print(f"{'ok  ' if not probs else 'BAD '} good sample lifts straight out {probs or ''}")

    for nm, (m, meta) in (("minimal-oralb-1", (good, gmeta)), ("organizer-oralb-1", (org, ometa))):
        probs = [p for c in C.CHECKS for p in c(m, meta["iface"], meta)]
        ok &= not probs
        print(f"{'ok  ' if not probs else 'BAD '} good sample {nm} passes all checks {probs or ''}")
    print("\nall checks proven" if ok else "\nSOME CHECKS NEVER FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
