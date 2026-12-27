# 03 · FLUTE: the stand as a column base

![FLUTE](../../renders/flute-sonicare-2-empty.png)

The charger disappears into a fluted drum that rises to 2 mm below the charger's own top, so only the seat shows, ringed by a flush silk-gold inlay (a separate press-fit part). The drums stand on a low plinth that floats on a shadow gap. No collar: the brush stands on its charger as intended.

*One-second read:* "a fluted stone drum with a gold ring, and the brush just standing in it"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/flute-oralb-1.png) | ![](../../renders/flute-sonicare-2.png) |

## Parts

The body is **PETG (matte) or matte PLA**, rendered in matte charcoal `#2E2D2B`, plus the accent part below.

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `flute-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 80 × 93 × 32 | 66 cm³ |
| `flute-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 156 × 93 × 32 | 139 cm³ |
| `flute-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 86 × 86 × 44 | 78 cm³ |
| `flute-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 167 × 86 × 44 | 165 cm³ |
| `accent/<variant>-bezel.stl` | all | – | separate part: silk PLA, silk gold `#C9A45C` | separate print, press-fit flush into the drum top (0.15 mm clearance); a drop of CA glue if loose |

\*Mesh volume, not filament use. Slice the file to get real filament use and print time (no slicer was run here).

## Process settings

| Setting | Value |
|---|---|
| Layer height | 0.16 mm |
| Walls | 4 |
| Top / bottom layers | 6 |
| Infill | 25 % gyroid (heft) |
| Supports | none |
| Orientation | as modelled, flat side down |
| Brim | none |
| Plate | textured PEI (glue stick on smooth PEI, as a release agent for PETG) |

## Assembly

1. Print `brushstand/calibration/fit-test-<brand>.stl` first (about 10 min). The charger should drop in with a little play. If it doesn't, measure your charger and edit `charger()` in `brushstand/lib/brushstand.scad`, then rebuild.
2. Print the stand.
3. Press the silk-gold inlay ring into the recess on top of each drum (flush fit, 0.15 mm play). If it is loose, one drop of CA glue.
4. Lay the cable into the channel under the back, then drop the charger into the pocket. The charger stands on the counter; the stand only surrounds it.
5. Set the brush on the charger. The stand top sits 2 mm below the charger top. If your charger is taller or shorter than the library value, edit `charger()` and rebuild.

## Rebuild

```
openscad -D 'BRAND="sonicare"' -D BRUSHES=2 -o out.stl brushstand/designs/03_flute/stand.scad
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
