# 11 · NIGHTINGALE

*The clock as a dataset.*

![NIGHTINGALE render](render.png)

| Up close | In a room |
|---|---|
| ![NIGHTINGALE close-up](detail.jpg) | ![NIGHTINGALE in a room](room.jpg) |

## Concept
- **Analogy:** Florence Nightingale's polar-area "rose" diagram. *Hours* = 12
  equal-angle wedges whose radius grows hour by hour, so the silhouette is the
  data.
- **Form:** 12 wedge plates with r(h) = 62 · 1.072^h mm. They step up in height
  with each hour and are separated by 1.5 mm gaps. The outline spirals like a
  nautilus.
- **Palette:** the colours of one sky, dawn to night: saffron → orange → scarlet →
  plum (4 AMS tints), ivory hands.

**Methods used:** Data visualisation: Nightingale polar-area rose · Growth series r = 62·1.072^h (outline = data) · Single-hue sequential palette (4 AMS tints) · Hand overruns the chart: time exceeds the data

## Parts
Outline ≈ 192 × 228 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/tint1.stl` | body | ![#F3B562](https://placehold.co/14x14/F3B562/F3B562.png) `#F3B562` | PLA Matte Mandarin / Saffron | 1 |
| `stl/tint2.stl` | body | ![#EA7A3C](https://placehold.co/14x14/EA7A3C/EA7A3C.png) `#EA7A3C` | PLA Matte Mandarin Orange | 2 |
| `stl/tint3.stl` | body | ![#C23A38](https://placehold.co/14x14/C23A38/C23A38.png) `#C23A38` | PLA Matte Scarlet Red | 3 |
| `stl/tint4.stl` | body | ![#5A1E38](https://placehold.co/14x14/5A1E38/5A1E38.png) `#5A1E38` | PLA Matte Plum | 4 |
| `stl/hour.stl` | hour hand (52 mm) | ![#FBF3E4](https://placehold.co/14x14/FBF3E4/FBF3E4.png) `#FBF3E4` | PLA Matte Ivory White | — |
| `stl/minute.stl` | minute hand (96 mm) | ![#FBF3E4](https://placehold.co/14x14/FBF3E4/FBF3E4.png) `#FBF3E4` | PLA Matte Ivory White | — |
| `stl/second.stl` | second hand (100 mm) | ![#2A1420](https://placehold.co/14x14/2A1420/2A1420.png) `#2A1420` | PLA Matte Charcoal | — |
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
