#!/usr/bin/env python3
"""Studio renders of every brushstand variant, with stand-in props
(charger, brush, toothpaste, floss, interdentals) placed from the
interface the SCAD file echoed. Props are generic shapes, not products.

usage: python3 brushstand/tools/render.py [variant ...] [--samples 48]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import trimesh
from shapely.geometry import Polygon

HERE = Path(__file__).resolve().parent
COLL = HERE.parent
TMP = COLL.parent / "build_tmp" / "brushstand"
sys.path.insert(0, str(HERE))
from check import stations, superellipse  # noqa: E402

WHITE = "#EEEDEA"
ACCENTS = ["#2F6CA8", "#C4577A"]


def cyl(r0, r1, h, z, x=0.0, y=0.0, n=64):
    """Frustum from radius r0 at z to r1 at z + h."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    bot = np.c_[r0 * np.cos(t), r0 * np.sin(t), np.zeros(n)]
    top = np.c_[r1 * np.cos(t), r1 * np.sin(t), np.full(n, h)]
    return trimesh.convex.convex_hull(np.vstack([bot, top])).apply_translation([x, y, z])


def hull(*pts):
    return trimesh.convex.convex_hull(np.vstack(pts))


def ring_pts(cx, cy, z, rx, ry, n=48):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.c_[cx + rx * np.cos(t), cy + ry * np.sin(t), np.full(n, z)]


def props(meta, brand):
    """Return list of (mesh, colour, finish)."""
    f = meta["iface"]
    out = []
    for i, (x, y0, ang) in enumerate(stations(meta, f)):
        acc = ACCENTS[i % 2]
        # charger: superellipse body, softened top
        p = Polygon(superellipse(f["cw"], f["cd"], f["n"]))
        body = trimesh.creation.extrude_polygon(p.buffer(-2), f["ch"] - 3)
        top = trimesh.creation.extrude_polygon(p.buffer(-5), 3).apply_translation([0, 0, f["ch"] - 3])
        base = trimesh.creation.extrude_polygon(p, f["ch"] - 5)
        ch = trimesh.util.concatenate([body, top, base])
        ch.apply_transform(trimesh.transformations.rotation_matrix(np.radians(ang), [0, 0, 1]))
        ch.apply_translation([x, y0, 0])
        out.append((ch, "#F4F4F2", "satin"))
        y = y0
        s = f["seat"]
        r = f["handle_d"] / 2
        if brand == "oralb":
            handle = hull(ring_pts(x, y, s + 2, r - 1, r - 1), ring_pts(x, y, s + 8, r, r),
                          ring_pts(x, y, s + 120, r - 1.5, r - 2.0), ring_pts(x, y, s + 140, r - 4, r - 4.5))
            neck = hull(ring_pts(x, y - 2, s + 138, 6, 5), ring_pts(x, y - 4, s + 195, 3.2, 3))
            head = cyl(7.5, 7.5, 6, 0).apply_transform(
                trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0])).apply_translation([x, y - 6, s + 192])
            bristle = cyl(6.5, 6.0, 9, 0).apply_transform(
                trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0])).apply_translation([x, y - 9, s + 192])
        else:
            handle = hull(ring_pts(x, y, s + 2, r - 2, r - 4), ring_pts(x, y, s + 10, r, r - 3),
                          ring_pts(x, y, s + 125, r - 2, r - 5), ring_pts(x, y, s + 145, r - 6, r - 8))
            neck = hull(ring_pts(x, y - 1, s + 143, 5.5, 4.5), ring_pts(x, y - 3, s + 205, 3.2, 2.6))
            head = hull(ring_pts(x, y - 5, s + 188, 5.5, 2.5), ring_pts(x, y - 5, s + 212, 5.5, 2.5))
            bristle = hull(ring_pts(x, y - 9, s + 189, 4.8, 3), ring_pts(x, y - 9, s + 211, 4.8, 3))
        button = hull(ring_pts(x, y - r + 1.2, s + 95, 4.5, 0.6), ring_pts(x, y - r + 0.4, s + 95, 4.5, 0.6),
                      ring_pts(x, y - r + 0.4, s + 103, 4.5, 0.6), ring_pts(x, y - r + 1.2, s + 103, 4.5, 0.6))
        out += [(handle, WHITE, "gloss"), (neck, WHITE, "gloss"), (head, WHITE, "gloss"),
                (bristle, acc, "matte"), (button, acc, "satin")]
    for name, bx, by, w, d, floor, h, *a in meta["bays"]:
        items = []
        if name == "toothpaste":
            off = -8 if w >= 50 else 0
            cap = cyl(13, 13, 14, floor, bx + off, by)
            tube = hull(ring_pts(bx + off, by, floor + 14, 15, 12), ring_pts(bx + off, by, floor + 60, 17, 13),
                        ring_pts(bx + off, by, floor + 150, 22, 1.2))
            items = [(cap, "#2D5E8C", "satin"), (tube, "#F2EFE8", "satin")]
        elif name == "floss":
            fb = trimesh.creation.box([44, 15, 48]).apply_translation([bx - (4 if w >= 50 else 0), by, floor + 24])
            fl = trimesh.creation.box([44.4, 15.4, 10]).apply_translation([bx - (4 if w >= 50 else 0), by, floor + 45])
            items = [(fb, "#EDEFF0", "satin"), (fl, "#4FA3A5", "satin")]
        elif name == "interdental":
            rng = np.random.default_rng(7)
            step = min(9.0, (w - 8) / 4)
            for k, col in enumerate(["#E3B23C", "#4F9D69", "#C4577A", "#2F6CA8"]):
                px, py = bx - 1.5 * step + k * step, by + rng.uniform(-2, 2)
                tilt = trimesh.transformations.rotation_matrix(rng.uniform(-0.08, 0.08), [1, 0.3, 0])
                stick = cyl(1.8, 1.4, 62, 0).apply_transform(tilt).apply_translation([px, py, floor])
                capm = cyl(2.6, 2.6, 14, 0).apply_transform(tilt).apply_translation([px, py, floor + 50])
                items += [(stick, "#F2F2F2", "satin"), (capm, col, "gloss")]
        if a:
            rz = trimesh.transformations.rotation_matrix(np.radians(a[0]), [0, 0, 1], [bx, by, 0])
            for it in items:
                it[0].apply_transform(rz)
        out += items
    return out


