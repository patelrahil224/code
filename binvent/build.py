#!/usr/bin/env python3
"""Build BINVENT (STL + 3MF) and check it. usage: python3 build.py"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh
from shapely import Point, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
import fastscad  # noqa: E402

SCAD = HERE / "binvent.scad"
BED = 256
fails = []


def check(name, ok, info=""):
    print(f"{'ok  ' if ok else 'FAIL'} {name} {info}")
    if not ok:
        fails.append(name)


def man(tm):
    return mf.Manifold(mf.Mesh(np.asarray(tm.vertices, np.float32), np.asarray(tm.faces, np.uint32)))


def mf_section(solid, z):
    return unary_union([Polygon(p) for p in solid.slice(float(z)).to_polygons()])


def ledge(below, above):
    """Farthest any point of the upper layer reaches past the lower one."""
    d = above.difference(below)
    pts = [p for g in getattr(d, "geoms", [d]) if not g.is_empty for p in g.exterior.coords]
    return max((below.distance(Point(p)) for p in pts), default=0)


def build():
    (HERE / "stl").mkdir(exist_ok=True)
    out = {}
    for p in ("body", "height", "clamp", "plate", "gauge"):
        f = HERE / "stl" / f"{p}.stl"
        fastscad.render(SCAD, f, [f'PART="{p}"'])
        out[p] = trimesh.load(f)
    scene = trimesh.Scene()                      # 3MF: three separate objects
    names = ["clamp body", "height screw", "clamp screw"]
    for n, part in zip(names, sorted(out["plate"].split(), key=lambda m: -m.extents[0])):
        scene.add_geometry(part, node_name=n, geom_name=n)
    scene.export(HERE / "stl" / "binvent.3mf")
    (HERE / "stl" / "plate.stl").unlink()        # the 3MF replaces it
    return out


def echoes():
    with tempfile.TemporaryDirectory() as td:
        f = Path(td, "x.echo")
        subprocess.run(["openscad", "-o", str(f), str(SCAD)], check=True, capture_output=True)
        return {k: float(v) for k, v in re.findall(r"ECHO: (\w+) = (-?[\d.]+)", f.read_text())}


def param(name):
    return float(re.search(rf"^{name}\s*=\s*([\d.]+)", SCAD.read_text(), re.M).group(1))


def main():
    m, e = build(), echoes()
    L, HEAD, W, RIM_MAX = param("SCREW_L"), param("HEAD_H"), param("W"), param("RIM_MAX")
    for n, t in m.items():
        check(f"{n}: closed, on the bed, fits {BED} mm", t.is_watertight and abs(t.bounds[0][2]) < 1e-3
              and max(t.extents) < BED, f"{t.extents.round(1)} {t.volume / 1000:.0f} cm3")

    body = man(m["body"]).rotate([90, 0, 0]).translate([0, W / 2, 0])
    hs, cs = man(m["height"]), man(m["clamp"])

    def height(gap, a):
        return hs.rotate([0, 0, a]).rotate([180, 0, 0]).translate([e["HX"], 0, gap])

    def clamp(rim, a):
        return cs.rotate([0, 0, a]).rotate([0, -90, 0]).translate([rim + L + HEAD, 0, e["CZ"]])

    def free(pose):
        """Best turn angle: smallest overlap with the body."""
        return min(((body ^ pose(a)).volume(), a) for a in range(0, 360, 12))

    gaps = np.linspace(e["GAP_MIN"], e["GAP_MAX"], 5)
    rims = np.linspace(e["RIM_MIN"], RIM_MAX, 5)
    hv = [free(lambda a, g=g: height(g, a)) for g in gaps]
    cv = [free(lambda a, r=r: clamp(r, a)) for r in rims]
    check("height screw turns freely", max(v for v, _ in hv) < 0.01, f"gap {gaps[0]:.0f}-{gaps[-1]:.0f} mm")
    check("clamp screw turns freely", max(v for v, _ in cv) < 0.01, f"rim {rims[0]:.0f}-{RIM_MAX:.0f} mm")

    # Pushed 1.5 mm without turning, the threads must bite (they carry the load).
    a = hv[-1][1]
    v = (body ^ height(gaps[-1] - 1.5, a)).volume()
    check("height screw carries load at full height", v > 20, f"{v:.0f} mm3 bite")
    a = cv[2][1]
    v = (body ^ clamp(rims[2] + 1.5, a)).volume()
    check("clamp screw carries load", v > 20, f"{v:.0f} mm3 bite")

    v = max((height(g, 0) ^ clamp(r, 0)).volume() for g in gaps for r in rims)
    check("the two screws never touch", v == 0)

    # The bin: a rim r wide (edges broken by 1 mm) whose outer lip hangs down by
    # `lip`, and a 4 mm wall below its inner edge. EN 840-1 checks the front
    # receiver at 33 mm depth, so lips around and beyond that are tried.
    def bin_(r, lip):
        w = max(r, 4)
        return (mf.Manifold.cube([w, 200, lip - 1]).translate([0, -100, -lip])
                + mf.Manifold.cube([w - 2, 200, 1]).translate([1, -100, -1])
                + mf.Manifold.cube([4, 200, 190]).translate([w - 4, -100, -200]))
    widths, lips = (4, 10, 20, 30, 36, 40, 45, RIM_MAX), (10, 25, 33, 40, 60)
    v = max((bin_(r, d) ^ (body + height(e["GAP_MIN"], 0) + clamp(r, 0))).volume() for r in widths for d in lips)
    check("jaws fit in width and depth", v < 0.01, f"rims 4-{RIM_MAX:.0f} mm wide, lips 10-60 mm deep")
    v = max((bin_(r, 60).translate([0, 0, -d]) ^ body).volume() for r in widths for d in range(0, 90, 6))
    check("jaws slide on from above", v < 0.01, "clamp screw backed out")
    tip_top = e["CZ"] + param("C_MAJ")
    check("outer jaw reaches past the comb depth", param("OUTER_L") > 33, f"{param('OUTER_L'):.0f} mm > 33 mm")
    check("clamp screw presses the wall below the comb depth", tip_top < -33, f"from {-tip_top:.0f} mm down")

    # Overhang as the nozzle sees it: how far each 0.2 mm layer sticks out over the last.
    lay = 0.2
    for n, scr in (("height", hs), ("clamp", cs)):
        secs = [mf_section(scr, z) for z in np.arange(0.1, m[n].extents[2] - 0.1, lay)]
        ang = np.degrees(np.arctan(max(ledge(a, b) for a, b in zip(secs, secs[1:])) / lay))
        check(f"{n} screw prints without supports", ang <= 50, f"max overhang {ang:.0f} deg")

    # Rough strength: 100 N (10 kg) pressed on the lid, thin rim (worst lever).
    M = 100 * e["HX"]
    s = M / (W * param("BRIDGE") ** 2 / 6)
    check("bridge bending under 10 kg", s < 15, f"{s:.0f} MPa, PETG yields around 45")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
