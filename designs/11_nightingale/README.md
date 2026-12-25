# 11 · NIGHTINGALE

*The clock as a dataset.*

![NIGHTINGALE render](render.png)

## Concept
- **Analogy:** Florence Nightingale's polar-area "rose" diagram. *Hours* = 12
  equal-angle wedges whose radius grows hour by hour, so the silhouette is the
  data.
- **Form:** 12 wedge plates with r(h) = 62 · 1.072^h mm. They step up in height
  with each hour and are separated by 1.5 mm gaps. The outline spirals like a
  nautilus.
- **Palette:** a single-hue gradient (4 AMS tints) from pale to deep teal.

**Methods used:** Data visualisation: Nightingale polar-area rose · Growth series r = 62·1.072^h (outline = data) · Single-hue sequential palette (4 AMS tints) · Hand overruns the chart: time exceeds the data

## Parts
Outline ≈ 192 × 228 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/tint1.stl` | body | ![#CFE8E4](https://placehold.co/14x14/CFE8E4/CFE8E4.png) `#CFE8E4` | PLA Matte Ice Blue / Mint | 1 |
| `stl/tint2.stl` | body | ![#7FC1B8](https://placehold.co/14x14/7FC1B8/7FC1B8.png) `#7FC1B8` | PLA Matte Aqua | 2 |
| `stl/tint3.stl` | body | ![#2E8C84](https://placehold.co/14x14/2E8C84/2E8C84.png) `#2E8C84` | PLA Matte Teal | 3 |
| `stl/tint4.stl` | body | ![#0F4C4A](https://placehold.co/14x14/0F4C4A/0F4C4A.png) `#0F4C4A` | PLA Matte Dark Green/Teal | 4 |
| `stl/hour.stl` | hour hand (50 mm) | ![#1A1A1A](https://placehold.co/14x14/1A1A1A/1A1A1A.png) `#1A1A1A` | PLA Black | — |
| `stl/minute.stl` | minute hand (96 mm) | ![#1A1A1A](https://placehold.co/14x14/1A1A1A/1A1A1A.png) `#1A1A1A` | PLA Black | — |
| `stl/second.stl` | second hand (100 mm) | ![#E4572E](https://placehold.co/14x14/E4572E/E4572E.png) `#E4572E` | PLA Orange (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`11_nightingale.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Four parts, one object (AMS 1–4). The darkest tint is also the 1.8 mm base, so the gaps between wedges read as dark lines. |
| layer height | 0.2 (0.08–0.12 near the top with variable layer height so the 0.18 mm steps between wedges are resolved) |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 15% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~5 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 11`.
