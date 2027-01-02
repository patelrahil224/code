#!/usr/bin/env python3
"""Renders of the universal ring: the same print holding three different
chargers, and a top view with the fingers bent by each of them."""
import json
import subprocess
import sys
from pathlib import Path

import trimesh

HERE = Path(__file__).resolve().parent
COLL = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(COLL / "tools"))
import universal as U  # noqa: E402
from render import TMP, props, studio_run  # noqa: E402

# (label, width, depth, n, charger height, brush seat, brand style)
SHOW = [("Oral-B pin", 46.7, 59.9, 2.6, 34, 34, "oralb"),
        ("Sonicare pin", 52, 52, 2.0, 46, 40, "sonicare"),
        ("flat puck", 58, 58, 2.0, 22, 22, "oralb")]
STEP = 108.0


def scene(name, brushes, **cam):
    TMP.mkdir(parents=True, exist_ok=True)
    parts = []
    for i, (label, w, d, n, ch, seat, style) in enumerate(SHOW):
        x = (i - 1) * STEP
        bends = [U.loads(w, d, n, a, sg)[0] for a, sg in U.FINGERS]
        f = TMP / f"universal-{name}-{i}.stl"
        U.to_mesh(U.stand(1, [bends])).apply_translation([x, 0, 0]).export(f)
        parts.append({"file": str(f), "color": "#E6DCCB", "finish": "satin", "role": "stand"})
        meta = {"iface": {"cw": w, "cd": d, "n": n, "ch": ch, "seat": seat, "handle_d": 31},
                "brushes": [[x, 0, 0]], "bays": []}
        for k, (m, col, fin) in enumerate(props(meta, style)):
            if not brushes and col != "#F4F4F2":
                continue
            g = TMP / f"universal-{name}-{i}-{k}.stl"
            m.export(g)
            parts.append({"file": str(g), "color": col if col != "#F4F4F2" else "#BFC6CC", "finish": fin})
    if not brushes:      # an empty ring at rest, on the far left
        f = TMP / f"universal-{name}-rest.stl"
        U.to_mesh(U.stand(1)).apply_translation([-2 * STEP, 0, 0]).export(f)
        parts.append({"file": str(f), "color": "#E6DCCB", "finish": "satin", "role": "stand"})
    out = COLL / "renders" / f"universal-{name}.png"
    sf = TMP / f"universal-{name}.json"
    sf.write_text(json.dumps({"parts": parts, "samples": 24, "out": str(out), "res": [1600, 1200], "plinth": False,
                              "backdrop": "#8FA39A", **cam}))
    cmd = [x if x != studio_run.STUDIO else str(COLL / "tools/render_blender.py") for x in studio_run.studio_cmd()]
    r = subprocess.run([*cmd, str(sf)], capture_output=True, text=True)
    if r.returncode or not out.exists():
        raise SystemExit(r.stdout[-1500:] + r.stderr[-1500:])
    print("ok", out.relative_to(COLL.parent))


if __name__ == "__main__":
    scene("in-use", True, az=-22, el=24)
    scene("top", False, az=0, el=88, res=[1600, 760])
