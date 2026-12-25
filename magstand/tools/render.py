#!/usr/bin/env python3
"""Studio renders of every MAGSTAND design.

Views: "phone" (portrait phone on the magnet), "landscape", "empty" (puck
and cable only). The phone and puck are generic stand-ins built from the
interface (a rounded slab and a disc), not product models.

usage: python3 magstand/tools/render.py [slug ...] [--samples 64] [--views phone empty]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import trimesh
from shapely.geometry import box as sbox

HERE = Path(__file__).resolve().parent
COLL = HERE.parent
TMP = COLL.parent / "build_tmp" / "magstand"
sys.path.insert(0, str(HERE))
from check import head_matrix  # noqa: E402

PHONE_H, PHONE_W, PHONE_T = 163.0 + 4.2, 77.6 + 4.2, 8.25 + 2.1 + 0.8


def slab(w, h, t, r):
    p = sbox(-w / 2 + r, -h / 2 + r, w / 2 - r, h / 2 - r).buffer(r, resolution=16)
    return trimesh.creation.extrude_polygon(p, t)


def props(iface, view):
    L, H = iface["lib"], head_matrix(iface["head"])
    out = []
    proud = L["puck15_t"] - L["pocket_depth"]
    puck = trimesh.creation.cylinder(radius=L["puck15_d"] / 2 - 0.3, height=L["puck15_t"] - 0.6, sections=96)
    puck.apply_translation([0, 0, proud - L["puck15_t"] / 2 - 0.3])
    face = trimesh.creation.cylinder(radius=L["puck15_d"] / 2 - 4, height=0.6, sections=96)
    face.apply_translation([0, 0, proud - 0.3])
    out += [(puck.apply_transform(H), "#C9CBCE", "satin"), (face.apply_transform(H), "#ECECEC", "matte")]
    pts = np.asarray(iface["cable"], float)
    for a, b in zip(pts[:-1], pts[1:]):
        s1 = trimesh.creation.icosphere(2, radius=1.6).apply_translation(a)
        s2 = trimesh.creation.icosphere(2, radius=1.6).apply_translation(b)
        out.append((trimesh.convex.convex_hull(np.vstack([s1.vertices, s2.vertices])), "#F2F2F2", "satin"))
    if view in ("phone", "landscape"):
        rot = 0 if view == "phone" else np.pi / 2
        R = trimesh.transformations.rotation_matrix(rot, [0, 0, 1])
        body = slab(PHONE_W, PHONE_H, PHONE_T, 11).apply_translation([0, 0, proud])
        screen = slab(PHONE_W - 5, PHONE_H - 5, 0.4, 9).apply_translation([0, 0, proud + PHONE_T - 0.2])
        cam = slab(34, 34, 3.5, 8).apply_translation([-PHONE_W / 2 + 21, PHONE_H / 2 - 21, proud - 3.5])
        for m, col, fin in ((body, "#2B2D31", "satin"), (screen, "#0B0C0E", "gloss"), (cam, "#2B2D31", "satin")):
            out.append((m.apply_transform(H @ R), col, fin))
    return out


def render(d: Path, view: str, samples: int, out: Path, res=1200):
    meta = json.loads((d / "meta.json").read_text())
    iface = json.loads((d / "stl" / "iface.json").read_text())
    TMP.mkdir(parents=True, exist_ok=True)
    parts = [{"file": str(d / "stl" / f"{p['name']}.stl"), "color": p["colour"]["hex"], "finish": "matte"}
             for p in meta["parts"] if p.get("assembly", True)]
    lo = np.min([trimesh.load(x["file"]).bounds[0] for x in parts], axis=0)
    hi = np.max([trimesh.load(x["file"]).bounds[1] for x in parts], axis=0)
    for i, (m, col, fin) in enumerate(props(iface, view)):
        f = TMP / f"{meta['slug']}-{view}-prop{i}.stl"
        m.export(f)
        parts.append({"file": str(f), "color": col, "finish": fin})
    cam = meta.get("camera", {})
    scene = {"parts": parts, "samples": samples, "out": str(out), "view": view, "res": res,
             "az": cam.get("az", -30), "el": cam.get("el", 14)}
    sf = TMP / f"{meta['slug']}-{view}.json"
    sf.write_text(json.dumps(scene))
    r = subprocess.run(["blender", "-b", "--factory-startup", "-P", str(HERE / "render_blender.py"), "--", str(sf)],
                       capture_output=True, text=True)
    if r.returncode != 0 or not out.exists():
        raise RuntimeError(r.stdout[-1500:] + r.stderr[-1500:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("only", nargs="*")
    ap.add_argument("--samples", type=int, default=64)
    ap.add_argument("--views", nargs="*", default=["phone", "empty"])
    ap.add_argument("--res", type=int, default=1200)
    a = ap.parse_args()
    (COLL / "renders").mkdir(exist_ok=True)
    for d in sorted((COLL / "designs").iterdir()):
        if not (d / "meta.json").exists():
            continue
        slug = json.loads((d / "meta.json").read_text())["slug"]
        if a.only and slug not in a.only:
            continue
        for view in a.views:
            out = COLL / "renders" / f"{d.name}-{view}.png"
            try:
                render(d, view, a.samples, out, a.res)
                print("ok  ", out.relative_to(COLL.parent))
            except Exception as e:  # noqa: BLE001
                print("FAIL", slug, view, e)


if __name__ == "__main__":
    main()
