# 08 · NEOPLASTIC

*The clock as a composition.*

![NEOPLASTIC render](render.png)

| Up close | In a room |
|---|---|
| ![NEOPLASTIC close-up](detail.jpg) | ![NEOPLASTIC in a room](room.jpg) |

## Concept
- **Analogy:** De Stijl planes. *Hours* = only 4 primaries at 12/3/6/9,
  *centre* = deliberately off the visual centre (TRIZ 4, *Asymmetry*).
- **Form:** a square outline built from overlapping rectangular planes at three
  heights, with black bars as stand-off "lead lines". The shaft sits at a
  golden-section intersection, not in the middle of the square.
- **Palette:** white, black, red, yellow, blue — five AMS colours as separate
  bodies.

**Methods used:** De Stijl / Neoplasticism (planes, lines, primaries) · Golden-section placement of the shaft · TRIZ 4 Asymmetry · Only 12/3/6/9 marked — one primary each

## Parts
Outline ≈ 240 × 248 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/white.stl` | body | ![#F4F1EA](https://placehold.co/14x14/F4F1EA/F4F1EA.png) `#F4F1EA` | PLA Matte Ivory White | 1 |
| `stl/black.stl` | body | ![#151515](https://placehold.co/14x14/151515/151515.png) `#151515` | PLA Matte Charcoal | 2 |
| `stl/red.stl` | body | ![#D0312D](https://placehold.co/14x14/D0312D/D0312D.png) `#D0312D` | PLA Matte Scarlet Red | 3 |
| `stl/blue.stl` | body | ![#1F4E9C](https://placehold.co/14x14/1F4E9C/1F4E9C.png) `#1F4E9C` | PLA Matte Marine Blue | 4 |
| `stl/yellow.stl` | body | ![#F2C12E](https://placehold.co/14x14/F2C12E/F2C12E.png) `#F2C12E` | PLA Matte Lemon Yellow | 5 |
| `stl/hour.stl` | hour hand (56 mm) | ![#151515](https://placehold.co/14x14/151515/151515.png) `#151515` | PLA Matte Charcoal | — |
| `stl/minute.stl` | minute hand (82 mm) | ![#151515](https://placehold.co/14x14/151515/151515.png) `#151515` | PLA Matte Charcoal | — |
| `stl/second.stl` | second hand (86 mm) | ![#D0312D](https://placehold.co/14x14/D0312D/D0312D.png) `#D0312D` | PLA Red (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`08_neoplastic.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Five parts, one object. Needs 5 filaments: AMS + external spool, two AMS units, or print the yellow plane separately and glue it on (it sits on the white plate). |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 15% grid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~7 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 08`.
