# 06 · COFFER

*The clock as brutalist architecture.*

![COFFER render](render.png)

## Concept
- **Analogy:** a coffered concrete ceiling (Kahn, Breuer). *Hours* = 12 coffers
  with stepped pyramids, *centre* = the oculus.
- **Form:** a square slab with a 5 × 5 grid of deep coffers (stepped walls in
  three 2 mm risers). The central coffer is open for the movement hub. A
  continuous perimeter coffer ring carries 12 deeper "hour" coffers.
- **Palette:** concrete grey (matte PLA / marble PLA), signal orange minute
  hand.

**Methods used:** Architecture: coffered slab (Pantheon plan, Kahn/Breuer) · Structure = index (ribs on the hour angles) · Monolithic material honesty (Brutalism) · One signal colour (Braun rule)

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 12 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/slab.stl` | body | ![#A7A39C](https://placehold.co/14x14/A7A39C/A7A39C.png) `#A7A39C` | PLA Marble / Matte Ash Grey (concrete look) | 1 |
| `stl/hour.stl` | hour hand (64 mm) | ![#2A2A2A](https://placehold.co/14x14/2A2A2A/2A2A2A.png) `#2A2A2A` | PLA Matte Charcoal | — |
| `stl/minute.stl` | minute hand (100 mm) | ![#E8590C](https://placehold.co/14x14/E8590C/E8590C.png) `#E8590C` | PLA Matte Mandarin Orange | — |
| `stl/second.stl` | second hand (104 mm) | ![#2A2A2A](https://placehold.co/14x14/2A2A2A/2A2A2A.png) `#2A2A2A` | PLA Charcoal (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`06_coffer.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Single colour; Marble PLA gives a cast-concrete look. |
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
