# 20 · ORIGAMI

*The clock as a folded sheet.*

![ORIGAMI render](render.png)

| Up close | In a room |
|---|---|
| ![ORIGAMI close-up](detail.jpg) | ![ORIGAMI in a room](room.jpg) |

## Concept
- **Analogy:** Ron Resch / Miura folding. *Hours* = 12 radial valley folds,
  *centre* = the point where all creases meet.
- **Form:** a faceted relief in which each sector folds into alternating
  triangular facets (mountain/valley). The face datum sits 9 mm up, with the
  movement in a back pocket, so valleys cut 6 mm deep under the hands. The edge
  is left as the fold makes it: a 24-point star that lifts off the wall.
- **Palette:** single matte white, and the light does the rest. Orange hands.

**Methods used:** Origami tessellation (waterbomb / Yoshimura, Ron Resch) · Hour lines = valley folds · Exact planar facets (polyhedron prisms) · Monochrome: light is the colour

## Parts
Outline ≈ 238 × 238 mm · face datum (clamp surface) at z = 9 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/sheet.stl` | body | ![#F4F1EC](https://placehold.co/14x14/F4F1EC/F4F1EC.png) `#F4F1EC` | PLA Matte Ivory White | 1 |
| `stl/hour.stl` | hour hand (56 mm) | ![#D9532C](https://placehold.co/14x14/D9532C/D9532C.png) `#D9532C` | PLA Matte Mandarin Orange | — |
| `stl/minute.stl` | minute hand (85 mm) | ![#D9532C](https://placehold.co/14x14/D9532C/D9532C.png) `#D9532C` | PLA Matte Mandarin Orange | — |
| `stl/second.stl` | second hand (86 mm) | ![#2B3440](https://placehold.co/14x14/2B3440/2B3440.png) `#2B3440` | PLA Matte Charcoal | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`20_origami.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up, single colour. |
| layer height | 0.08–0.2 adaptive (Bambu Studio 'Adaptive layer height', quality 0.8) so the sloped facets stay smooth |
| walls | 2 |
| top bottom | 5 / 4 |
| infill | 12% gyroid |
| supports | none |
| ironing | Top surfaces — gives each facet a paper sheen |
| hands | 0.12 mm, 100% |
| time estimate | ~9 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 20`.
