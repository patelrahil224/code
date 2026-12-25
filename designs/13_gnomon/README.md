# 13 · GNOMON

*The clock as light and shadow.*

![GNOMON render](render.png)

## Concept
- **Analogy:** sundial and brise-soleil fins. *Hours* = 12 tall fins whose
  shadows sweep the wall, *centre* = the noon point.
- **Form:** 60 radial fins whose height follows a cosine (tallest at the 12
  hour positions). They sit on a thin ring, so the raking light of the room
  writes moving shadows (TRIZ 15, *Dynamics*, borrowed from the sun).
- **Palette:** warm white, which shows shadows best. Brass hands.

**Methods used:** Sundial / brise-soleil architecture · TRIZ 15 Dynamics (borrowed from the room's light) · Parametric height field: sharpened cosine over 60 fins · Mono warm white — shadow is the only colour

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/disc.stl` | body | ![#F1ECE2](https://placehold.co/14x14/F1ECE2/F1ECE2.png) `#F1ECE2` | PLA Matte Ivory White | 1 |
| `stl/hour.stl` | hour hand (56 mm) | ![#B08D57](https://placehold.co/14x14/B08D57/B08D57.png) `#B08D57` | PLA Silk Bronze | — |
| `stl/minute.stl` | minute hand (82 mm) | ![#B08D57](https://placehold.co/14x14/B08D57/B08D57.png) `#B08D57` | PLA Silk Bronze | — |
| `stl/second.stl` | second hand (84 mm) | ![#B08D57](https://placehold.co/14x14/B08D57/B08D57.png) `#B08D57` | PLA Silk Bronze (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`13_gnomon.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Fins are 1.6 mm vertical walls (4 perimeters at 0.4 mm): set walls = 4 so they print solid; slow outer wall to 120 mm/s above 10 mm. |
| layer height | 0.2 |
| walls | 4 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~5 h |
| tip | Hang it beside a window or under a wall-washer lamp: the shadows sweep across the day. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 13`.
