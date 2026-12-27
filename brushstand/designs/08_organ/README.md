# 08 · ORGAN: the stand as a pipe organ

![ORGAN](../../renders/organ-sonicare-2-empty.png)

A facade of touching pipes rises behind everything, tallest over each brush and stepping down by a constant ratio, each with a raised brass mouth. The charger sits flush in the plinth; toothpaste, interdentals and floss stand in larger pipes.

*One-second read:* "a little pipe organ in ivory with brass mouths, playing behind the brushes"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/organ-oralb-1.png) | ![](../../renders/organ-sonicare-2.png) |

## Parts

The body is **matte PETG or PLA with silk-brass mouths (AMS)**, rendered in warm ivory `#E8DFCC`, plus the second-colour part below.

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `organ-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 180 × 86 × 148 | 519 cm³ |
| `organ-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 238 × 86 × 148 | 678 cm³ |
| `organ-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 186 × 78 × 154 | 572 cm³ |
| `organ-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 248 × 78 × 156 | 766 cm³ |
| `accent/<variant>-mouths.stl` | all | – | second colour: silk PLA, brass `#B8925A` | |

\*Mesh volume, not filament use. Slice the file to get real filament use and print time (no slicer was run here).

## Process settings

| Setting | Value |
|---|---|
| Layer height | 0.16 mm |
| Walls | 4 |
| Top / bottom layers | 6 |
| Infill | 15 % gyroid |
| Supports | none |
| Orientation | as modelled, flat side down |
| Brim | none |
| Plate | textured PEI (glue stick on smooth PEI, as a release agent for PETG) |

## Assembly

1. Print `brushstand/calibration/fit-test-<brand>.stl` first (about 10 min). The charger should drop in with a little play. If it doesn't, measure your charger and edit `charger()` in `brushstand/lib/brushstand.scad`, then rebuild.
2. Print the stand.
3. Second-colour part `stl/accent/<variant>-mouths.stl`: same print, second AMS colour: load body and mouths together as one object.
4. Lay the cable into the channel under the back, then drop the charger into the pocket. The charger stands on the counter; the stand only surrounds it.
5. Set the brush on the charger. Lift it straight up, or lift 15 mm and pull it forward.

## Rebuild

```
python3 brushstand/tools/build.py --only organ-sonicare-2   # edit designs/08_organ/stand.py
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
