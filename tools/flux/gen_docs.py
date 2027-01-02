#!/usr/bin/env python3
"""Write designs/flux/NN-name/README.md for every design and the gallery table in
designs/flux/README.md (between <!-- GALLERY --> markers), from meta.json, the
design briefs and the STL measurements. Print time / filament are NOT invented:
they appear only if meta.json carries slicer figures ("slicer": {...})."""
import json
import re
import sys
from pathlib import Path

import trimesh
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import C, DESIGNS, ROOT  # noqa: E402

BRIEFS = (ROOT / "docs" / "DESIGN_BRIEFS-flux.md").read_text()


def brief(name):
    m = re.search(rf"## \d\d · {re.escape(name)}\n(.*?)(?=\n## |\n---)", BRIEFS, re.S)
    return m.group(1).strip() if m else ""


def thumb(d: Path, out: Path):
    im = Image.open(d / "render.png").convert("RGB")
    im.resize((480, 480), Image.LANCZOS).save(out, quality=88)


def tile_map(d: Path, meta: dict) -> str:
    """tiles.png: numbered tiles, dowels, bowtie keys and keyholes (back view is mirrored: this is the FRONT)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from check import cs_to_shapely, parts_of, to_mf
    fig, ax = plt.subplots(figsize=(10, 10 * meta["size_mm"][1] / meta["size_mm"][0] + 0.6))
    for k, pm in meta["plates"].items():
        if pm.get("hardware"):
            continue
        m = to_mf(trimesh.load(d / "stl" / f"{k}_c0.stl", force="mesh"))
        g = cs_to_shapely(m.slice(C["XL_BASE_T"] - 0.5))
        for poly in parts_of(g):
            x, y = poly.exterior.xy
            ax.fill(x, y, fc="#ece8df", ec="#555", lw=0.8)
        c = g.representative_point()
        ax.text(c.x, c.y, k, ha="center", va="center", fontsize=9, color="#333", weight="bold")
    xl = meta["xl"]
    for x, y, a, *_ in xl["dowels"]:
        ax.plot([x - 11 * np.cos(np.radians(a)), x + 11 * np.cos(np.radians(a))],
                [y - 11 * np.sin(np.radians(a)), y + 11 * np.sin(np.radians(a))], color="#2b6cb0", lw=2)
    for x, y, a, *_ in xl["bowties"]:
        ax.plot(x, y, marker=(4, 0, a + 45), ms=9, color="#c05621")
    for k, pm in meta["plates"].items():
        for x, y in pm.get("keyholes", []):
            ax.plot(x, y + C["KH_TRAVEL"], "o", ms=8, mfc="none", mec="#c53030", mew=2)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(f"{meta['name']}: {xl['tiles']} tiles (front view) — blue: dowel pins, orange: bowtie keys, "
                 f"red: screws", fontsize=9)
    fig.tight_layout()
    fig.savefig(d / "tiles.png", dpi=110)
    plt.close(fig)
    return "tiles.png"


def xl_section(d: Path, meta: dict) -> str:
    xl = meta["xl"]
    w, h = meta["size_mm"]
    x0 = -w / 2
    y_top = h / 2
    screws = sorted((x + C["KH_TRAVEL"] * 0, y + C["KH_TRAVEL"]) for pm in meta["plates"].values() for x, y in pm.get("keyholes", []))
    rows = "\n".join(f"| {i + 1} | {x - x0:.0f} | {y_top - y:.0f} |" for i, (x, y) in enumerate(screws))
    level = "all on one level line" if xl.get("keyholes_level", True) else "**at different heights** (shaped piece): mark each one"
    vol = est = 0.0
    for p in meta["parts"]:
        if p.get("hardware"):
            continue
        t = trimesh.load(d / "stl" / f"{p['name']}.stl", force="mesh")
        shell = min(t.volume, t.area * C["SHELL_T"] / 2)
        vol += t.volume
        est += shell + (t.volume - shell) * C["INFILL"]
    kg = lambda v: v / 1e6 * C["PLA_DENSITY"]  # noqa: E731
    n_screws = sum(len(pm.get("keyholes", [])) for pm in meta["plates"].values())
    n_pins = sum(p.get("count", 0) for p in meta["parts"] if p["name"] == "pins")
    n_keys = sum(p.get("count", 0) for p in meta["parts"] if p["name"] == "keys")
    return f"""## Tiles and assembly
![tile map](tiles.png)

{xl['tiles']} tiles, {xl['seam_length_mm']} mm of seams, **{n_pins} pins** and **{n_keys} bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/{d.name}-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **{kg(est):.1f} kg** printed (shell + {C['INFILL']:.0%} infill model; {kg(vol):.1f} kg if printed solid) on
{n_screws} screws = {kg(est) / n_screws:.2f} kg per screw.

Screws measured from the piece's **top-left corner** (x right, y down), {level}:

