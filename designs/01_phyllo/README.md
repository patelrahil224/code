# 01 · PHYLLO

*The clock as a seed head.*

![PHYLLO render](render.png)

| Up close | In a room |
|---|---|
| ![PHYLLO close-up](detail.jpg) | ![PHYLLO in a room](room.jpg) |

## Concept
- **Analogy:** sunflower capitulum. *Centre* = floret origin, *hours* = the 12
  florets that grow largest, *minute* = a thin stem-like needle.
- **Form:** about 660 faceted florets, the Voronoi cells of Vogel's spiral
  (n·137.508°, r = c√n). Each leans toward the rim, so raking light picks out
  the spirals. They stay low under the hands and swell to 9 mm at the edge.
  Twelve larger ivory florets are the hours. There is no rim (TRIZ 2, *Taking
  out*): the field just ends.
- **Palette:** dark seed → rust → saffron, ripening with the radius and dithered
  so the bands melt. Ivory hours and hands.

**Methods used:** Biomimicry (sunflower capitulum) · Vogel phyllotaxis 137.508°, Voronoi cells · TRIZ 2 Taking out (no rim) · TRIZ 32 Colour change (ripening gradient) · Nelson/Harper: hours as objects, not numerals

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/dial.stl` | body | ![#2A1C17](https://placehold.co/14x14/2A1C17/2A1C17.png) `#2A1C17` | PLA Matte Dark Chocolate | 1 |
| `stl/rust.stl` | body | ![#A8431F](https://placehold.co/14x14/A8431F/A8431F.png) `#A8431F` | PLA Matte Terracotta | 2 |
| `stl/saffron.stl` | body | ![#E9A12B](https://placehold.co/14x14/E9A12B/E9A12B.png) `#E9A12B` | PLA Matte Mandarin / Saffron | 3 |
| `stl/hours.stl` | body | ![#F6EEDC](https://placehold.co/14x14/F6EEDC/F6EEDC.png) `#F6EEDC` | PLA Matte Ivory White | 4 |
| `stl/hour.stl` | hour hand (62 mm) | ![#F6EEDC](https://placehold.co/14x14/F6EEDC/F6EEDC.png) `#F6EEDC` | PLA Matte Ivory White | — |
| `stl/minute.stl` | minute hand (92 mm) | ![#F6EEDC](https://placehold.co/14x14/F6EEDC/F6EEDC.png) `#F6EEDC` | PLA Matte Ivory White | — |
| `stl/second.stl` | second hand (90 mm) | ![#E9A12B](https://placehold.co/14x14/E9A12B/E9A12B.png) `#E9A12B` | PLA Matte Mandarin / Saffron | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`01_phyllo.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Dial face up. dial + rust + saffron + hours loaded as ONE object with four parts (AMS slots 1–4). |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| hands | 0.12 mm layers, 100% infill, 4 walls, brim off; print flat |
| time estimate | ~11 h (X1C/P1S, 0.4 nozzle) |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 01`.
