#!/usr/bin/env python3
"""Slice every STL with PrusaSlicer (generic 256 mm machine, PETG, 0.2 mm, 5
walls, 25 % gyroid, no supports) and store the real filament weights in
stl/parts.json. Small-footprint parts get a 5 mm brim. Fails if a part does
not slice or the slicer still reports a stability problem.

usage: check_slice.py [PART ...]"""
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HOME = Path(__file__).resolve().parent.parent
ARGS = ["--nozzle-diameter", "0.4", "--layer-height", "0.2", "--first-layer-height", "0.2", "--perimeters", "5", "--fill-density", "25%",
        "--fill-pattern", "gyroid", "--filament-density", "1.27", "--filament-diameter", "1.75", "--bed-shape", "0x0,256x0,256x256,0x256",
        "--max-print-height", "256", "--center", "128,128", "--temperature", "250", "--bed-temperature", "80", "--threads", "1", "--use-relative-e-distances", "--layer-gcode", "G92 E0"]


BRIM = {"KNOT-R", "KNOT-L", "LINK-R", "LINK-L", "RUNNER", "CORNER", "PULL"}


def one(n):
    with tempfile.TemporaryDirectory() as t:
        g = Path(t, "x.gcode")
        r = subprocess.run(["prusa-slicer", "-g", *ARGS, *(["--brim-width", "5", "--brim-type", "outer_only"] if n in BRIM else []), "-o", str(g), str(HOME / "stl" / f"{n.lower()}.stl")], capture_output=True, text=True)
        if not g.exists():
            return n, None, (r.stdout + r.stderr)[-300:]
        m = re.search(r"filament used \[g\] = ([\d.]+)", g.read_text())
        warn = re.findall(r"print warning:(.*?)\d+ =>", r.stdout + r.stderr, re.S)
        warn = [" ".join(w.split()) for w in warn]
        return n, round(float(m.group(1)), 1), "; ".join(warn)[:200]


f = HOME / "stl" / "parts.json"
info = json.loads(f.read_text())
bad = 0
with ThreadPoolExecutor(4) as ex:
    for n, g, w in ex.map(one, sys.argv[1:] or info):
        bad += g is None or bool(w)
        if g is not None:
            info[n]["brim"] = n in BRIM
        if g is not None:
            info[n]["grams"] = g
        print(f"{'ok  ' if g and not w else 'FAIL'} {n:10s} {g} g  {w}")
f.write_text(json.dumps(info, indent=1))
sys.exit(bool(bad))
