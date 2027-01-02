#!/usr/bin/env python3
"""FLUX build pipeline.

For every design folder designs/flux/NN-name (with meta.json):
  1. runs its generator (meta "generator"), which writes data.scad,
  2. exports every part to stl/<part>.stl (OpenSCAD -> CSG -> Manifold),
  3. runs tools/flux/check.py rules,
  4. writes one 3MF per plate (parts as one multi-part object),
  5. renders a hero shot, a close-up and a room shot (tools/studio.py).

usage:
  build.py                 everything
  build.py 01 07           selected designs
  build.py --check         checks only (no export, no render)
  build.py --no-render     export + check
  build.py --render-only   render existing STLs
  build.py --samples 128
exit 1 if any export or check fails.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import fastscad  # noqa: E402
from check import check_design, run as run_checks  # noqa: E402
from lib import DESIGNS, ROOT  # noqa: E402
from studio_run import run_scene  # noqa: E402


def export(d: Path, meta: dict) -> bool:
    gen = meta.get("generator")
    if gen:
        r = subprocess.run([sys.executable, str(ROOT / gen)], capture_output=True, text=True)
        if r.returncode:
            print(f"[{d.name}] generator failed:\n{r.stderr[-2000:]}")
            return False
        meta = json.loads((d / "meta.json").read_text())         # tile and part lists may have changed
    scad = d / "art.scad"
    (d / "stl").mkdir(exist_ok=True)

    def one(p):
        try:
            fastscad.render(scad, d / "stl" / f"{p['name']}.stl", p.get("defines", [f'PART="{p["name"]}"']))
            return p["name"], "ok"
        except Exception as e:  # noqa: BLE001
            return p["name"], f"FAIL {e}"

    with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
        res = list(ex.map(one, meta["parts"]))
    ok = True
    for name, st in res:
        if st != "ok":
            print(f"[{d.name}] {name}: {st}")
            ok = False
    return ok


def write_3mf(path: Path, objects: list[tuple[str, trimesh.Trimesh, str]]):
    """Core-spec 3MF: one mesh object per colour part, grouped as components of one object."""
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">',
           '<resources>', '<basematerials id="1">']
    for name, _, col in objects:
        xml.append(f'<base name="{name}" displaycolor="{col.upper()}FF"/>')
    xml.append('</basematerials>')
    for i, (name, m, _) in enumerate(objects):
        oid = i + 2
        xml.append(f'<object id="{oid}" name="{name}" type="model" pid="1" pindex="{i}"><mesh><vertices>')
        xml += [f'<vertex x="{v[0]:.4f}" y="{v[1]:.4f}" z="{v[2]:.4f}"/>' for v in m.vertices]
        xml.append('</vertices><triangles>')
        xml += [f'<triangle v1="{f[0]}" v2="{f[1]}" v3="{f[2]}"/>' for f in m.faces]
        xml.append('</triangles></mesh></object>')
    gid = len(objects) + 2
    allv = np.vstack([m.vertices for _, m, _ in objects])
    cx, cy = (allv[:, 0].min() + allv[:, 0].max()) / 2, (allv[:, 1].min() + allv[:, 1].max()) / 2
    xml.append(f'<object id="{gid}" name="{path.stem}" type="model"><components>')
    xml += [f'<component objectid="{i + 2}"/>' for i in range(len(objects))]
    xml.append('</components></object></resources>')
    xml.append(f'<build><item objectid="{gid}" transform="1 0 0 0 1 0 0 0 1 {128 - cx:.4f} {128 - cy:.4f} 0"/></build></model>')
    def put(z, name, data):  # fixed timestamp: rebuilds are byte-identical
        z.writestr(zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        put(z, "[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        put(z, "_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        put(z, "3D/3dmodel.model", "\n".join(xml))


def export_3mf(d: Path, meta: dict):
    many = len(meta["plates"]) > 3          # XL: one file per tile, in 3mf/
    out_dir = d / "3mf" if many else d
    out_dir.mkdir(exist_ok=True)
    for old in list(d.glob("*.3mf")) + list((d / "3mf").glob("*.3mf")):
        old.unlink()
    for plate in meta["plates"]:
        objs = []
        for p in meta["parts"]:
            if p["plate"] == plate:
                m = trimesh.load(d / "stl" / f"{p['name']}.stl", force="mesh")
                objs.append((p["name"], m, p["color"]))
        suffix = "" if len(meta["plates"]) == 1 else f"-{plate}"
        write_3mf(out_dir / f"{d.name}{suffix}.3mf", objs)


def render(d: Path, meta: dict, samples: int, kinds=("hero", "detail", "room"), scale=1.0) -> bool:
    """render.png (hero), detail.jpg / XL detail.png (on a seam crossing), room.jpg; tools/studio.py."""
    parts, x0, y0, x1, y1 = [], 1e9, 1e9, -1e9, -1e9
    for p in meta["parts"]:
        if meta["plates"][p["plate"]].get("hardware"):
            continue
        pl = meta["plates"][p["plate"]].get("place", [0, 0, 0])
        f = d / "stl" / f"{p['name']}.stl"
        b = trimesh.load(f, force="mesh").bounds
        x0, y0 = min(x0, b[0][0] + pl[0]), min(y0, b[0][1] + pl[1])
        x1, y1 = max(x1, b[1][0] + pl[0]), max(y1, b[1][1] + pl[1])
        parts.append({"file": str(f), "color": p["color"], "finish": p.get("finish", "matte"), "loc": pl})
    st = meta.get("studio", {})
    px = lambda *v: [int(q * scale) for q in v]  # noqa: E731
    shots, halves = [], []
    with tempfile.TemporaryDirectory() as tmp:
        if "hero" in kinds and meta.get("views"):      # two-faced piece: one half picture per side
            for i, yaw in enumerate(meta["views"]):
                halves.append(Path(tmp) / f"view{i}.png")
                shots.append({"kind": "hero", "yaw": yaw, "fill": 0.84, "out": str(halves[-1]), "res": px(600, 1200), "samples": samples})
        elif "hero" in kinds:
            shots.append({"kind": "hero", "out": str(d / "render.png"), "res": px(1200, 1200), "samples": samples,
                          "fill": 0.78, **st.get("hero", {})})
        seam = meta.get("xl", {}).get("detail")        # do the tiles read as one piece?
        if "detail" in kinds:
            s = {"kind": "detail", "out": str(d / "detail.jpg"), "res": px(1200, 1200), "samples": samples}
            if seam:
                s.update(out=str(d / "detail.png"), yaw=-24, pitch=-20, fstop=11, span=min(0.9, seam[2] / 500),
                         at=[(seam[0] - (x0 + x1) / 2) / (x1 - x0), (seam[1] - (y0 + y1) / 2) / (y1 - y0)])
            shots.append({**s, **st.get("detail", {})})
        if "room" in kinds:
            wide = (x1 - x0) > 420 and (x1 - x0) > 1.25 * (y1 - y0)
            shots.append({"kind": "room", "out": str(d / "room.jpg"), "res": px(1500, 1200) if wide else px(1200, 1500),
                          "samples": samples, **st.get("room", {})})
        scene = {"parts": parts, "shots": shots, "wall": meta.get("wall", "#d8d4cc"), "standoff": 0,
                 "seed": int(meta["id"]), "decor": st.get("decor", int(meta["id"]) % 4),
                 **{k: v for k, v in st.items() if k in ("light", "furniture", "props")}}
        if not run_scene(scene):
            return False
        if halves:
            from PIL import Image
            ims = [Image.open(h).convert("RGB") for h in halves]
            w, h = ims[0].size
            canvas = Image.new("RGB", (2 * w, h), "white")
            for i, im in enumerate(ims):
                canvas.paste(im, (i * w, 0))
            canvas.save(d / "render.png")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("only", nargs="*")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--no-render", action="store_true")
    ap.add_argument("--render-only", action="store_true")
    ap.add_argument("--samples", type=int, default=96)
    ap.add_argument("--shots", default="hero,detail,room", help="which images to render")
    ap.add_argument("--scale", type=float, default=1.0, help="image size factor for quick previews")
    a = ap.parse_args()
    if a.check:
        sys.exit(run_checks(a.only))
    dirs = sorted(p for p in DESIGNS.iterdir() if (p / "meta.json").exists())
    if a.only:
        dirs = [p for p in dirs if any(p.name.startswith(o) for o in a.only)]
    failed = False
    for d in dirs:
        meta = json.loads((d / "meta.json").read_text())
        if not a.render_only:
            if not export(d, meta):
                failed = True
                continue
            meta = json.loads((d / "meta.json").read_text())     # the generator may have rewritten it
        probs = check_design(d, meta)
        for pr in probs:
            print(pr)
        failed |= bool(probs)
        if not a.render_only and not probs:
            export_3mf(d, meta)
        if not a.no_render:
            failed |= not render(d, meta, a.samples, a.shots.split(","), a.scale)
        print(f"[{d.name}] {'FAIL (' + str(len(probs)) + ' problems)' if probs else 'all checks pass'}"
              f"{'' if a.no_render else ', rendered'}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
