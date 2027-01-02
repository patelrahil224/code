# 10 · DISSOLVE: the stand as an eroding stone

![DISSOLVE](../../renders/dissolve-sonicare-2-empty.png)

A stone block that evaporates as it rises: dimples at the foot grow into open diamonds, with a gold liner glowing around each brush. Toothpaste has its own chamber.

*One-second read:* "a stone block dissolving into diamonds, with gold glowing inside"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/dissolve-oralb-1.png) | ![](../../renders/dissolve-sonicare-2.png) |

## Parts

The body is **stone-effect PLA or matte PETG; liner in silk gold**, rendered in travertine `#C9B595`, plus the second-colour part below.

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `dissolve-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 114 × 75 × 114 | 209 cm³ |
| `dissolve-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 176 × 75 × 114 | 358 cm³ |
| `dissolve-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 120 × 68 × 120 | 224 cm³ |
| `dissolve-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 187 × 68 × 120 | 391 cm³ |
| `accent/<variant>-liner.stl` | all | – | second colour: silk PLA, silk gold `#DDAF55` | |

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
3. Second-colour part `stl/accent/<variant>-liner.stl`: separate print, drops into the shell and rests on the ledge.
4. Lay the cable into the channel under the back, then drop the charger into the pocket. The charger stands on the counter; the stand only surrounds it.
5. Set the brush on the charger. Lift it straight up to take it out.

## Rebuild

```
python3 brushstand/tools/build.py --only dissolve-sonicare-2   # edit designs/10_dissolve/stand.py
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
