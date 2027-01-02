# 07 · VEIL: the stand as a woven light cage

![VEIL](../../renders/veil-sonicare-2-empty.png)

A low drum swallows the charger. Two families of straight rods lean opposite ways and cross into a hyperboloid around the brush, ending in a crown of tiny pointed arches. Gold above the drum is a single filament change.

*One-second read:* "a gold wire cage around the brush on a charcoal drum"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/veil-oralb-1.png) | ![](../../renders/veil-sonicare-2.png) |

## Parts

The body is **matte PETG or PLA drum, silk gold above (one AMS colour change)**, rendered in matte charcoal `#2B2A28`, changing to silk gold `#DDAF55` partway up (AMS filament change by height).

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `veil-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 86 × 86 × 121 | 150 cm³ |
| `veil-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 174 × 86 × 121 | 310 cm³ |
| `veil-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 86 × 86 × 128 | 175 cm³ |
| `veil-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 174 × 86 × 128 | 361 cm³ |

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
3. Set the charger on the counter with the cable towards the back, and lower the stand over it. The cable leaves through the channel at the back.
4. Set the brush on the charger. Lift it straight up to take it out.

## Rebuild

```
python3 brushstand/tools/build.py --only veil-sonicare-2   # edit designs/07_veil/stand.py
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
