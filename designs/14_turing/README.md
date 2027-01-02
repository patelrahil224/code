# 14 · TURING

*The clock as a living pattern.*

![TURING render](render.png)

| Up close | In a room |
|---|---|
| ![TURING close-up](detail.jpg) | ![TURING in a room](room.jpg) |

## Concept
- **Analogy:** Gray–Scott reaction–diffusion (coral, animal markings). *Hours* =
  12 seeds that nucleate the pattern.
- **Form:** a simulated Turing pattern (seeded at 12 hour points) is contoured
  into polygons and printed in two tiers: a 1.1 mm coral body with a narrower
  0.7 mm crest along every branch. The hub stays calm for legibility.
- **Palette:** coral with a peach crest on deep-sea navy, ivory hands.

**Methods used:** Biomimicry: animal markings, coral · Gray–Scott reaction–diffusion with radial parameter drift · Generative seeds at the hour positions · Complementary palette: coral on deep sea

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/sea.stl` | body | ![#0E2A47](https://placehold.co/14x14/0E2A47/0E2A47.png) `#0E2A47` | PLA Matte Dark Blue | 1 |
| `stl/coral.stl` | body | ![#EE5F4B](https://placehold.co/14x14/EE5F4B/EE5F4B.png) `#EE5F4B` | PLA Matte Coral / Scarlet | 2 |
| `stl/crest.stl` | body | ![#FFC9B3](https://placehold.co/14x14/FFC9B3/FFC9B3.png) `#FFC9B3` | PLA Matte Peach / Sakura Pink | 3 |
| `stl/hour.stl` | hour hand (58 mm) | ![#FBF3E4](https://placehold.co/14x14/FBF3E4/FBF3E4.png) `#FBF3E4` | PLA Matte Ivory White | — |
| `stl/minute.stl` | minute hand (90 mm) | ![#FBF3E4](https://placehold.co/14x14/FBF3E4/FBF3E4.png) `#FBF3E4` | PLA Matte Ivory White | — |
| `stl/second.stl` | second hand (92 mm) | ![#F2C14E](https://placehold.co/14x14/F2C14E/F2C14E.png) `#F2C14E` | PLA Matte Lemon / Saffron | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`14_turing.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Three parts, one object; colours change with height only. |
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
