# 05 · TORSION: the stand as a double-twist column

![TORSION](../../renders/torsion-sonicare-2-empty.png)

Gaudi's double twist: a 12-point star turned both ways at once, so the base breaks into faceted diamonds that melt into a plain circle rimming the brush. The charger disappears inside. A gold crown ring sits in the top. Two brushes: a mirrored pair twisting towards each other on one pedestal.

*One-second read:* "a twisting stone column with a gold crown, and the brush rising out of it"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/torsion-oralb-1.png) | ![](../../renders/torsion-sonicare-2.png) |

## Parts

The body is **matte PETG or matte PLA**, rendered in porcelain bone `#E6DCCB`, plus the second-colour part below.

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `torsion-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 95 × 95 × 108 | 222 cm³ |
| `torsion-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 199 × 95 × 108 | 458 cm³ |
| `torsion-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 95 × 95 × 114 | 258 cm³ |
| `torsion-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 199 × 95 × 114 | 529 cm³ |
| `accent/<variant>-crown.stl` | all | – | second colour: silk PLA, silk gold `#C9A45C` | |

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
3. Second-colour part `stl/accent/<variant>-crown.stl`: separate print, sits flush in the top (0.15 mm play).
4. Set the charger on the counter with the cable towards the back, and lower the stand over it. The cable leaves through the channel at the back.
5. Set the brush on the charger. Lift it straight up to take it out.

## Rebuild

```
python3 brushstand/tools/build.py --only torsion-sonicare-2   # edit designs/05_torsion/stand.py
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
