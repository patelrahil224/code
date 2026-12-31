#!/usr/bin/env python3
"""Pictures of BINVENT on a stand-in bin rim (needs Blender)."""
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import trimesh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build import echoes, param  # noqa: E402

BLENDER = HERE.parent / "brushstand" / "tools" / "render_blender.py"
GREEN, AMBER, GREY, LID = "#2F6B4F", "#E8A33D", "#4A4E52", "#7A5A3A"
T = trimesh.transformations


def box(lo, hi):
    return trimesh.creation.box(bounds=[lo, hi])


def union(*boxes):
    return trimesh.boolean.union(boxes, engine="manifold")


def shot(name, parts, **cam):
    with tempfile.TemporaryDirectory() as td:
        js = []
        zmin = min(m.bounds[0][2] for m, _ in parts)
        for i, (m, c) in enumerate(parts):
            m = m.copy().apply_translation([0, 0, -zmin])
            m.export(f"{td}/{i}.stl")
            js.append({"file": f"{td}/{i}.stl", "color": c, "finish": "satin"})
        out = HERE / "renders" / f"{name}.png"
        out.parent.mkdir(exist_ok=True)
        sc = {"parts": js, "samples": 40, "out": str(out), "res": 1000, **cam}
        Path(td, "s.json").write_text(json.dumps(sc))
        r = subprocess.run(["blender", "-b", "--factory-startup", "-P", str(BLENDER), "--", f"{td}/s.json"],
                           capture_output=True, text=True)
        if r.returncode or not out.exists():
            raise SystemExit(r.stdout[-1500:] + r.stderr[-1500:])
        print("ok", out)


def fitted(gap, rim):
    e, W, L, H = echoes(), param("W"), param("SCREW_L"), param("HEAD_H")
    body = trimesh.load(HERE / "stl/body.stl")
    body.apply_transform(T.translation_matrix([0, W / 2, 0]) @ T.rotation_matrix(T.np.pi / 2, [1, 0, 0]))
    h = trimesh.load(HERE / "stl/height.stl")
    c = trimesh.load(HERE / "stl/clamp.stl")
    h.apply_transform(T.translation_matrix([e["HX"], 0, gap]) @ T.rotation_matrix(T.np.pi, [1, 0, 0]))
    c.apply_transform(T.translation_matrix([rim + L + H, 0, e["CZ"]]) @ T.rotation_matrix(-T.np.pi / 2, [0, 1, 0]))
    return [(body, GREEN), (h, AMBER), (c, AMBER)]


def bin_rim(rim, wall=4, y0=-14, y1=90):
    """Hollow flanged rim: flat top, turned-down lip, wall below."""
    return [(union(box([0, y0, -4], [rim, y1, 0]), box([0, y0, -36], [4, y1, 0]),
                   box([rim - wall, y0, -105], [rim, y1, 0])), GREY)]


SHOTS = {
    "on-the-bin": lambda: (fitted(50, 38) + bin_rim(38) + [
        (union(box([-12, -14, 50], [130, 90, 54]), box([-12, -14, 20], [-8, 90, 54])), LID)],
        dict(az=-25, el=14, dist_k=2.4)),
    "low-and-high": lambda: ([(m.copy().apply_translation([dx, 0, 0]), c)
                              for g, dx in ((echoes()["GAP_MIN"], 0), (echoes()["GAP_MAX"], 150))
                              for m, c in fitted(g, 38) + bin_rim(38, y1=14)], dict(az=0, el=12, dist_k=2.3)),
}

if __name__ == "__main__":
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(lambda k: (lambda p, cam: shot(k, p, **cam))(*SHOTS[k]()), SHOTS))
