# 17 · TYPECROP

*The clock as a poster.*

![TYPECROP render](render.png)

| Up close | In a room |
|---|---|
| ![TYPECROP close-up](detail.jpg) | ![TYPECROP in a room](room.jpg) |

## Concept
- **Analogy:** Swiss International-style posters. Numerals are cropped by the
  edge, so the *frame* does the composition.
- **Form:** a square plate with huge numerals 12, 3, 6, 9 (bold sans), each
  running off its edge. They are inset as separate colour bodies, flush with
  the face (AMS inlay). The other hours are tiny dots.
- **Palette:** paper white, black numerals, one red "12".

**Methods used:** Swiss / International Typographic Style · Cropping as composition (frame does the work) · Flush AMS inlay type · One red accent

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/paper.stl` | body | ![#F3F0E8](https://placehold.co/14x14/F3F0E8/F3F0E8.png) `#F3F0E8` | PLA Matte Ivory / Paper White | 1 |
| `stl/ink.stl` | body | ![#161616](https://placehold.co/14x14/161616/161616.png) `#161616` | PLA Matte Charcoal | 2 |
| `stl/red.stl` | body | ![#E1251B](https://placehold.co/14x14/E1251B/E1251B.png) `#E1251B` | PLA Matte Scarlet Red | 3 |
| `stl/hour.stl` | hour hand (62 mm) | ![#161616](https://placehold.co/14x14/161616/161616.png) `#161616` | PLA Matte Charcoal | — |
| `stl/minute.stl` | minute hand (96 mm) | ![#161616](https://placehold.co/14x14/161616/161616.png) `#161616` | PLA Matte Charcoal | — |
| `stl/second.stl` | second hand (100 mm) | ![#E1251B](https://placehold.co/14x14/E1251B/E1251B.png) `#E1251B` | PLA Red (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`17_typecrop.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Best: FACE DOWN on a textured or smooth PEI plate — the inlay is then the first 1 mm, the face is perfectly flat and purge is minimal. (Mirror nothing: Bambu Studio 'lay on face' handles it.) |
| layer height | 0.2 |
| walls | 2 |
| top bottom | 5 / 4 |
| infill | 15% grid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~4.5 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 17`.
