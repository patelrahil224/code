# 01 · MINIMAL: the stand as a plinth

![MINIMAL](../../renders/minimal-oralb-2-empty.png)

A soft PETG plinth that the charger drops into, and a spine that rises into a sloped, open-front collar. The collar steadies the brush at mid-handle, and the brush lifts out with a short lift and tilt. Nothing else: the charger becomes the exhibit.

*One-second read:* "a soft pebble the charger sinks into, with a hand that steadies the brush"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/minimal-oralb-1.png) | ![](../../renders/minimal-sonicare-2.png) |

## Parts

All variants are one body in one colour: **PETG**, rendered in warm sand `#D8CAB2`.

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `minimal-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 70 × 83 × 108 | 48 cm³ |
| `minimal-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 134 × 83 × 108 | 104 cm³ |
| `minimal-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 75 × 75 × 108 | 45 cm³ |
| `minimal-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 145 × 75 × 108 | 102 cm³ |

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
openscad -D 'BRAND="sonicare"' -D BRUSHES=2 -o out.stl brushstand/designs/01_minimal/stand.scad
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
