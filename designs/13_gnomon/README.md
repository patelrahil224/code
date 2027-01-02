# 13 · GNOMON

*The clock as light and shadow.*

![GNOMON render](render.png)

| Up close | In a room |
|---|---|
| ![GNOMON close-up](detail.jpg) | ![GNOMON in a room](room.jpg) |

## Concept
- **Analogy:** sundial and brise-soleil fins. *Hours* = 12 tall blades whose
  shadows sweep the wall, *centre* = the eye of the turbine.
- **Form:** sixty blades sweep out of the hub like a turbine and rise into sails
  at the rim; the twelve hour blades tower to 23 mm. They stand on an apricot
  floor that is mostly seen as reflected light, so the white blades glow from
  within (TRIZ 15, *Dynamics*, borrowed from the sun).
- **Palette:** warm white blades, apricot floor, charcoal hands.

**Methods used:** Sundial / brise-soleil · Colour by reflected light (hidden apricot floor) · TRIZ 15 Dynamics · Turbine sweep, cosine-sharpened heights

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/floor.stl` | body | ![#F08A3C](https://placehold.co/14x14/F08A3C/F08A3C.png) `#F08A3C` | PLA Matte Mandarin Orange | 1 |
| `stl/blades.stl` | body | ![#F8F2E7](https://placehold.co/14x14/F8F2E7/F8F2E7.png) `#F8F2E7` | PLA Matte Ivory White | 2 |
| `stl/hour.stl` | hour hand (54 mm) | ![#2B2522](https://placehold.co/14x14/2B2522/2B2522.png) `#2B2522` | PLA Matte Charcoal | — |
| `stl/minute.stl` | minute hand (82 mm) | ![#2B2522](https://placehold.co/14x14/2B2522/2B2522.png) `#2B2522` | PLA Matte Charcoal | — |
| `stl/second.stl` | second hand (82 mm) | ![#F08A3C](https://placehold.co/14x14/F08A3C/F08A3C.png) `#F08A3C` | PLA Matte Mandarin Orange | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`13_gnomon.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. floor + blades are one object; a single filament change at z = 3 mm. |
| layer height | 0.2 |
| walls | 4 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~9 h |
| tip | Hang it beside a window or under a wall-washer lamp: the shadows sweep across the day. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 13`.
