# 14 · TURING

*The clock as a living pattern.*

![TURING render](render.png)

## Concept
- **Analogy:** Gray–Scott reaction–diffusion (coral, animal markings). *Hours* =
  12 seeds that nucleate the pattern.
- **Form:** a simulated Turing pattern (seeded at 12 hour points) is contoured
  into polygons and extruded as a 1.6 mm relief. The pattern fades out inside
  the hand sweep for legibility.
- **Palette:** coral pink relief on deep-sea navy.

**Methods used:** Biomimicry: animal markings, coral · Gray–Scott reaction–diffusion with radial parameter drift · Generative seeds at the hour positions · Complementary palette: coral on deep sea

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/sea.stl` | body | ![#13294B](https://placehold.co/14x14/13294B/13294B.png) `#13294B` | PLA Matte Dark Blue / Navy | 1 |
| `stl/coral.stl` | body | ![#F28C7C](https://placehold.co/14x14/F28C7C/F28C7C.png) `#F28C7C` | PLA Matte Sakura Pink / Coral | 2 |
| `stl/hour.stl` | hour hand (58 mm) | ![#F6F1E7](https://placehold.co/14x14/F6F1E7/F6F1E7.png) `#F6F1E7` | PLA Matte Ivory | — |
| `stl/minute.stl` | minute hand (90 mm) | ![#F6F1E7](https://placehold.co/14x14/F6F1E7/F6F1E7.png) `#F6F1E7` | PLA Matte Ivory | — |
| `stl/second.stl` | second hand (92 mm) | ![#F2C14E](https://placehold.co/14x14/F2C14E/F2C14E.png) `#F2C14E` | PLA Yellow (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`14_turing.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up, sea + coral as one object (AMS 1/2). Colour changes only in the top 1.6 mm (~8 layers). |
| layer height | 0.2 |
| walls | 2 |
| top bottom | 4 / 3 |
| infill | 12% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~5 h |
| variation | Change the rng seed / ITERS in tools/gen_turing.py for a one-off pattern per print. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 14`.
