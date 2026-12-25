#!/usr/bin/env python3
"""Build the MAGSTAND collection.

For every design (magstand/designs/NN_slug/stand.scad + meta.json):
  1. read the interface the SCAD file echoes (LIB, HEAD, CABLE, BALLAST),
  2. export every part in the assembled pose to stl/<part>.stl
     (OpenSCAD flattens to CSG, Manifold evaluates it: tools/fastscad.py),
  3. rotate each part into its print pose (meta.json "print_rotate", the
     same convention as OpenSCAD rotate([x, y, z])), drop it on z = 0 and
     write print/<part>.stl,
  4. write one 3MF per print plate (<slug>-<plate>.3mf) for Bambu Studio,
  5. write stl/iface.json with the echo values and per-part stats.
It also builds the calibration parts (fit test, magnet insert, pin).

usage: python3 magstand/tools/build.py [--only eclipse cairn calibration]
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

import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
COLL = HERE.parent
sys.path.insert(0, str(COLL.parent / "tools"))
import fastscad  # noqa: E402

PETG = 1.27e-3     # g / mm^3
SHELL = 1.4        # mm: 4 walls x 0.42 at the sides, 5 x 0.2 top/bottom


def designs():
    for d in sorted((COLL / "designs").iterdir()):
        if (d / "meta.json").exists():
            yield d, json.loads((d / "meta.json").read_text())


def read_echo(scad: Path, defs=()) -> dict:
    with tempfile.TemporaryDirectory() as td:
        out = Path(td, "x.echo")
        cmd = ["openscad", "-o", str(out)]
        for x in defs:
            cmd += ["-D", x]
        r = subprocess.run(cmd + [str(scad)], capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(r.stderr[-1500:])
        text = out.read_text()
    res = {}
    for m in re.finditer(r"ECHO: (\w+) = (.*)", text):
        v = m.group(2).replace("true", "True").replace("false", "False").replace("undef", "None")
        res[m.group(1)] = ast.literal_eval(v)
    return res


LIB_KEYS = ["puck15_d", "puck15_t", "puck25_d", "puck25_t", "pocket_d", "pocket_depth",
            "rib_id", "boss_r", "boss_h", "flange_r", "head_t", "cable_d", "r_sweep",
            "phone_t", "cam_r", "cam_depth", "desk_clr", "phone_g", "puck_g",
            "recline_min", "recline_max", "min_tip", "tap_n", "pin_x", "pin_d"]


def rot_matrix(rx, ry, rz):
    """OpenSCAD rotate([rx, ry, rz]) = Rz * Ry * Rx (degrees)."""
    R = trimesh.transformations.rotation_matrix
    return R(np.radians(rz), [0, 0, 1]) @ R(np.radians(ry), [0, 1, 0]) @ R(np.radians(rx), [1, 0, 0])


def print_pose(m: trimesh.Trimesh, rot):
    """Rotate into the print pose, centre on x/y, drop onto z = 0. Returns
    the mesh and the shift applied after the rotation (bridge boxes in
    meta.json are given in the rotated frame, before this shift)."""
    p = m.copy()
    p.apply_transform(rot_matrix(*rot))
    lo, hi = p.bounds
    shift = [-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]]
    p.apply_translation(shift)
    return p, [float(s) for s in shift]


def mass_g(m: trimesh.Trimesh, infill: float) -> float:
    v = float(m.volume)
    shell = min(v, float(m.area) * SHELL)
    return PETG * (shell + infill * (v - shell))


PLATE = 236.0   # usable plate, mm (256 bed minus margins)
GAP = 8.0


def export_plates(d: Path, meta: dict, prints: dict):
    """One 3MF per colour group. Parts are shelf-packed onto 236 x 236 mm
    plates; when a group does not fit one plate it gets -2, -3 ... files."""
    groups = {}
    for p in meta["parts"]:
        groups.setdefault(p.get("plate", p["name"]), []).extend([p] * p.get("qty", 1))
    out = []
    for group, parts in groups.items():
        items = sorted(parts, key=lambda p: -(prints[p["name"]].extents[1]))
        plates, cur, x, y, row_h = [], [], 0.0, 0.0, 0.0
        for p in items:
            w, h = prints[p["name"]].extents[:2]
            if x + w > PLATE:
                x, y, row_h = 0.0, y + row_h + GAP, 0.0
            if y + h > PLATE and cur:
                plates.append(cur)
                cur, x, y, row_h = [], 0.0, 0.0, 0.0
            cur.append((p, x, y))
            x += w + GAP
            row_h = max(row_h, h)
        plates.append(cur)
        for k, pl in enumerate(plates):
            sc = trimesh.Scene()
            for i, (p, x, y) in enumerate(pl):
                m = prints[p["name"]].copy()
                lo = m.bounds[0]
                m.apply_translation([x - lo[0], y - lo[1], 0])
                sc.add_geometry(m, node_name=f"{p['name']}_{i + 1}")
            f = d / f"{meta['slug']}-{group}{'' if k == 0 else f'-{k + 1}'}.3mf"
            sc.export(f)
            out.append(f.name)
    return out


def build_design(d: Path, meta: dict) -> list[str]:
    scad = d / "stand.scad"
    echo = read_echo(scad, ['PART="none"'])
    (d / "stl").mkdir(exist_ok=True)
    (d / "print").mkdir(exist_ok=True)
    for old in list((d / "stl").glob("*.stl")) + list((d / "print").glob("*.stl")) + list(d.glob("*.3mf")):
        old.unlink()
    lines, prints, stats = [], {}, {}

    def one(p):
        m = fastscad.render(scad, d / "stl" / f"{p['name']}.stl", [f'PART="{p["name"]}"'])
        return p, m

    with ThreadPoolExecutor(4) as ex:
        results = list(ex.map(one, meta["parts"]))
    for p, m in results:
        pm, shift = print_pose(m, p.get("print_rotate", [0, 0, 0]))
        pm.export(d / "print" / f"{p['name']}.stl")
        prints[p["name"]] = pm
        ext = (pm.bounds[1] - pm.bounds[0]).round(1).tolist()
        g = mass_g(m, p.get("infill", 15) / 100)
        stats[p["name"]] = {"print_bbox": ext, "volume_cm3": round(float(m.volume) / 1000, 2),
                            "mass_g": round(g, 1), "watertight": bool(m.is_watertight),
                            "print_shift": shift}
        lines.append(f"ok   {meta['slug']:12s} {p['name']:14s} {ext[0]:6.1f} x {ext[1]:6.1f} x {ext[2]:6.1f} mm"
                     f"  {g:6.1f} g x{p.get('qty', 1)}")
    plates = export_plates(d, meta, prints)
    iface = {"lib": dict(zip(LIB_KEYS, echo["LIB"])), "head": echo["HEAD"],
             "cable": echo.get("CABLE", []), "ballast": echo.get("BALLAST", []),
             "parts": stats, "plates": plates}
    (d / "stl" / "iface.json").write_text(json.dumps(iface, indent=1))
    return lines


def build_calibration() -> list[str]:
    lib_user = COLL / "calibration" / "calibration.scad"
    out = []
    for part in ("fit_test", "magnet_insert", "pin"):
        f = COLL / "calibration" / f"{part.replace('_', '-')}.stl"
        m = fastscad.render(lib_user, f, [f'PART="{part}"'])
        m.export(f.with_suffix(".3mf"))
        e = (m.bounds[1] - m.bounds[0]).round(1).tolist()
        out.append(f"ok   calibration  {part:14s} {e[0]:6.1f} x {e[1]:6.1f} x {e[2]:6.1f} mm  watertight={m.is_watertight}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    lines, fail = [], False
    if not a.only or "calibration" in a.only:
        try:
            lines += build_calibration()
        except Exception as e:  # noqa: BLE001
            lines.append(f"FAIL calibration: {e}")
            fail = True
    for d, meta in designs():
        if a.only and meta["slug"] not in a.only:
            continue
        try:
            lines += build_design(d, meta)
        except Exception as e:  # noqa: BLE001
            lines.append(f"FAIL {meta['slug']}: {e}")
            fail = True
    print("\n".join(lines))
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
