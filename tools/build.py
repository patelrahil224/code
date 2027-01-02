#!/usr/bin/env python3
"""Build pipeline for the clock collection.

For every design folder (designs/NN_slug) this:
  1. exports each part in design.json to stl/<part>.stl via OpenSCAD,
  2. checks the meshes (watertight, fits the bed, hand length, sweep clearance),
  3. writes a multi-object <slug>.3mf for Bambu Studio / OrcaSlicer,
  4. renders a hero shot, a close-up and a room shot with Blender
     (render.png, detail.jpg, room.jpg; tools/studio.py).

Usage:
  python3 tools/build.py                 # everything
  python3 tools/build.py 01 07           # selected designs (by number prefix)
  python3 tools/build.py --no-render     # skip Blender
  python3 tools/build.py --render-only   # reuse existing STLs
  python3 tools/build.py --check         # checks only (watertight, bed, sweep, overlaps)
"""
import argparse
import json
import math
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fastscad  # noqa: E402
from studio_run import run_scene  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DESIGNS = ROOT / "designs"
BED = 256.0
TIME = (10, 9, 30)  # classic product-shot time


def openscad_part(scad: Path, part: str, out: Path) -> tuple[str, str]:
    """OpenSCAD flattens the design to CSG; Manifold evaluates it (fastscad)."""
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        fastscad.render(scad, out, [f'PART="{part}"'])
    except Exception as e:  # noqa: BLE001
        return part, f"FAIL {e}"
    return part, "ok"


def hand_angles():
    h, m, s = TIME
    return {
        "hour": (h % 12 + m / 60 + s / 3600) * 30.0,
        "minute": (m + s / 60) * 6.0,
        "second": s * 6.0,
    }


def check_design(d: Path, meta: dict) -> list[str]:
    problems = []
    face_z = meta["face_z"]
    sweep_r = 0.0
    for p in meta["parts"]:
        if p.get("role") == "hand" and p["kind"] == "minute":
            sweep_r = p.get("length", 0) + 4
    for p in meta["parts"]:
        f = d / "stl" / f"{p['name']}.stl"
        if not f.exists():
            problems.append(f"{p['name']}: missing STL")
            continue
        m = trimesh.load(f, force="mesh")
        ext = m.bounds[1] - m.bounds[0]
        if not m.is_watertight:
            problems.append(f"{p['name']}: not watertight")
        # one-piece parts must really be one piece (loose islands would fall off the bed)
        if p.get("role") == "hand" or p.get("one_piece"):
            n = len(m.split(only_watertight=False))
            if n != 1:
                problems.append(f"{p['name']}: {n} loose pieces, expected one")
        if ext[0] > BED or ext[1] > BED:
            problems.append(f"{p['name']}: {ext[0]:.0f}x{ext[1]:.0f} exceeds bed")
        if p.get("role") == "hand" and p["kind"] == "minute" and ext[1] > 140:
            problems.append(f"minute hand {ext[1]:.0f} mm long (limit ~120 + tail)")
        if p.get("role") == "body" and sweep_r > 0 and not p.get("above_hands"):
            v = m.vertices
            r = np.hypot(v[:, 0], v[:, 1])
            inside = v[(r < sweep_r) & (r > 6)]
            if len(inside) and inside[:, 2].max() > face_z + 2.05:
                problems.append(
                    f"{p['name']}: relief {inside[:, 2].max() - face_z:.1f} mm above "
                    f"datum inside hand sweep (r<{sweep_r:.0f})")
    # colour bodies must be disjoint, or the slicer cannot assign AMS slots
    bodies = [p["name"] for p in meta["parts"] if p.get("role") == "body"]
    solids = {}
    for b in bodies:
        f = d / "stl" / f"{b}.stl"
        if f.exists():
            t = trimesh.load(f, force="mesh")
            solids[b] = fastscad.mf.Manifold(fastscad.mf.Mesh(
                vert_properties=np.asarray(t.vertices, dtype=np.float32),
                tri_verts=np.asarray(t.faces, dtype=np.uint32)))
    names = list(solids)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            v = (solids[a] ^ solids[b]).volume()
            if v > 0.5:
                problems.append(f"{a} and {b} overlap by {v:.1f} mm³")
    return problems


