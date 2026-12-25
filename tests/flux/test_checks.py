#!/usr/bin/env python3
"""Every FLUX check must fail on a deliberately broken sample (and pass on a good one).

usage: python3 tests/flux/test_checks.py      (exit 1 if a check never fires)
"""
import copy
import json
import sys
import tempfile
from pathlib import Path

import trimesh

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "flux"))
import fastscad  # noqa: E402
from check import check_design  # noqa: E402
import morph_check  # noqa: E402

LIB = ROOT / "lib" / "wallart.scad"
GOOD_BASE = "with_keyholes([[-60, 20], [60, 20]]) translate([-100, -70, 0]) cube([200, 140, 9]);"
GOOD_META = {
    "plates": {"panel": {"place": [0, 0, 0], "keyholes": [[-60, 20], [60, 20]]}},
    "parts": [{"name": "base", "plate": "panel", "color": "#ffffff", "ams": 1}],
}


def make(td: Path, name: str, parts: dict, meta: dict) -> Path:
    d = td / name
    (d / "stl").mkdir(parents=True)
    for pname, src in parts.items():
        scad = d / f"{pname}.scad"
        scad.write_text(f"include <{LIB}>\n$fn=48;\n{src}\n")
        fastscad.render(scad, d / "stl" / f"{pname}.stl")
    (d / "meta.json").write_text(json.dumps(meta))
    return d


def meta_with(**plate_kw):
    m = copy.deepcopy(GOOD_META)
    m["plates"]["panel"].update(plate_kw)
    return m


CASES = [
    # (name, parts, meta, expected rule substring)
    ("oversize", {"base": "with_keyholes([[-60,20],[60,20]]) translate([-130,-70,0]) cube([260,140,9]);"},
     GOOD_META, "build volume (x)"),
    ("depth", {"base": GOOD_BASE + " cylinder(d=20, h=30);"}, GOOD_META, "relief depth"),
    ("overlap", {"base": GOOD_BASE, "accent": "translate([-10,-10,5]) cube([20,20,6]);"},
     {**GOOD_META, "parts": GOOD_META["parts"] + [{"name": "accent", "plate": "panel", "color": "#f00", "ams": 2}]},
     "colour bodies overlap"),
    ("colours", {"base": GOOD_BASE, **{f"c{i}": f"translate([{-80 + 30 * i},-50,9]) cube([10,10,2]);" for i in range(4)}},
     {**GOOD_META, "parts": GOOD_META["parts"] + [{"name": f"c{i}", "plate": "panel", "color": f"#00{i}", "ams": i + 2} for i in range(4)]},
     "colours per plate"),
    ("no keyhole cut", {"base": "translate([-100,-70,0]) cube([200,140,9]);"}, GOOD_META, "keyhole matches lib (entry hole open)"),
    ("too thin at keyhole", {"base": "with_keyholes([[-60,20],[60,20]]) translate([-100,-70,0]) cube([200,140,6.5]);"},
     GOOD_META, "keyhole matches lib (skin above cavity)"),
    ("screw collision", {"base": GOOD_BASE + " translate([60,28,0]) cylinder(d=3, h=5);"}, GOOD_META, "no collision with screw"),
    ("thin feature", {"base": GOOD_BASE + " translate([-40,-40,9]) cube([0.5,60,2]);"}, GOOD_META, "min feature"),
    ("narrow gap", {"base": GOOD_BASE + " translate([-40,-40,9]) cube([3,60,2]); translate([-36.7,-40,9]) cube([3,60,2]);"},
     GOOD_META, "min gap"),
    ("overhang", {"base": GOOD_BASE + " translate([-30,-30,9]) cylinder(d=4,h=4); translate([-40,-40,13]) cube([20,20,2]);"},
     GOOD_META, "overhang"),
    ("overhang over a 0.5 mm gap", {"base": GOOD_BASE + " translate([-30,-30,9]) cylinder(d=4,h=0.6); translate([-40,-40,9.5]) cube([20,20,2]);"},
     GOOD_META, "overhang"),
    ("back not flat", {"base": "with_keyholes([[-60,20],[60,20]]) translate([-100,-70,0]) difference(){cube([200,140,9]); translate([10,10,-1]) cube([180,120,4]);}"},
     GOOD_META, "flat back contact"),
    ("off-centre single keyhole", {"base": "with_keyholes([[-60,20]]) translate([-80,-70,0]) cube([160,140,9]);"},
     meta_with(keyholes=[[-60, 20]]), "centre of mass under the single keyhole"),
    ("wide panel one keyhole", {"base": "with_keyholes([[0,20]]) translate([-100,-70,0]) cube([200,140,9]);"},
     meta_with(keyholes=[[0, 20]]), "keyholes on a panel wider"),
    ("CoM above screws", {"base": "with_keyholes([[-60,-60],[60,-60]]) translate([-100,-70,0]) cube([200,140,9]);"},
     meta_with(keyholes=[[-60, -60], [60, -60]]), "centre of mass below the seated screws"),
    ("too heavy", {"base": "with_keyholes([[-60,20],[60,20]]) translate([-120,-120,0]) cube([240,240,24]);"},
     GOOD_META, "mass per screw"),
    ("not on bed", {"base": "translate([0,0,1]) " + GOOD_BASE}, GOOD_META, "plate sits on the bed"),
    ("assembly collision", {"base": GOOD_BASE, "grille": "translate([-50,-50,0]) cube([100,100,2]);"},
     {"plates": {"panel": GOOD_META["plates"]["panel"],
                 "grille": {"place": [0, 0, 8], "hangs_with": "panel", "on_wall": False}},
      "parts": GOOD_META["parts"] + [{"name": "grille", "plate": "grille", "color": "#000", "ams": 1}]},
     "plates collide when assembled"),
]


