# 07 · ROSE WINDOW

*The clock as a window.*

![ROSE WINDOW render](render.png)

| Up close | In a room |
|---|---|
| ![ROSE WINDOW close-up](detail.jpg) | ![ROSE WINDOW in a room](room.jpg) |

## Concept
- **Analogy:** a gothic rose window. Light comes through the *glass* and the stone
  draws the lines. *Hours* = 12 lancets.
- **Form:** pierced stone with real glass. Translucent panes sit in rebates
  behind the tracery: twelve amber petals, twelve two-light cobalt lancets with
  ruby oculi, ruby rosettes in the spandrels, amber trefoils, and a stepped
  moulding with minute beads.
- **Palette:** ivory stone; cobalt, ruby and amber translucent PETG; dark hands.

**Methods used:** Gothic tracery (Chartres, York) · Stained glass: translucent panes in rebates · Negative space (ma) between stone bars · Twelvefold symmetry = hours

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/tracery.stl` | body | ![#EFE6D3](https://placehold.co/14x14/EFE6D3/EFE6D3.png) `#EFE6D3` | PETG Matte White / Bone | 1 |
| `stl/cobalt.stl` | body | ![#1F4FC4](https://placehold.co/14x14/1F4FC4/1F4FC4.png) `#1F4FC4` | PETG Translucent Blue | 2 |
| `stl/ruby.stl` | body | ![#C81E33](https://placehold.co/14x14/C81E33/C81E33.png) `#C81E33` | PETG Translucent Red | 3 |
| `stl/amber.stl` | body | ![#F2A81D](https://placehold.co/14x14/F2A81D/F2A81D.png) `#F2A81D` | PETG Translucent Orange / Amber | 4 |
| `stl/hour.stl` | hour hand (58 mm) | ![#2A2320](https://placehold.co/14x14/2A2320/2A2320.png) `#2A2320` | PLA Matte Charcoal | — |
| `stl/minute.stl` | minute hand (90 mm) | ![#2A2320](https://placehold.co/14x14/2A2320/2A2320.png) `#2A2320` | PLA Matte Charcoal | — |
| `stl/second.stl` | second hand (92 mm) | ![#F2A81D](https://placehold.co/14x14/F2A81D/F2A81D.png) `#F2A81D` | PLA Matte Mandarin / Saffron | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`07_rose_window.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Four parts, one object. The panes are the first 1 mm, so the colour changes end after about 6 layers. |
| layer height | 0.16 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 20% gyroid (thin bars need solid-ish fill) |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~10 h |
| tip | Hang 5–10 mm proud of a coloured wall or put a coloured card behind it: the openings become stained glass. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 07`.
