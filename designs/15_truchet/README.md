# 15 · TRUCHET

*The clock as a labyrinth.*

![TRUCHET render](render.png)

| Up close | In a room |
|---|---|
| ![TRUCHET close-up](detail.jpg) | ![TRUCHET in a room](room.jpg) |

## Concept
- **Analogy:** Truchet tiles and the labyrinth walk. *Hours* = 12 calm discs in the
  maze, *centre* = the goal.
- **Form:** quarter-arc Truchet tiles on a 12 mm grid. Each arc separates grid
  corners of opposite parity, so the dial splits into two colours that never
  touch: islands and sea, with a raised shoreline between them. The orientation
  is a seeded draw: change the seed and every clock is unique.
- **Palette:** terracotta islands, ink-blue sea, cream shoreline and hour
  buttons.

**Methods used:** Truchet / Smith quarter-arc tiles · Parity two-colouring (islands and sea) · Seeded randomness: every clock unique · Hours as calm discs in the maze

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/plate.stl` | body | ![#1D2B44](https://placehold.co/14x14/1D2B44/1D2B44.png) `#1D2B44` | PLA Matte Dark Blue | 1 |
| `stl/island.stl` | body | ![#C95B3B](https://placehold.co/14x14/C95B3B/C95B3B.png) `#C95B3B` | PLA Matte Terracotta | 2 |
| `stl/paths.stl` | body | ![#F5EBD8](https://placehold.co/14x14/F5EBD8/F5EBD8.png) `#F5EBD8` | PLA Matte Ivory White | 3 |
| `stl/hour.stl` | hour hand (56 mm) | ![#F5EBD8](https://placehold.co/14x14/F5EBD8/F5EBD8.png) `#F5EBD8` | PLA Matte Ivory White | — |
| `stl/minute.stl` | minute hand (90 mm) | ![#F5EBD8](https://placehold.co/14x14/F5EBD8/F5EBD8.png) `#F5EBD8` | PLA Matte Ivory White | — |
| `stl/second.stl` | second hand (92 mm) | ![#F2B544](https://placehold.co/14x14/F2B544/F2B544.png) `#F2B544` | PLA Matte Mandarin / Saffron | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`15_truchet.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Three parts, one object. |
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
