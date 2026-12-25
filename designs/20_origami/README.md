# 20 · ORIGAMI

*The clock as a folded sheet.*

![ORIGAMI render](render.png)

## Concept
- **Analogy:** Ron Resch / Miura folding. *Hours* = 12 radial valley folds,
  *centre* = the point where all creases meet.
- **Form:** a faceted 12-sided relief: each sector is folded into alternating
  triangular facets (mountain/valley), so the clock looks like one sheet of
  folded paper. Light turns the facets into a 24-tone gradient.
- **Palette:** single matte white or pastel, and the light does the rest.
  Graphite hands.

**Methods used:** Origami tessellation (waterbomb / Yoshimura, Ron Resch) · Hour lines = valley folds · Exact planar facets (polyhedron prisms) · Monochrome: light is the colour

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/sheet.stl` | body | ![#F4F1EC](https://placehold.co/14x14/F4F1EC/F4F1EC.png) `#F4F1EC` | PLA Matte Ivory White (or a pastel) | 1 |
| `stl/hour.stl` | hour hand (58 mm) | ![#2F3136](https://placehold.co/14x14/2F3136/2F3136.png) `#2F3136` | PLA Matte Graphite | — |
| `stl/minute.stl` | minute hand (86 mm) | ![#2F3136](https://placehold.co/14x14/2F3136/2F3136.png) `#2F3136` | PLA Matte Graphite | — |
| `stl/second.stl` | second hand (90 mm) | ![#C8553D](https://placehold.co/14x14/C8553D/C8553D.png) `#C8553D` | PLA Terracotta (optional) | — |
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
| time estimate | ~6 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 20`.
