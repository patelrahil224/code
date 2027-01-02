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
sys.path.insert(0, str(COLL.parent / "tools"))
import studio_run  # noqa: E402

WHITE = "#F3F1EC"
ACCENTS = ["#2F7FB8", "#E0705C"]


def cyl(r0, r1, h, z, x=0.0, y=0.0, n=64):
    """Frustum from radius r0 at z to r1 at z + h."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    bot = np.c_[r0 * np.cos(t), r0 * np.sin(t), np.zeros(n)]
    top = np.c_[r1 * np.cos(t), r1 * np.sin(t), np.full(n, h)]
    return trimesh.convex.convex_hull(np.vstack([bot, top])).apply_translation([x, y, z])


def hull(*pts):
    return trimesh.convex.convex_hull(np.vstack(pts))


def lofted(stations_, x, y, n=72):
    """Smooth body through elliptical stations [(z, rx, ry), ...], refined by a monotone spline."""
    from scipy.interpolate import PchipInterpolator
    st_ = np.array(stations_, float)
    z = np.linspace(st_[0, 0], st_[-1, 0], max(2, 6 * len(st_)))
    rx, ry = PchipInterpolator(st_[:, 0], st_[:, 1])(z), PchipInterpolator(st_[:, 0], st_[:, 2])(z)
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    v = np.vstack([np.c_[x + a * np.cos(t), y + b * np.sin(t), np.full(n, q)] for q, a, b in zip(z, rx, ry)])
    f = []
    for j in range(len(z) - 1):
        for i in range(n):
            p0, p1 = j * n + i, j * n + (i + 1) % n
            f += [[p0, p1, p1 + n], [p0, p1 + n, p0 + n]]
    c0, c1 = len(v), len(v) + 1
    v = np.vstack([v, [x, y, z[0]], [x, y, z[-1]]])
    top = (len(z) - 1) * n
    for i in range(n):
        f += [[c0, (i + 1) % n, i], [c1, top + i, top + (i + 1) % n]]
    return trimesh.Trimesh(v, f, process=False)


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
        face = lambda m: m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))  # noqa: E731
        if brand == "oralb":
            handle = lofted([(s + 2, r - 1.5, r - 1.5), (s + 6, r - .2, r - .2), (s + 12, r, r), (s + 60, r - .8, r - .9),
                             (s + 118, r - 1.2, r - 1.6), (s + 132, r - 2.6, r - 3.2), (s + 140, r - 5, r - 5.6), (s + 143, r - 8, r - 8.4)], x, y)
            ring = lofted([(s + 143, 6.6, 6.2), (s + 147, 6.4, 6.0)], x, y)
            neck = lofted([(s + 147, 6.2, 5.8), (s + 156, 5.4, 4.8), (s + 175, 3.6, 3.4), (s + 192, 3.1, 3.0)], x, y)
            head = face(cyl(7.6, 7.6, 5, 0)).apply_translation([x, y + .5, s + 194])
            tufts = [(0.0, 0.0)] + [(q * np.cos(t), q * np.sin(t)) for q, k in ((2.6, 7), (5.4, 14)) for t in np.linspace(0, 2 * np.pi, k, endpoint=False)]
            bristle = [face(cyl(1.0, 0.95, 9.5, 0, n=10)).apply_translation([x + u, y - 4.2, s + 194 + v]) for u, v in tufts]
        else:
            handle = lofted([(s + 2, r - 2, r - 3), (s + 8, r - .3, r - 1.4), (s + 16, r, r - 1.2), (s + 70, r - .9, r - 2.2),
                             (s + 122, r - 1.8, r - 3.4), (s + 137, r - 3.6, r - 5.2), (s + 146, r - 6.6, r - 7.8), (s + 149, r - 9, r - 9.6)], x, y)
            ring = lofted([(s + 149, 5.9, 5.3), (s + 152.5, 5.8, 5.2)], x, y)
            neck = lofted([(s + 152.5, 5.6, 5.0), (s + 165, 4.6, 3.9), (s + 184, 3.3, 2.9), (s + 190, 3.4, 2.6)], x, y)
            head = lofted([(s + 188, 3.0, 2.2), (s + 191, 5.2, 2.4), (s + 210, 5.4, 2.4), (s + 214, 3.4, 2.2)], x, y)
            bristle = [face(cyl(.95, .9, 9 + (1.2 if abs(j - 4) > 2 else 0), 0, n=10)).apply_translation([x - 3.6 + 2.4 * i_, y - 2.0, s + 192 + 2.3 * j])
                       for i_ in range(4) for j in range(9)]
        mid = len(bristle) // 2
        # pill-shaped power button in a soft recess, with a small charge light under it
        pill = lambda w_, h_, z_, d_: hull(*[face(cyl(w_, w_, 1.2, 0, n=40)).apply_translation([x, y - r + d_, z_ + k_]).vertices for k_ in (-h_, h_)])  # noqa: E731
        k = 1.5 if brand == "oralb" else 3.0
        button = pill(4.6, 4.0, s + 98, k)
        light = pill(0.9, 2.0, s + 78, k - .1)
        out += [(handle, WHITE, "satin"), (neck, WHITE, "satin"), (head, WHITE, "satin"), (ring, acc, "satin"),
                (trimesh.util.concatenate(bristle[:mid]), "#F7F7F5", "satin"), (trimesh.util.concatenate(bristle[mid:]), acc, "satin"),
                (button, "#D9DADB", "satin"), (light, "#63C08A", "gloss")]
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
                      "color": acc["colour"]["hex"], "finish": acc.get("finish", "gloss"), "role": "stand"})
    pr = props(meta, brand)
    if view == "empty":   # stand + chargers only
        pr = [x for x in pr if x[1] == "#F4F4F2"]
    for i, (m, col, fin) in enumerate(pr):
        f = TMP / f"{stl.stem}-{view}-prop{i}.stl"
        m.export(f)
        parts.append({"file": str(f), "color": col, "finish": fin})
    scene = {"parts": parts, "samples": samples, "out": str(out), "view": view,
             "res": [1000, 1000] if view == "empty" else [960, 1200],
             **dmeta.get("photo", {})}
    sf = TMP / f"{stl.stem}-{view}.json"
    sf.write_text(json.dumps(scene))
    cmd = [x if x != studio_run.STUDIO else str(HERE / "render_blender.py") for x in studio_run.studio_cmd()]
    r = subprocess.run([*cmd, str(sf)], capture_output=True, text=True)
    if r.returncode != 0 or not out.exists():
        raise RuntimeError(r.stdout[-1500:] + r.stderr[-1500:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("only", nargs="*")
    ap.add_argument("--samples", type=int, default=32)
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
