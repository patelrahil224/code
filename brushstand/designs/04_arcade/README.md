# 04 · ARCADE: the stand as a small loggia

![ARCADE](../../renders/arcade-sonicare-2-empty.png)

One low monolith holds the charger(s) flush and the bays (floss, interdentals, toothpaste) sunk into it. Behind it rises one continuous screen of arches, each with an engraved V-line arch, framing every brush and the toothpaste like niches. A V-line 10 mm below the top splits the block into base and cap stone; the foot floats on a shadow gap.

*One-second read:* "a little stone block with arches behind it, like niches for each brush"

| Loaded, 1 brush | Loaded, 2 brushes |
|---|---|
| ![](../../renders/arcade-oralb-1.png) | ![](../../renders/arcade-sonicare-2.png) |

## Parts

All variants are one body in one colour: **PETG (matte) or stone-/marble-effect PLA**, rendered in terracotta clay `#94533A`.

| File (in `stl/`) | Charger | Brushes | W × D × H mm | Solid volume* |
|---|---|---|---|---|
| `arcade-oralb-1.stl` / `.3mf` | Oral-B / Braun 3757 | 1 | 132 × 94 × 168 | 271 cm³ |
| `arcade-oralb-2.stl` / `.3mf` | Oral-B / Braun 3757 | 2 | 193 × 94 × 168 | 431 cm³ |
| `arcade-sonicare-1.stl` / `.3mf` | Philips Sonicare HX6100 | 1 | 138 × 94 × 168 | 362 cm³ |
| `arcade-sonicare-2.stl` / `.3mf` | Philips Sonicare HX6100 | 2 | 204 × 94 × 168 | 593 cm³ |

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
3. Lay the cable into the channel under the back, then drop the charger into the pocket. The charger stands on the counter; the stand only surrounds it.
4. Set the brush on the charger. The stand top sits 2 mm below the charger top. If your charger is taller or shorter than the library value, edit `charger()` and rebuild.

## Rebuild

```
openscad -D 'BRAND="sonicare"' -D BRUSHES=2 -o out.stl brushstand/designs/04_arcade/stand.scad
python3 brushstand/tools/build.py && python3 brushstand/tools/check.py
```
