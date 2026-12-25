# 07 · ROSE WINDOW

*The clock as a window.*

![ROSE WINDOW render](render.png)

## Concept
- **Analogy:** a gothic rose window. The *wall* becomes the glass (*ma*,
  negative space). *Hours* = 12 lancets.
- **Form:** pierced tracery: 12 pointed-arch lancets, a ring of 12 trefoils and
  a central hexafoil hub. The wall colour shows through every opening.
- **Palette:** ivory stone tracery, black needle hands.

**Methods used:** Gothic tracery: equilateral lancets, Y-tracery, trefoils · Ma — negative space; the wall is the glass · TRIZ 31 Porous material · Hours = lights (one lancet per hour)

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/tracery.stl` | body | ![#ECE6D8](https://placehold.co/14x14/ECE6D8/ECE6D8.png) `#ECE6D8` | PLA Matte Ivory / Bone (or Stone PLA) | 1 |
| `stl/hour.stl` | hour hand (58 mm) | ![#1E1E1E](https://placehold.co/14x14/1E1E1E/1E1E1E.png) `#1E1E1E` | PLA Black | — |
| `stl/minute.stl` | minute hand (90 mm) | ![#1E1E1E](https://placehold.co/14x14/1E1E1E/1E1E1E.png) `#1E1E1E` | PLA Black | — |
| `stl/second.stl` | second hand (92 mm) | ![#8E1B1B](https://placehold.co/14x14/8E1B1B/8E1B1B.png) `#8E1B1B` | PLA Burgundy (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`07_rose_window.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up, single colour. Openwork: enable 'Avoid crossing walls' and 'Only one wall on top surfaces' off. |
| layer height | 0.16 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 20% gyroid (thin bars need solid-ish fill) |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~5 h |
| tip | Hang 5–10 mm proud of a coloured wall or put a coloured card behind it: the openings become stained glass. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 07`.
