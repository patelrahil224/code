#!/usr/bin/env python3
"""Photoreal bathroom renders of chosen variants (brushes, toothpaste,
floss and interdentals loaded) -> renders/bathroom-<variant>.jpg

Needs a Blender with OpenImageDenoise. The Ubuntu blender package has none;
the official build does, e.g. as the pip package `bpy` (4.2 or newer):
  pip install bpy && python3 brushstand/tools/render_bathroom.py minimal-sonicare-2

usage: render_bathroom.py VARIANT [...] [--samples 48] [--res 1600 1200]
"""
import argparse
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLL = HERE.parent
sys.path.insert(0, str(HERE))
from render import TMP, body_parts, props  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("variants", nargs="+")
    ap.add_argument("--samples", type=int, default=48)
    ap.add_argument("--res", type=int, nargs=2, default=[1600, 1200])
    ap.add_argument("--suffix", default="")
    ap.add_argument("--style", default="oak", choices=["oak", "luxe"])
    a = ap.parse_args()
    TMP.mkdir(parents=True, exist_ok=True)
    py = os.environ.get("BPY_PYTHON") or (sys.executable if importlib.util.find_spec("bpy") else None)
    for v in a.variants:
        stl = next(COLL.glob(f"designs/*/stl/{v}.stl"))
        meta = json.loads(stl.with_suffix(".iface.json").read_text())
        dmeta = json.loads((stl.parent.parent / "meta.json").read_text())
        parts = body_parts(stl, meta, dmeta, "satin")
        for acc in dmeta.get("accents", []):
            parts.append({"file": str(stl.parent / "accent" / f"{v}-{acc['part']}.stl"),
                          "color": acc["colour"]["hex"], "finish": acc.get("finish", "gloss"), "role": "accent"})
        for i, (m, col, fin) in enumerate(props(meta, meta["iface"]["brand"])):
            f = TMP / f"{v}-bath-prop{i}.stl"
            m.export(f)
            parts.append({"file": str(f), "color": col, "finish": fin, "role": "prop"})
        out = COLL / "renders" / f"bathroom-{v}{a.suffix}.jpg"
        width = max(meta["bbox"][0], meta["bbox"][2] * 1.1) / 1000
        scene = {"parts": parts, "out": str(out), "samples": a.samples, "res": a.res, "style": a.style,
                 "dist": max(0.66, width * 3.1), "tiles": dmeta.get("photo", {}).get("tiles", "#EFEBE4")}
        sf = TMP / f"{v}-bath.json"
        sf.write_text(json.dumps(scene))
        script = str(HERE / "render_bathroom_scene.py")
        cmd = [py, script, str(sf)] if py else ["blender", "-b", "--factory-startup", "-P", script, "--", str(sf)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0 or not out.exists():
            print("FAIL", v, (r.stdout + r.stderr)[-2500:])
        else:
            print("ok  ", out.relative_to(COLL.parent))


if __name__ == "__main__":
    main()
