#!/usr/bin/env python3
"""Generate per-design README.md files, gallery thumbnails and the README
gallery block from design.json + docs/DESIGN_BRIEFS.md + render.png."""
import json
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BRIEFS = (ROOT / "docs/DESIGN_BRIEFS.md").read_text()
GAL = ROOT / "gallery"
GAL.mkdir(exist_ok=True)


def brief_for(num: str) -> str:
    m = re.search(rf"^## {num} · .*?$(.*?)(?=^## |\Z)", BRIEFS, re.S | re.M)
    return m.group(1).strip() if m else ""


def part_rows(meta):
    rows = ["| Part | Role | Colour | Suggested filament | AMS |", "|---|---|---|---|---|"]
    for p in meta["parts"]:
        sw = f"![{p['color']}](https://placehold.co/14x14/{p['color'].lstrip('#')}/{p['color'].lstrip('#')}.png) `{p['color']}`"
        role = p["role"] if p["role"] != "hand" else f"{p['kind']} hand ({p.get('length', '?')} mm)"
        if p["role"] == "foot":
            role = f"stand-off foot ×{p.get('count', 1)}"
        rows.append(f"| `stl/{p['name']}.stl` | {role} | {sw} | {p.get('filament', 'any PLA')} | {p.get('ams', '—')} |")
    return "\n".join(rows)


def print_rows(meta):
    return "\n".join(f"| {k.replace('_', ' ')} | {v} |" for k, v in meta["print"].items())


cards = []
for d in sorted(p for p in (ROOT / "designs").iterdir() if (p / "design.json").exists()):
    meta = json.loads((d / "design.json").read_text())
    num = meta["id"]
    if (d / "render.png").exists():
        im = Image.open(d / "render.png").convert("RGB")
        im.resize((420, 420), Image.LANCZOS).save(GAL / f"{d.name}.jpg", quality=86)
    body = f"""# {num} · {meta['name']}

*{meta['frame']}.*

![{meta['name']} render](render.png)

| Up close | In a room |
|---|---|
| ![{meta['name']} close-up](detail.jpg) | ![{meta['name']} in a room](room.jpg) |

## Concept
{brief_for(num)}

**Methods used:** {' · '.join(meta['methods'])}

## Parts
Outline ≈ {meta['size_mm'][0]} × {meta['size_mm'][1]} mm · face datum (clamp surface) at z = {meta['face_z']} mm.

{part_rows(meta)}

`{d.name}.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
{print_rows(meta)}

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py {num}`.
"""
    (d / "README.md").write_text(body)
    cards.append((d.name, num, meta["name"], meta["frame"]))

# README gallery block (4 per row)
rows = []
for i in range(0, len(cards), 4):
    chunk = cards[i:i + 4]
    rows.append("| " + " | ".join(f"[![{n}](gallery/{dn}.jpg)](designs/{dn}/README.md)" for dn, _, n, _ in chunk) + " |")
    if i == 0:
        rows.append("|" + "---|" * len(chunk))
    rows.append("| " + " | ".join(f"**{num} · {n}**<br><sub>{f}</sub>" for _, num, n, f in chunk) + " |")
block = "\n".join(rows)
readme = ROOT / "README.md"
if readme.exists():
    s = readme.read_text()
    s = re.sub(r"<!-- GALLERY -->.*<!-- /GALLERY -->", f"<!-- GALLERY -->\n{block}\n<!-- /GALLERY -->", s, flags=re.S)
    readme.write_text(s)
print(f"{len(cards)} design READMEs, gallery thumbnails written")