def body_parts(stl: Path, meta, dmeta, finish):
    """The printed body as render parts; split by height when the design
    changes filament there (meta split_z)."""
    base = {"file": str(stl), "color": dmeta["colour"]["hex"], "finish": finish,
            "texture": dmeta.get("texture"), "role": "stand"}
    z = meta.get("split_z")
    if not z:
        return [base]
    import manifold3d as mf
    m = trimesh.load(stl, force="mesh")
    man = mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32),
                              tri_verts=np.asarray(m.faces, np.uint32)))
    up, low = man.split_by_plane((0, 0, 1), z)
    out = []
    for tag, part, spec in (("low", low, dmeta["colour"]), ("up", up, dmeta["split_colour"])):
        g = part.to_mesh()
        f = TMP / f"{stl.stem}-{tag}.stl"
        trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False).export(f)
        out.append(dict(base, file=str(f), color=spec["hex"],
                        finish=spec.get("finish", finish)))
    return out


def render(stl: Path, samples: int, out: Path, view="front"):
    meta = json.loads(stl.with_suffix(".iface.json").read_text())
    dmeta = json.loads((stl.parent.parent / "meta.json").read_text())
    brand = meta["iface"]["brand"]
    TMP.mkdir(parents=True, exist_ok=True)
    parts = body_parts(stl, meta, dmeta, "matte")
    for acc in dmeta.get("accents", []):
        parts.append({"file": str(stl.parent / "accent" / f"{stl.stem}-{acc['part']}.stl"),
                      "color": acc["colour"]["hex"], "finish": acc.get("finish", "gloss")})
    pr = props(meta, brand)
    if view == "empty":   # stand + chargers only
        pr = [x for x in pr if x[1] == "#F4F4F2"]
    for i, (m, col, fin) in enumerate(pr):
        f = TMP / f"{stl.stem}-{view}-prop{i}.stl"
        m.export(f)
        parts.append({"file": str(f), "color": col, "finish": fin})
    scene = {"parts": parts, "samples": samples, "out": str(out), "view": view,
             "bbox": meta["bbox"], "res": 1200}
    sf = TMP / f"{stl.stem}-{view}.json"
    sf.write_text(json.dumps(scene))
    r = subprocess.run(["blender", "-b", "--factory-startup", "-P", str(HERE / "render_blender.py"), "--", str(sf)],
                       capture_output=True, text=True)
    if r.returncode != 0 or not out.exists():
        raise RuntimeError(r.stdout[-1500:] + r.stderr[-1500:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("only", nargs="*")
    ap.add_argument("--samples", type=int, default=48)
    a = ap.parse_args()
    (COLL / "renders").mkdir(exist_ok=True)
    for stl in sorted(COLL.glob("designs/*/stl/*.stl")):
        if a.only and stl.stem not in a.only:
            continue
        for view, suffix in (("front", ""), ("empty", "-empty")):
            out = COLL / "renders" / f"{stl.stem}{suffix}.png"
            try:
                render(stl, a.samples, out, view)
                print("ok  ", out.relative_to(COLL.parent))
            except Exception as e:  # noqa: BLE001
                print("FAIL", stl.stem, view, e)


if __name__ == "__main__":
    main()
