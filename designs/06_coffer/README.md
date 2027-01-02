# 06 · COFFER

*The clock as brutalist architecture.*

![COFFER render](render.png)

| Up close | In a room |
|---|---|
| ![COFFER close-up](detail.jpg) | ![COFFER in a room](room.jpg) |

## Concept
- **Analogy:** a coffered concrete ceiling (Kahn, Breuer). *Hours* = 12 coffers
  with stepped pyramids, *centre* = the oculus.
- **Form:** a square slab with two rings of twelve stepped keystone coffers and
  four corner coffers, each three 2.5 mm risers deep. The ribs fall on the hour
  angles, so the structure is the index. The deepest panels are a flush inlay
  in ember orange: each coffer looks like a lit room.
- **Palette:** bone-white slab, ember-orange floors, charcoal hands.

**Methods used:** Architecture: coffered slab (Pantheon plan, Kahn/Breuer) · Structure = index (ribs on the hour angles) · Monolithic material honesty (Brutalism) · One signal colour (Braun rule)

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 12 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/slab.stl` | body | ![#D9D0C1](https://placehold.co/14x14/D9D0C1/D9D0C1.png) `#D9D0C1` | PLA Matte Bone White / Marble | 1 |
| `stl/ember.stl` | body | ![#DB5A22](https://placehold.co/14x14/DB5A22/DB5A22.png) `#DB5A22` | PLA Matte Mandarin Orange | 2 |
| `stl/hour.stl` | hour hand (62 mm) | ![#2B2522](https://placehold.co/14x14/2B2522/2B2522.png) `#2B2522` | PLA Matte Charcoal | — |
| `stl/minute.stl` | minute hand (98 mm) | ![#2B2522](https://placehold.co/14x14/2B2522/2B2522.png) `#2B2522` | PLA Matte Charcoal | — |
| `stl/second.stl` | second hand (104 mm) | ![#DB5A22](https://placehold.co/14x14/DB5A22/DB5A22.png) `#DB5A22` | PLA Matte Mandarin Orange | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`06_coffer.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. slab + ember are one object; the ember inlay needs the second colour for only 8 layers. |
| layer height | 0.24 |
| walls | 3 |
| top bottom | 5 / 4 |
| infill | 10% gyroid (the slab is 12 mm thick: keep infill low) |
| supports | none (all coffer steps are vertical walls) |
| hands | 0.12 mm, 100% |
| time estimate | ~11 h |
| weight g | ≈ 230 |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 06`.
