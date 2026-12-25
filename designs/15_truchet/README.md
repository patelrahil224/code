# 15 · TRUCHET

*The clock as a labyrinth.*

![TRUCHET render](render.png)

## Concept
- **Analogy:** Truchet tiles and the labyrinth walk. *Hours* = 12 rings where the
  paths close, *centre* = the goal.
- **Form:** quarter-arc Truchet tiles on a 10 mm grid, clipped to a circle. Arcs
  are raised ribbons. The orientation is seeded deterministically, so each print
  of a given seed is identical while the seed parameter makes every clock unique.
- **Palette:** off-white ribbons on terracotta.

**Methods used:** Truchet tiling (Smith quarter-arc variant) · Seeded generative design: unique yet reproducible · Labyrinth walk analogy; hours = closed tiles · Two-colour terracotta + bone

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/plate.stl` | body | ![#B5523B](https://placehold.co/14x14/B5523B/B5523B.png) `#B5523B` | PLA Matte Terracotta | 1 |
| `stl/paths.stl` | body | ![#F3EBDD](https://placehold.co/14x14/F3EBDD/F3EBDD.png) `#F3EBDD` | PLA Matte Bone White | 2 |
| `stl/hour.stl` | hour hand (58 mm) | ![#1E1E1E](https://placehold.co/14x14/1E1E1E/1E1E1E.png) `#1E1E1E` | PLA Matte Black | — |
| `stl/minute.stl` | minute hand (92 mm) | ![#1E1E1E](https://placehold.co/14x14/1E1E1E/1E1E1E.png) `#1E1E1E` | PLA Matte Black | — |
| `stl/second.stl` | second hand (94 mm) | ![#F3EBDD](https://placehold.co/14x14/F3EBDD/F3EBDD.png) `#F3EBDD` | PLA Bone (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`15_truchet.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up, plate + paths as one object (AMS 1/2). |
| layer height | 0.2 |
| walls | 2 |
| top bottom | 4 / 3 |
| infill | 12% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~5 h |
| variation | Set SEED in the Customizer for a different labyrinth. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 15`.
