# 04 · TERRAIN

*The clock as a landscape (an atoll).*

![TERRAIN render](render.png)

## Concept
- **Analogy:** a topographic map. *Hours* = 12 summits around a caldera,
  *centre* = the lake.
- **Form:** contour terraces from a summed-Gaussian height field with 12 peaks
  around the ring. Each terrace is a 1.2 mm step. The steps are grouped into 4
  AMS colour bands, like a hypsometric tint (TRIZ 32, *Colour change*).
- **Palette:** lake blue → sage → sand → snow.

**Methods used:** Cartography: contour terraces + hypsometric tint · Procedural height field (fBm + 12 summits) · TRIZ 32 Colour change by height · Analogy: summits = hours, lagoon = centre

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/water.stl` | body | ![#2F6F8F](https://placehold.co/14x14/2F6F8F/2F6F8F.png) `#2F6F8F` | PLA Basic Blue-Grey / Ocean | 1 |
| `stl/green.stl` | body | ![#7FA36B](https://placehold.co/14x14/7FA36B/7FA36B.png) `#7FA36B` | PLA Matte Grass/Sage Green | 2 |
| `stl/sand.stl` | body | ![#C9B48A](https://placehold.co/14x14/C9B48A/C9B48A.png) `#C9B48A` | PLA Matte Desert Tan | 3 |
| `stl/snow.stl` | body | ![#F2F0EA](https://placehold.co/14x14/F2F0EA/F2F0EA.png) `#F2F0EA` | PLA Matte Ivory White | 4 |
| `stl/hour.stl` | hour hand (58 mm) | ![#232323](https://placehold.co/14x14/232323/232323.png) `#232323` | PLA Black | — |
| `stl/minute.stl` | minute hand (86 mm) | ![#232323](https://placehold.co/14x14/232323/232323.png) `#232323` | PLA Black | — |
| `stl/second.stl` | second hand (88 mm) | ![#D9502E](https://placehold.co/14x14/D9502E/D9502E.png) `#D9502E` | PLA Orange (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`04_terrain.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Load the 4 bodies as one object with 4 parts (AMS 1–4). Colour changes are by height, so purge is small. |
| layer height | 0.2 |
| walls | 2 |
| top bottom | 4 / 3 |
| infill | 10% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~8 h (incl. ~140 colour changes) |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 04`.
