#!/usr/bin/env python3
"""Plan your own piece: any size, straight to a shopping and printing list.

  python3 holm/plan.py shelf w=800 h=1900 levels=5
  python3 holm/plan.py desk w=1400 d=700 h=720
  python3 holm/plan.py drawers n=4
  python3 holm/plan.py                        lists all pieces and their sizes

Add  --glb my.glb  for a 3D file to look at (Blender or any viewer).
Every plan is checked for collisions before it is printed."""
import inspect
import json
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
sys.path.insert(0, str(HOME / "lib"))
import furniture as F        # noqa: E402


def value(v):
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    return float(v) if "." in v else int(v)


def glb(b, path):
    import numpy as np
    import trimesh
    col = {"rod": [214, 178, 133, 255], "board": [224, 197, 160, 255], "part": [47, 79, 68, 255], "key": [242, 84, 45, 255]}
    sc = trimesh.Scene()
    for n, i in enumerate(b.items):
        g = i.solid.to_mesh()
        m = trimesh.Trimesh(np.array(g.vert_properties)[:, :3] / 1000, np.array(g.tri_verts), process=False)
        m.visual.face_colors = col["key" if getattr(i, "accent", False) else i.kind]
        sc.add_geometry(m, node_name=f"{i.name}-{n}")
    sc.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))
    sc.export(path)


def main():
    a = sys.argv[1:]
    if not a or a[0] not in F.ALL:
        print(__doc__, "\nPieces:")
        for n, f in F.ALL.items():
            print(f"  {n:13s} {' '.join(f'{k}={p.default}' for k, p in inspect.signature(f).parameters.items())}")
        return 0 if not a else 2
    out = a[a.index("--glb") + 1] if "--glb" in a else None
    kw = dict((k, value(v)) for k, v in (x.split("=") for x in a[1:] if "=" in x))
    b = F.ALL[a[0]](**kw)
    hits = b.clashes()
    rods, boards = b.cut_list()
    info = json.loads((HOME / "stl" / "parts.json").read_text())
    print(f"\n{b.title}  {kw or 'standard size'}\n")
    for k, v in sorted(rods.items(), reverse=True):
        print(f"  rod 28 mm     {v:3d} x {k} mm")
    bars = b.stock(2000)
    print(f"  = {len(bars)} rods of 2 m: " + " | ".join("+".join(map(str, x)) for x in bars) if bars else "  a rod is longer than 2 m: use SPLICE or 2.4 m stock")
    for (n, w, d, t, sh), v in boards.items():
        print(f"  {n:13s} {v:3d} x {'round ' if sh == 'round' else ''}{w:g} x {d:g} x {t:g} mm")
    p = b.print_list()
    print("\n  print: " + ", ".join(f"{c} {n}" for n, c in p.items()))
    print(f"  filament: {sum(info[n]['grams'] * c for n, c in p.items()):.0f} g")
    print(f"  screws 4 x 16: {b.screws}" + "".join(f"\n  {k}: {v}" for k, v in b.extra_hw.items()))
    print("\n  fits together, no collisions" if not hits else "\n  DOES NOT FIT: " + "; ".join(f"{x} hits {y}" for _, x, y, *_ in hits[:5]))
    if out:
        glb(b, out)
        print("  wrote", out)
    return bool(hits)


if __name__ == "__main__":
    sys.exit(main())
