# 03 · GUILLOCHÉ

*The clock as an engine-turned jewel.*

![GUILLOCHÉ render](render.png)

## Concept
- **Analogy:** the rose engine, a watch-dial lathe. *Hours* = petals of the
  hypotrochoid.
- **Form:** 36 nested hypotrochoid ribbons as raised line-work (0.8 mm lines),
  with a 12-lobed rosette in the middle band. Twelve slot apertures pierce the
  outer band.
- **Palette:** silk silver field, midnight-blue hands (the "blued steel"
  tradition).

**Methods used:** Rose-engine guilloché (hypotrochoid ribbons) · Flinqué sun-ray · Negative-space indices (wall shows through) · Blued-steel tradition for hands

## Parts
Outline ≈ 232 × 232 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/dial.stl` | body | ![#C8CACC](https://placehold.co/14x14/C8CACC/C8CACC.png) `#C8CACC` | PLA Silk Silver | 1 |
| `stl/hour.stl` | hour hand (60 mm) | ![#1F3A93](https://placehold.co/14x14/1F3A93/1F3A93.png) `#1F3A93` | PLA Silk Blue (blued-steel look) | — |
| `stl/minute.stl` | minute hand (86 mm) | ![#1F3A93](https://placehold.co/14x14/1F3A93/1F3A93.png) `#1F3A93` | PLA Silk Blue | — |
| `stl/second.stl` | second hand (92 mm) | ![#1F3A93](https://placehold.co/14x14/1F3A93/1F3A93.png) `#1F3A93` | PLA Silk Blue (or kit hand) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`03_guilloche.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up, single colour. |
| layer height | 0.12 for the top 1 mm (variable layer height) — 0.2 below. Fine line-work needs the thin layers. |
| walls | 2 |
| top bottom | 5 / 4 |
| infill | 15% grid |
| supports | none |
| line width | 0.42 mm outer wall; lines are 0.9 mm = 2 perimeters, no gap fill |
| hands | 0.12 mm, 100% |
| time estimate | ~6 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 03`.
