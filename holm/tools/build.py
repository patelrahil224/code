#!/usr/bin/env python3
"""Export every HOLM part, print side down, to stl/ and 3mf/, and write the
cut, print and buy lists of all pieces to furniture/<piece>.md and lists.json.

usage: build.py [--parts] [--lists]      (default: both)"""
import json
import sys
from pathlib import Path
import numpy as np
import trimesh

HOME = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HOME / "lib"))
import furniture as F        # noqa: E402
import parts as P            # noqa: E402

DENS = 1.27                  # g/cm3 PETG


def shell_mass(m, wall=2.1, infill=0.25):
    """Rough filament mass: 5 walls of 0.42 mm plus sparse infill."""
    v, a = m.volume() / 1000, m.surface_area() / 100
    solid = min(v, a * wall / 10 * 0.92)
    return DENS * (solid + (v - solid) * infill)


def export():
    info = {}
    for p in P.catalogue():
        m = p.printable()
        g = m.to_mesh()
        t = trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)
        t.export(HOME / "stl" / f"{p.name.lower()}.stl")
        t.export(HOME / "3mf" / f"{p.name.lower()}.3mf")
        b = m.bounding_box()
        info[p.name] = dict(size=[round(b[i + 3] - b[i], 1) for i in range(3)], grams=round(shell_mass(m)),
                            volume_cm3=round(m.volume() / 1000, 1), doc=" ".join((DOCS.get(p.name) or "").split()))
    (HOME / "stl" / "parts.json").write_text(json.dumps(info, indent=1))
    print(len(info), "parts exported")
    return info


DOCS = {}
for fn in ("key_long key_short knot link perch perch_xl anchor splice leg crown saddle runner hook cup cap foot pad corner pull bin_ tee elbow brace "
           "flange swivel box_l box_t bookend panel hinge latch collar twin cord tray lamp castor saw_guide fit_test").split():
    f = getattr(P, fn)
    DOCS[f().name] = (f.__doc__ or "").split("\n\n")[0]


def lists(info):
    out = {}
    for key, fn in F.ALL.items():
        b = fn()
        rods, boards = b.cut_list()
        prints = b.print_list()
        bars = b.stock(2000) or []
        grams = sum(info[n]["grams"] * c for n, c in prints.items())
        bb = np.array([i.solid.bounding_box() for i in b.items])
        size = np.round(bb[:, 3:].max(0) - bb[:, :3].min(0)).astype(int).tolist()
        d = dict(title=b.title, note=b.note, size=size, rods={str(k): v for k, v in sorted(rods.items(), reverse=True)},
                 boards=[dict(name=k[0], size=k[1:4], shape=k[4], n=v) for k, v in boards.items()],
                 prints=prints, grams=round(grams), screws=b.screws, hardware=dict(b.extra_hw), bars_2m=bars)
        out[key] = d
        L = [f"# {b.title}", "", f"![{b.title}](../renders/{key}.jpg)", "",
             f"{b.note[:1].upper()}{b.note[1:]}." if b.note else "", "",
             f"**Size** {size[0]} × {size[1]} × {size[2]} mm (W × D × H) · **filament** about {int(round(grams, -1))} g · function `{fn.__name__}()` in [`lib/furniture.py`](../lib/furniture.py)", "",
             "## Buy and cut", ""]
        if rods:
            L += ["| Round rod Ø 28 mm | Pieces |", "|---|---|"] + [f"| {k} mm | {v} |" for k, v in sorted(rods.items(), reverse=True)]
            L += ["", "Cutting plan for 2 m rods (3 mm saw kerf): " + "; ".join(f"**{i + 1}:** " + " + ".join(map(str, x)) for i, x in enumerate(bars)) + ".", ""]
        if boards:
            L += ["| Board | Size (mm) | Pieces |", "|---|---|---|"]
            for (n, a, c, t, sh), v in boards.items():
                L.append(f"| {n} | {'Ø ' + format(a, 'g') if sh == 'round' else format(a, 'g') + ' × ' + format(c, 'g')} × {t:g} | {v} |")
            L.append("")
        L += ["## Print", "", "| Part | Pieces |", "|---|---|"] + [f"| [{n}](../stl/{n.lower()}.stl) | {c} |" for n, c in prints.items()]
        hw = ([f"{b.screws} × wood screw 4 × 16 mm countersunk"] if b.screws else []) + [f"{v} × {k}" for k, v in b.extra_hw.items()]
        L += ["", "## Fasteners", "", "\n".join(f"- {h}" for h in hw) if hw else "None.", ""]
        (HOME / "furniture" / f"{key}.md").write_text("\n".join(L))
        print(f"{b.title:24s} {size}  {sum(rods.values())} rods in {len(bars)} bars of 2 m, {sum(prints.values())} prints, {grams:.0f} g, {b.screws} screws {dict(b.extra_hw)}")
    (HOME / "furniture" / "lists.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    for d in ("stl", "3mf", "furniture"):
        (HOME / d).mkdir(exist_ok=True)
    info = export() if not a or "--parts" in a else json.loads((HOME / "stl" / "parts.json").read_text())
    if not a or "--lists" in a:
        lists(info)
