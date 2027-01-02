# 03 · GUILLOCHÉ

*The clock as an engine-turned jewel.*

![GUILLOCHÉ render](render.png)

| Up close | In a room |
|---|---|
| ![GUILLOCHÉ close-up](detail.jpg) | ![GUILLOCHÉ in a room](room.jpg) |

## Concept
- **Analogy:** the rose engine, a watch-dial lathe. *Hours* = applied indices, as on
  a dress watch.
- **Form:** clous de Paris: about 1,400 small pyramids on a conformal log-spiral
  grid, so every stud stays square while it grows toward the rim. Inside it a
  woven rosette of 16 twelve-lobed ribbons; outside it a silver minute track
  with twelve applied, chamfered indices.
- **Palette:** silk sapphire dial, silver chapter and dauphine hands, one red
  seconds hand.

**Methods used:** Rose-engine guilloché (watch dials) · Clous de Paris on a conformal log-spiral grid · Hypotrochoid-like woven rosette · Applied indices (haute horlogerie)

## Parts
Outline ≈ 232 × 232 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/dial.stl` | body | ![#17367A](https://placehold.co/14x14/17367A/17367A.png) `#17367A` | PLA Silk Blue | 1 |
| `stl/silver.stl` | body | ![#D5D8DC](https://placehold.co/14x14/D5D8DC/D5D8DC.png) `#D5D8DC` | PLA Silk Silver | 2 |
| `stl/hour.stl` | hour hand (60 mm) | ![#D5D8DC](https://placehold.co/14x14/D5D8DC/D5D8DC.png) `#D5D8DC` | PLA Silk Silver | — |
| `stl/minute.stl` | minute hand (88 mm) | ![#D5D8DC](https://placehold.co/14x14/D5D8DC/D5D8DC.png) `#D5D8DC` | PLA Silk Silver | — |
| `stl/second.stl` | second hand (92 mm) | ![#D9482B](https://placehold.co/14x14/D9482B/D9482B.png) `#D9482B` | PLA Basic Red | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`03_guilloche.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Two parts, one object. The silver sits on top of the blue dial (colour change inside the first 3 mm above the plate). |
| layer height | 0.12 for the top 1 mm (variable layer height) — 0.2 below. Fine line-work needs the thin layers. |
| walls | 2 |
| top bottom | 5 / 4 |
| infill | 15% grid |
| supports | none |
| line width | 0.42 mm outer wall; lines are 0.9 mm = 2 perimeters, no gap fill |
| hands | 0.12 mm, 100% |
| time estimate | ~8 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 03`.
