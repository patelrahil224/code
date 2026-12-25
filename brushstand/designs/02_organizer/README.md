# 02 · ORGANIZER: the stand as a small skyline

![ORGANIZER](../../renders/organizer-oralb-2-empty.png)

The charger station(s) plus a block of three bays that step up from front to back: floss (34 mm walls, with a finger notch), interdental brushes (48 mm) and toothpaste standing cap-down (76 mm). Each bay has a 4 mm drain hole. One brush sits to the left of the block; two brushes flank it.

*One-second read:* "a tidy block of steps: floss, interdentals, toothpaste, with the brushes beside it"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/organizer-oralb-1.png) | ![](../../renders/organizer-sonicare-2.png) |

## Parts

All variants are one body in one colour: **PETG**, rendered in sage `#9DB09A`.

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `organizer-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 125 × 86 × 108 | 108 cm³ |
| `organizer-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 187 × 86 × 108 | 154 cm³ |
| `organizer-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 130 × 86 × 108 | 110 cm³ |
| `organizer-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 198 × 86 × 108 | 157 cm³ |

\*Mesh volume, not filament use. Slice the file to get real filament use and print time (no slicer was run here).

## Process settings

| Setting | Value |
|---|---|
| Layer height | 0.2 mm |
| Walls | 4 |
| Top / bottom layers | 5 |
| Infill | 15 % gyroid |
| Supports | none |
| Orientation | as modelled, flat side down |
| Brim | none |
| Plate | textured PEI (glue stick on smooth PEI, as a release agent for PETG) |

## Assembly

1. Print `brushstand/calibration/fit-test-<brand>.stl` first (about 10 min). The charger should drop in with a little play. If it doesn't, measure your charger and edit `charger()` in `brushstand/lib/brushstand.scad`, then rebuild.
2. Print the stand.
3. Lay the cable into the channel under the back rim, then drop the charger into the pocket. The charger stands on the counter; the stand only surrounds it.
4. Set the brush on the charger. To take it out, lift it about 15 mm and tilt it forward out of the collar.

## Rebuild

```
openscad -D 'BRAND="sonicare"' -D BRUSHES=2 -o out.stl brushstand/designs/02_organizer/stand.scad
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
