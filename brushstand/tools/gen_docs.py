#!/usr/bin/env python3
"""Write brushstand/designs/NN_name/README.md from meta.json and the build
outputs, so sizes in the docs always match the files."""
import json
from pathlib import Path

COLL = Path(__file__).resolve().parent.parent
BRAND = {"oralb": "Oral-B / Braun 3757", "sonicare": "Philips Sonicare HX6100"}
BRIEF = {
    "minimal": ("A soft PETG plinth that the charger drops into, and a spine that rises into a sloped, "
                "open-front collar. The collar steadies the brush at mid-handle, and the brush lifts "
                "out with a short lift and tilt. Nothing else: the charger becomes the exhibit."),
    "organizer": ("The charger station(s) plus a block of three bays that step up from front to back: "
                  "floss (34 mm walls, with a finger notch), interdental brushes (48 mm) and toothpaste "
                  "standing cap-down (76 mm). Each bay has a 4 mm drain hole. One brush sits to the "
                  "left of the block; two brushes flank it."),
}


def main():
    for d in sorted((COLL / "designs").iterdir()):
        mf = d / "meta.json"
        if not mf.exists():
            continue
        meta = json.loads(mf.read_text())
        rows = []
        for f in sorted((d / "stl").glob("*.iface.json")):
            m = json.loads(f.read_text())
            stem = f.name.replace(".iface.json", "")
            b, n = stem.split("-")[1:]
            x, y, z = m["bbox"]
            rows.append(f"| `{stem}.stl` / `.3mf` | {BRAND[b]} | {n} | {x:.0f} × {y:.0f} × {z:.0f} | "
                        f"{m['volume_cm3']:.0f} cm³ |")
        p = meta["process"]
        s = meta["slug"]
        md = f"""# {d.name[:2]} · {meta['title']}: {meta['frame'].lower()}

![{meta['title']}](../../renders/{s}-oralb-2-empty.png)

{BRIEF[s]}

*One-second read:* "{meta['one_second_read']}"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/{s}-oralb-1.png) | ![](../../renders/{s}-sonicare-2.png) |

## Parts

All variants are one body in one colour: **{meta['material']}**, rendered in {meta['colour']['name']} `{meta['colour']['hex']}`.

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
{chr(10).join(rows)}

\\*Mesh volume, not filament use. Slice the file to get real filament use and print time (no slicer was run here).

## Process settings

| Setting | Value |
|---|---|
| Layer height | {p['layer_height']} mm |
| Walls | {p['walls']} |
| Top / bottom layers | {p['top_bottom_layers']} |
| Infill | {p['infill']} |
| Supports | {p['supports']} |
| Orientation | {p['orientation']} |
| Brim | {p['brim']} |
| Plate | textured PEI (glue stick on smooth PEI, as a release agent for PETG) |

## Assembly

1. Print `brushstand/calibration/fit-test-<brand>.stl` first (about 10 min). The charger should drop in with a little play. If it doesn't, measure your charger and edit `charger()` in `brushstand/lib/brushstand.scad`, then rebuild.
2. Print the stand.
3. Lay the cable into the channel under the back rim, then drop the charger into the pocket. The charger stands on the counter; the stand only surrounds it.
4. Set the brush on the charger. To take it out, lift it about 15 mm and tilt it forward out of the collar.

## Rebuild

```
openscad -D 'BRAND="sonicare"' -D BRUSHES=2 -o out.stl brushstand/designs/{d.name}/stand.scad
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
"""
        (d / "README.md").write_text(md)
        print(d / "README.md")


if __name__ == "__main__":
    main()
