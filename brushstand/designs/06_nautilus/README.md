# 06 · NAUTILUS: the stand as a shell

![NAUTILUS](../../renders/nautilus-sonicare-2-empty.png)

One logarithmic spiral wall (3x growth per turn) with flaring growth ribs rises from the mouth to a tall centre. The mouth chambers hide the charger(s); the next hold toothpaste, floss and interdentals on raised floors. A gold line draws the spiral.

*One-second read:* "a green spiral shell with a gold edge, rising to the middle"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/nautilus-oralb-1.png) | ![](../../renders/nautilus-sonicare-2.png) |

## Parts

The body is **matte PETG or matte PLA**, rendered in deep forest `#2F4A3C`, plus the second-colour part below.

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `nautilus-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 175 × 136 × 131 | 430 cm³ |
| `nautilus-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 212 × 164 × 131 | 648 cm³ |
| `nautilus-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 175 × 136 × 131 | 518 cm³ |
| `nautilus-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 212 × 164 × 131 | 798 cm³ |
| `accent/<variant>-edge.stl` | all | – | second colour: silk PLA, silk gold `#DDAF55` | |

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
3. Second-colour part `stl/accent/<variant>-edge.stl`: same print, second AMS colour: load body and edge together as one object.
4. Drop the charger into its chamber. The cable leaves through the outer wall beside it.
5. Set the brush on the charger. Lift it straight up to take it out.

## Rebuild

```
python3 brushstand/tools/build.py --only nautilus-sonicare-2   # edit designs/06_nautilus/stand.py
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
