# 01 · PHYLLO

*The clock as a seed head.*

![PHYLLO render](render.png)

## Concept
- **Analogy:** sunflower capitulum. *Centre* = floret origin, *hours* = the 12
  florets that grow largest, *minute* = a thin stem-like needle.
- **Form:** 400 domed bosses on Vogel's spiral (n·137.508°, r = c√n). Height
  grows with radius. Twelve bosses near the hour angles are enlarged and printed
  in the signal colour. There is no rim (TRIZ 2, *Taking out*): the field just
  ends.
- **Palette:** bone white field, saffron hour florets, graphite hands.

**Methods used:** Biomimicry (sunflower capitulum) · Vogel phyllotaxis 137.508° · TRIZ 2 Taking out (no rim) · Nelson/Harper: hours as objects, not numerals

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/dial.stl` | body | ![#EDE6D6](https://placehold.co/14x14/EDE6D6/EDE6D6.png) `#EDE6D6` | PLA Matte Ivory White | 1 |
| `stl/hours.stl` | body | ![#E8A317](https://placehold.co/14x14/E8A317/E8A317.png) `#E8A317` | PLA Matte Mandarin/Saffron | 2 |
| `stl/hour.stl` | hour hand (66 mm) | ![#2B2B2B](https://placehold.co/14x14/2B2B2B/2B2B2B.png) `#2B2B2B` | PLA Basic Black | — |
| `stl/minute.stl` | minute hand (92 mm) | ![#2B2B2B](https://placehold.co/14x14/2B2B2B/2B2B2B.png) `#2B2B2B` | PLA Basic Black | — |
| `stl/second.stl` | second hand (96 mm) | ![#C0392B](https://placehold.co/14x14/C0392B/C0392B.png) `#C0392B` | PLA Basic Red (or use the kit's metal second hand) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`01_phyllo.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Dial face up, florets up. dial + hours loaded as ONE object with two parts (AMS colour 1/2). |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| hands | 0.12 mm layers, 100% infill, 4 walls, brim off; print flat |
| time estimate | ~9 h (X1C/P1S, 0.4 nozzle) |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 01`.