| Screw | x mm | y mm |
|---|---|---|
{rows}

Use plugs rated (in your wall material) for at least 4 kg each; leave each head 2.4 mm off the wall
(the shim from `calibration/keyhole_test.scad`), put the round holes over the heads, slide the piece down 8 mm.
"""


def design_readme(d: Path, meta: dict) -> str:
    rows, plates = [], meta["plates"]
    for p in meta["parts"]:
        if meta.get("xl") and not p.get("hardware") and len(rows) >= 8:
            continue                       # XL: list the first tiles only; the map shows the rest
        m = trimesh.load(d / "stl" / f"{p['name']}.stl", force="mesh")
        e = m.bounds[1] - m.bounds[0]
        rows.append(f"| `stl/{p['name']}.stl` | {p['plate']} | AMS {p.get('ams', '–')} | "
                    f"`{p['color']}` | "
                    f"{p['filament']} | {e[0]:.0f} × {e[1]:.0f} × {e[2]:.1f} | {m.volume / 1000:.1f} |")
    threemf = sorted(x.name for x in d.glob("*.3mf")) or [f"3mf/ ({len(list((d / '3mf').glob('*.3mf')))} files)"]
    if meta.get("xl"):
        tile_map(d, meta)
    hang = []
    for k, pm in plates.items():
        if pm.get("keyholes"):
            px, py = pm.get("place", [0, 0, 0])[:2]
            seats = ", ".join(f"({x + px:g}, {y + C['KH_TRAVEL'] + py:g})" for x, y in pm["keyholes"])
            hang.append(f"- **{k}**: screw(s) at {seats} mm (wall coordinates, origin = centre of the piece)")
    pr = meta["print"]
    prs = "\n".join(f"| {k.replace('_', ' ')} | {v} |" for k, v in pr.items())
    slicer = meta.get("slicer")
    sl = ("\n".join(f"- {k}: {v}" for k, v in slicer.items()) if slicer
          else "Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.")
    w, h = meta["size_mm"]
    hang_txt = "" if meta.get("xl") else (
        f"""- Screw: Ø4 mm pan/round head (head ≤ Ø{C['SCREW_HEAD_D']:g} × {C['SCREW_HEAD_H']:g} mm) with a wall plug. Leave the underside of the head **{C['SCREW_GAP']:g} mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down {C['KH_TRAVEL']:g} mm**. The back sits flat on the wall.""")
    return f"""# {meta['id']} · {meta['name']}

![{meta['name']}](render.png)

| {'On a seam crossing' if 'xl' in meta else 'Up close'} | In a room |
|---|---|
| ![{meta['name']} close-up]({'detail.png' if 'xl' in meta else 'detail.jpg'}) | ![{meta['name']} in a room](room.jpg) |

**{meta['frame']}.** One-second read: *"{meta['read']}"*. {w:g} × {h:g} mm on the wall.

## Concept
{brief(meta['name'])}

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

3MF (one multi-part object per plate, colours pre-assigned): {', '.join(f'`{x}`' for x in threemf)}

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
{prs}

**Print time / filament:** {sl}

{xl_section(d, meta) if meta.get("xl") else "## Assembly and hanging" + chr(10) + chr(10).join(hang)}
{hang_txt}

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
{"Generative data comes from `" + meta['generator'] + "` (seeded): change its constants and run `python3 tools/flux/build.py " + meta['id'] + "`." if meta.get('generator') else "No generator: the whole design is the `.scad` file."}
"""


def main():
    gal = ROOT / "gallery" / "flux"
    gal.mkdir(parents=True, exist_ok=True)
    dirs = sorted(d for d in DESIGNS.iterdir() if (d / "meta.json").exists())
    cells = []
    for d in dirs:
        meta = json.loads((d / "meta.json").read_text())
        (d / "README.md").write_text(design_readme(d, meta))
        thumb(d, gal / f"{d.name}.jpg")
        cells.append((d.name, meta))
    lines = []
    for i in range(0, len(cells), 5):
        row = cells[i:i + 5]
        lines.append("| " + " | ".join(f"[![{m['name']}](../../gallery/flux/{n}.jpg)]({n}/README.md)" for n, m in row) + " |")
        if i == 0:
            lines.append("|" + "---|" * len(row))
        lines.append("| " + " | ".join(f"**{m['id']} · {m['name']}**<br><sub>{m['frame']}</sub>" for n, m in row) + " |")
    readme = DESIGNS / "README.md"
    txt = readme.read_text()
    txt = re.sub(r"<!-- GALLERY -->.*<!-- /GALLERY -->", "<!-- GALLERY -->\n" + "\n".join(lines) + "\n<!-- /GALLERY -->", txt, flags=re.S)
    readme.write_text(txt)
    print(f"wrote {len(dirs)} design READMEs + gallery")


if __name__ == "__main__":
    main()
