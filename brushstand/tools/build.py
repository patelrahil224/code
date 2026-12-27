#!/usr/bin/env python3
"""Build the brushstand collection.

For every design x brand x brush count it
  1. exports the stand to designs/NN_name/stl/<variant>.stl (OpenSCAD
     flattens to CSG, Manifold evaluates it: tools/fastscad.py),
  2. records the interface the SCAD file echoed in <variant>.iface.json,
  3. writes a 3MF next to the STL for Bambu Studio / OrcaSlicer,
and builds the pocket fit-test rings into calibration/.

usage: python3 brushstand/tools/build.py [--only minimal-oralb-1]
"""
import argparse
import ast
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import trimesh

HERE = Path(__file__).resolve().parent
COLL = HERE.parent
sys.path.insert(0, str(COLL.parent / "tools"))
import fastscad  # noqa: E402

BRANDS = ["oralb", "sonicare"]
COUNTS = [1, 2]


def designs():
    for d in sorted((COLL / "designs").iterdir()):
        if (d / "meta.json").exists():
            yield d, json.loads((d / "meta.json").read_text())


def variants():
    for d, meta in designs():
        for b in BRANDS:
            for n in COUNTS:
                yield d, meta, b, n, f"{meta['slug']}-{b}-{n}"


def defines(brand, n, part="stand", extra=()):
    return [f'BRAND="{brand}"', f"BRUSHES={n}", f'PART="{part}"', *extra]


def read_echo(scad: Path, defs) -> dict:
    """Run OpenSCAD for its echo output only and parse NAME = value lines."""
    with tempfile.TemporaryDirectory() as td:
        out = Path(td, "x.echo")
        cmd = ["openscad", "-o", str(out)]
        for x in defs:
            cmd += ["-D", x]
        subprocess.run(cmd + [str(scad)], check=True, capture_output=True)
        text = out.read_text()
    res = {}
    for m in re.finditer(r"ECHO: (\w+) = (.*)", text):
        v = m.group(2).replace("true", "True").replace("false", "False")
        res[m.group(1)] = ast.literal_eval(v)
    f = res["IFACE"]
    keys = ["brand", "cw", "cd", "n", "ch", "seat", "handle_d", "pw", "pd",
            "plinth_h", "collar_zc", "collar_ri", "collar_wrap", "lift",
            "brush_dy", "fit_clr", "wall"]
    res["iface"] = dict(zip(keys, f))
    return res


def build_one(scad: Path, defs, stl: Path) -> dict:
    stl.parent.mkdir(parents=True, exist_ok=True)
    mesh = fastscad.render(scad, stl, defs)
    echo = read_echo(scad, defs)
    meta = {"iface": echo["iface"], "brush_x": echo["BRUSH_X"],
            "bridges": echo["BRIDGES"], "bays": echo["BAYS"],
            "bbox": [round(float(v), 2) for v in (mesh.bounds[1] - mesh.bounds[0])],
            "volume_cm3": round(float(mesh.volume) / 1000, 1)}
    stl.with_suffix(".iface.json").write_text(json.dumps(meta, indent=1))
    trimesh.load(stl, force="mesh").export(stl.with_suffix(".3mf"))
    return meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    jobs = []
    for d, meta, b, n, name in variants():
        if a.only and name not in a.only:
            continue
        jobs.append((d / "stand.scad", defines(b, n), d / "stl" / f"{name}.stl", name))
        for acc in meta.get("accents", []):
            jobs.append((d / "stand.scad", defines(b, n, acc["part"]),
                         d / "stl" / "accent" / f"{name}-{acc['part']}.stl", f"{name}-{acc['part']}"))
    if not a.only:
        first = next(designs())[0] / "stand.scad"
        for b in BRANDS:
            jobs.append((first, defines(b, 1, "fit_test"),
                         COLL / "calibration" / f"fit-test-{b}.stl", f"fit-test-{b}"))

    def run(j):
        scad, defs, stl, name = j
        try:
            m = build_one(scad, defs, stl)
            return f"ok   {name:26s} {m['bbox'][0]:6.1f} x {m['bbox'][1]:6.1f} x {m['bbox'][2]:6.1f} mm  {m['volume_cm3']:6.1f} cm3"
        except Exception as e:  # noqa: BLE001
            return f"FAIL {name}: {e}"

    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(run, jobs))
    print("\n".join(res))
    sys.exit(1 if any(r.startswith("FAIL") for r in res) else 0)


if __name__ == "__main__":
    main()
