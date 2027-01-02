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
                  "standing cap-down (76 mm). Each bay has a 4 mm drain hole. The block is reeded: half-round staves on the outside "
                  "and shallow grooves on the step faces, so no wall is thinner than 1.4 mm. One brush sits to the "
                  "left of the block; two brushes flank it."),
    "flute": ("The charger disappears into a fluted drum that rises to 2 mm below the charger's own top, "
              "so only the seat shows, ringed by a flush silk-gold inlay (a separate press-fit part). "
              "The drums stand on a low plinth that floats on a shadow gap. No collar: the brush "
              "stands on its charger as intended."),
    "arcade": ("One low monolith holds the charger(s) flush and the bays (floss, interdentals, "
               "toothpaste) sunk into it. Behind it rises one continuous screen of arches, each with an "
               "engraved V-line arch, framing every brush and the toothpaste like niches. A V-line "
               "10 mm below the top splits the block into base and cap stone; the foot floats on a "
               "shadow gap."),
    "torsion": ("Gaudi's double twist: a 12-point star turned both ways at once, so the base breaks into "
                "faceted diamonds that melt into a plain circle rimming the brush. The charger disappears "
                "inside. A gold crown ring sits in the top. Two brushes: a mirrored pair twisting towards "
                "each other on one pedestal."),
    "nautilus": ("One logarithmic spiral wall (3x growth per turn) with flaring growth ribs rises from the "
                 "mouth to a tall centre. The mouth chambers hide the charger(s); the next hold toothpaste, "
                 "floss and interdentals on raised floors. A gold line draws the spiral."),
    "veil": ("A low drum swallows the charger. Two families of straight rods lean opposite ways and cross "
             "into a hyperboloid around the brush, ending in a crown of tiny pointed arches. Gold above "
             "the drum is a single filament change."),
    "organ": ("A facade of touching pipes rises behind everything, tallest over each brush and stepping "
              "down by a constant ratio, each with a raised brass mouth. The charger sits flush in the "
              "plinth; toothpaste, interdentals and floss stand in larger pipes."),
    "solitaire": ("The brush set like a gemstone: an emerald-cut plinth with a hobnail band holds the charger "
                  "flush, and four faceted prongs close in around the handle without touching it. Gold tips."),
    "dissolve": ("A stone block that evaporates as it rises: dimples at the foot grow into open diamonds, "
                 "with a gold liner glowing around each brush. Toothpaste has its own chamber."),
}
LAST_STEP = {
    "minimal": "Set the brush on the charger. To take it out, lift it about 15 mm and tilt it forward out of the collar.",
    "organizer": "Set the brush on the charger. To take it out, lift it about 15 mm and tilt it forward out of the collar.",
    "flute": "Set the brush on the charger. The stand top sits 2 mm below the charger top: if yours differs, edit `charger()` and rebuild.",
    "arcade": "Set the brush on the charger. The stand top sits 2 mm below the charger top: if yours differs, edit `charger()` and rebuild.",
    "organ": "Set the brush on the charger. Lift it straight up, or lift 15 mm and pull it forward.",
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
        for acc in meta.get("accents", []):
            rows.append(f"| `accent/<variant>-{acc['part']}.stl` | all | – | second colour: "
                        f"{acc['material']}, {acc['colour']['name']} `{acc['colour']['hex']}` | |")
        p = meta["process"]
        s = meta["slug"]
        steps = []
        for acc in meta.get("accents", []):
            steps.append(f"Second-colour part `stl/accent/<variant>-{acc['part']}.stl`: {acc.get('note', '')}.")
        if s in ("torsion", "veil"):
            steps.append("Set the charger on the counter with the cable towards the back, and lower the stand "
                         "over it. The cable leaves through the channel at the back.")
        elif s == "nautilus":
            steps.append("Drop the charger into its chamber. The cable leaves through the outer wall beside it.")
        else:
            steps.append("Lay the cable into the channel under the back, then drop the charger into the pocket. "
                         "The charger stands on the counter; the stand only surrounds it.")
        steps.append(LAST_STEP.get(s, "Set the brush on the charger. Lift it straight up to take it out."))
        assembly = "\n".join(f"{i + 3}. {t}" for i, t in enumerate(steps))
        rebuild = (f"python3 brushstand/tools/build.py --only {s}-sonicare-2   # edit designs/{d.name}/stand.py"
                   if (d / "stand.py").exists() else
                   "openscad -D 'BRAND=\"sonicare\"' -D BRUSHES=2 -o out.stl "
                   f"brushstand/designs/{d.name}/stand.scad")
        md = f"""# {d.name[:2]} · {meta['title']}: {meta['frame'].lower()}

![{meta['title']}](../../renders/{s}-{'oralb' if s in ('minimal', 'organizer') else 'sonicare'}-2-empty.png)

{BRIEF[s]}

*One-second read:* "{meta['one_second_read']}"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/{s}-oralb-1.png) | ![](../../renders/{s}-sonicare-2.png) |

## Parts

{"The body is" if meta.get("accents") or meta.get("split_colour") else "All variants are one body in one colour:"} **{meta['material']}**, rendered in {meta['colour']['name']} `{meta['colour']['hex']}`{", plus the second-colour part below" if meta.get("accents") else ""}{f", changing to {meta['split_colour']['name']} `{meta['split_colour']['hex']}` partway up (AMS filament change by height)" if meta.get("split_colour") else ""}.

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
{assembly}

## Rebuild

```
{rebuild}
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
"""
        (d / "README.md").write_text(md)
        print(d / "README.md")


if __name__ == "__main__":
    main()