# ---------------------------------------------------------------- XL (tiled) samples
def xl_tile(side, gap=0.0, dowel=True, pocket=True, keyholes=((-50, 20),)):
    """One 100 x 80 tile left (side=-1) or right (+1) of the seam x=0."""
    x0 = -100 - gap / 2 if side < 0 else gap / 2
    cuts = []
    if dowel:
        cuts += [f"dowel_cut({side * gap / 2}, {y}, {0 if side > 0 else 180});" for y in (-25, 25)]
    if pocket:
        cuts.append(f"bowtie_cut({side * gap / 2}, 0, 0);")
    kh = "[" + ",".join(f"[{side * abs(x)},{y}]" for x, y in keyholes) + "]"
    return (f"difference() {{ translate([{x0},-40,0]) cube([100,80,XL_BASE_T]); "
            f"{' '.join(cuts)} for (k = {kh}) keyhole_cut(k[0], k[1]); }}")


def xl_meta(keyholes=((-50, 20),), bowties=True):
    kh = lambda side: [[side * abs(x), y] for x, y in keyholes]  # noqa: E731
    return {"rigid": True,
            "plates": {"t00": {"place": [0, 0, 0], "keyholes": kh(-1),
                               "bridges": [{"c": [0, 0], "l": 40, "w": 10, "ang": 0, "z": 3.05}]},
                       "t01": {"place": [0, 0, 0], "keyholes": kh(1),
                               "bridges": [{"c": [0, 0], "l": 40, "w": 10, "ang": 0, "z": 3.05}]}},
            "parts": [{"name": "a", "plate": "t00", "color": "#fff", "ams": 1},
                      {"name": "b", "plate": "t01", "color": "#fff", "ams": 1}],
            "xl": {"tiles": 2, "dowels": [[0, -25, 180, 0, 1], [0, 25, 180, 0, 1]],
                   "bowties": [[0, 0, 0, 0, 1]] if bowties else []}}


XL_CASES = [
    ("XL: gap between tiles", {"a": xl_tile(-1, gap=0.5), "b": xl_tile(1, gap=0.5)}, xl_meta(), "tiles butt without a gap"),
    ("XL: dowel hole missing", {"a": xl_tile(-1), "b": xl_tile(1, dowel=False)}, xl_meta(), "pin fits its holes"),
    ("XL: bowtie pocket missing", {"a": xl_tile(-1), "b": xl_tile(1, pocket=False)}, xl_meta(), "key fits its pocket"),
    ("XL: seam without a key", {"a": xl_tile(-1), "b": xl_tile(1)}, xl_meta(bowties=False), "seam carries a bowtie key"),
    ("XL: CoM above the screws", {"a": xl_tile(-1, keyholes=((-50, -30),)), "b": xl_tile(1, keyholes=((-50, -30),))},
     xl_meta(keyholes=((-50, -30),)), "centre of mass below the seated screws"),
]


def main():
    fails = []
    with tempfile.TemporaryDirectory() as t:
        td = Path(t)
        good = make(td, "good", {"base": GOOD_BASE}, GOOD_META)
        p = check_design(good, GOOD_META)
        print(f"good sample: {'PASS' if not p else 'UNEXPECTED FAIL'}")
        for x in p:
            print("   ", x)
        if p:
            fails.append("good sample")
        # non-watertight: delete faces from the good mesh
        nw = make(td, "nonwatertight", {"base": GOOD_BASE}, GOOD_META)
        m = trimesh.load(nw / "stl" / "base.stl")
        m.update_faces(list(range(3, len(m.faces))))
        m.export(nw / "stl" / "base.stl")
        cases = [("non-watertight", nw, GOOD_META, "watertight")]
        for name, parts, meta, rule in CASES:
            cases.append((name, make(td, name.replace(" ", "_"), parts, meta), meta, rule))
        xg = make(td, "xl_good", {"a": xl_tile(-1), "b": xl_tile(1)}, xl_meta())
        p = check_design(xg, xl_meta())
        print(f"XL good sample: {'PASS' if not p else 'UNEXPECTED FAIL'}")
        for x in p:
            print("   ", x)
        if p:
            fails.append("XL good sample")
        for name, parts, meta, rule in XL_CASES:
            cases.append((name, make(td, name.replace(" ", "_").replace(":", ""), parts, meta), meta, rule))
        for name, d, meta, rule in cases:
            probs = check_design(d, meta)
            hit = any(rule in x for x in probs)
            print(f"{'ok  ' if hit else 'MISS'} {name:28s} -> expects '{rule}'" + ("" if hit else f"  got: {probs}"))
            if not hit:
                fails.append(name)
    # morphological box
    box = {"attributes": {f"a{i}": [f"o{j}" for j in range(5)] for i in range(6)},
           "designs": {"x": ["o0"] * 6, "y": ["o0", "o0", "o0", "o1", "o1", "o1"]}}
    hit = any("share 3 cells" in x for x in morph_check.check(box))
    print(f"{'ok  ' if hit else 'MISS'} {'morph: 3 shared cells':28s} -> expects 'share 3 cells'")
    if not hit:
        fails.append("morph")
    print("ALL CHECK TESTS PASS" if not fails else f"CHECK TESTS FAILED: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