def export_3mf(d: Path, meta: dict):
    scene = trimesh.Scene()
    x = 0.0
    for p in meta["parts"]:
        f = d / "stl" / f"{p['name']}.stl"
        m = trimesh.load(f, force="mesh")
        if p.get("role") in ("hand", "foot"):
            # lay out loose parts beside the dial
            m.apply_translation([-m.bounds[0][0] + x + 140, -m.bounds[0][1] - 120, 0])
            x += (m.bounds[1][0] - m.bounds[0][0]) + 6
        scene.add_geometry(m, node_name=p["name"], geom_name=p["name"])
    out = d / f"{d.name}.3mf"
    scene.export(out)


SHOTS = {"hero": ("render.png", [1200, 1200]), "detail": ("detail.jpg", [1200, 1200]), "room": ("room.jpg", [1200, 1500])}


def render(d: Path, meta: dict, samples: int, kinds=tuple(SHOTS), scale=1.0):
    """Hero, close-up and room shot of the assembled clock at 10:09:30 (tools/studio.py)."""
    ang = hand_angles()
    stack = meta.get("hand_z", {"hour": 3.5, "minute": 6.0, "second": 8.5})
    parts = []
    for p in meta["parts"]:
        if p.get("role") == "foot":
            continue
        e = {"file": str(d / "stl" / f"{p['name']}.stl"), "color": p["color"], "finish": p.get("finish", "matte")}
        if p.get("role") == "hand":
            e.update(rot=ang[p["kind"]], loc=[0, 0, meta["face_z"] + stack[p["kind"]]])
        parts.append(e)
    st = meta.get("studio", {})
    shots = [{"kind": k, "out": str(d / SHOTS[k][0]), "res": [int(x * scale) for x in SHOTS[k][1]],
              "samples": samples, **st.get(k, {})} for k in kinds]
    scene = {"parts": parts, "shots": shots, "wall": meta.get("wall", "#d9d6cf"), "standoff": meta.get("standoff", 18),
             "seed": int(meta["id"]), "decor": st.get("decor", int(meta["id"]) % 4),
             **{k: v for k, v in st.items() if k in ("light", "furniture", "props")}}
    return run_scene(scene)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("only", nargs="*")
    ap.add_argument("--no-render", action="store_true")
    ap.add_argument("--render-only", action="store_true")
    ap.add_argument("--samples", type=int, default=96)
    ap.add_argument("--shots", default="hero,detail,room", help="which images to render")
    ap.add_argument("--check", action="store_true", help="only run the design checks")
    a = ap.parse_args()
    if a.check:
        a.render_only = a.no_render = True

    dirs = sorted(p for p in DESIGNS.iterdir() if (p / "design.json").exists())
    if a.only:
        dirs = [p for p in dirs if any(p.name.startswith(o) for o in a.only)]
    failed = False
    for d in dirs:
        meta = json.loads((d / "design.json").read_text())
        scad = d / "clock.scad"
        if not a.render_only:
            with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
                res = list(ex.map(lambda p: openscad_part(scad, p["name"], d / "stl" / f"{p['name']}.stl"),
                                  meta["parts"]))
            for part, status in res:
                if status != "ok":
                    print(f"[{d.name}] {part}: {status}")
                    failed = True
        probs = check_design(d, meta)
        for pr in probs:
            print(f"[{d.name}] CHECK: {pr}")
        failed |= bool(probs)
        if not a.render_only:
            export_3mf(d, meta)
        if not a.no_render:
            ok = render(d, meta, a.samples, a.shots.split(","))
            failed |= not ok
        print(f"[{d.name}] done{' with problems' if probs else ''}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
