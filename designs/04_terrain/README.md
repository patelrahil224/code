# 04 · TERRAIN

*The clock as a landscape (an atoll).*

![TERRAIN render](render.png)

| Up close | In a room |
|---|---|
| ![TERRAIN close-up](detail.jpg) | ![TERRAIN in a room](room.jpg) |

## Concept
- **Analogy:** a nautical chart of an atoll. *Hours* = 12 summits on the reef,
  *centre* = the deepest water.
- **Form:** a bathymetric chart in 13 cut layers. Depth contours are bent by
  domain-warped noise and shoal toward the reef. Layers are 0.4 mm under the
  hands and up to 1.6 mm on the cliffs. Twelve summits rise from the rim; 12, 3,
  6 and 9 stand tallest (TRIZ 32, *Colour change*: three filament changes).
- **Palette:** deep navy → marine → ice blue → cream cliffs, coral hands.

**Methods used:** Bathymetric charts (far-domain analogy) · Domain-warped noise contours · TRIZ 32 Colour change (by height) · Hours as summits

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/deep.stl` | body | ![#0F2C4C](https://placehold.co/14x14/0F2C4C/0F2C4C.png) `#0F2C4C` | PLA Matte Dark Blue | 1 |
| `stl/shelf.stl` | body | ![#1F6A8C](https://placehold.co/14x14/1F6A8C/1F6A8C.png) `#1F6A8C` | PLA Matte Marine Blue | 2 |
| `stl/shoal.stl` | body | ![#6DB9BC](https://placehold.co/14x14/6DB9BC/6DB9BC.png) `#6DB9BC` | PLA Matte Ice Blue / Teal | 3 |
| `stl/reef.stl` | body | ![#F3E8D2](https://placehold.co/14x14/F3E8D2/F3E8D2.png) `#F3E8D2` | PLA Matte Ivory White | 4 |
| `stl/hour.stl` | hour hand (58 mm) | ![#EE6C43](https://placehold.co/14x14/EE6C43/EE6C43.png) `#EE6C43` | PLA Matte Mandarin Orange | — |
| `stl/minute.stl` | minute hand (86 mm) | ![#EE6C43](https://placehold.co/14x14/EE6C43/EE6C43.png) `#EE6C43` | PLA Matte Mandarin Orange | — |
| `stl/second.stl` | second hand (86 mm) | ![#F3E8D2](https://placehold.co/14x14/F3E8D2/F3E8D2.png) `#F3E8D2` | PLA Matte Ivory White | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`04_terrain.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Four parts, one object; colour changes only with height (3 filament changes). |
| layer height | 0.2 |
| walls | 2 |
| top bottom | 4 / 3 |
| infill | 10% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~10 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 04`.
