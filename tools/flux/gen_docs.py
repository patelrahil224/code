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


def design_readme(d: Path, meta: dict) -> str:
    rows, plates = [], meta["plates"]
    for p in meta["parts"]:
        m = trimesh.load(d / "stl" / f"{p['name']}.stl", force="mesh")
        e = m.bounds[1] - m.bounds[0]
        rows.append(f"| `stl/{p['name']}.stl` | {p['plate']} | AMS {p.get('ams', '–')} | "
                    f"`{p['color']}` | "
                    f"{p['filament']} | {e[0]:.0f} × {e[1]:.0f} × {e[2]:.1f} | {m.volume / 1000:.1f} |")
    threemf = sorted(x.name for x in d.glob("*.3mf"))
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
    return f"""# {meta['id']} · {meta['name']}

![{meta['name']}](render.png)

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

## Assembly and hanging
{chr(10).join(hang)}
- Screw: Ø4 mm pan/round head (head ≤ Ø{C['SCREW_HEAD_D']:g} × {C['SCREW_HEAD_H']:g} mm) with a wall plug. Leave the underside of the head **{C['SCREW_GAP']:g} mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down {C['KH_TRAVEL']:g} mm**. The back sits flat on the wall.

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
