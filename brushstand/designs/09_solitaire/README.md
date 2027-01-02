# 09 · SOLITAIRE: the stand as a ring setting

![SOLITAIRE](../../renders/solitaire-sonicare-2-empty.png)

The brush set like a gemstone: an emerald-cut plinth with a hobnail band holds the charger flush, and four faceted prongs close in around the handle without touching it. Gold tips.

*One-second read:* "a faceted navy jewel base with four gold-tipped claws setting the brush"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/solitaire-oralb-1.png) | ![](../../renders/solitaire-sonicare-2.png) |

## Parts

The body is **silk or matte PLA/PETG; gold tips as one AMS colour change**, rendered in midnight navy `#1F2A44`, changing to silk gold `#DDAF55` partway up (AMS filament change by height).

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `solitaire-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 71 × 84 × 120 | 86 cm³ |
| `solitaire-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 147 × 84 × 120 | 212 cm³ |
| `solitaire-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 76 × 76 × 126 | 122 cm³ |
| `solitaire-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 157 × 76 × 126 | 295 cm³ |

\*Mesh volume, not filament use. Slice the file to get real filament use and print time (no slicer was run here).

## Process settings

| Setting | Value |
|---|---|
| Layer height | 0.16 mm |
| Walls | 5 |
| Top / bottom layers | 6 |
| Infill | 25 % gyroid (heft) |
| Supports | none |
| Orientation | as modelled, flat side down |
| Brim | none |
| Plate | textured PEI (glue stick on smooth PEI, as a release agent for PETG) |

## Assembly

1. Print `brushstand/calibration/fit-test-<brand>.stl` first (about 10 min). The charger should drop in with a little play. If it doesn't, measure your charger and edit `charger()` in `brushstand/lib/brushstand.scad`, then rebuild.
2. Print the stand.
3. Lay the cable into the channel under the back, then drop the charger into the pocket. The charger stands on the counter; the stand only surrounds it.
4. Set the brush on the charger. Lift it straight up to take it out.

## Rebuild

```
python3 brushstand/tools/build.py --only solitaire-sonicare-2   # edit designs/09_solitaire/stand.py
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
