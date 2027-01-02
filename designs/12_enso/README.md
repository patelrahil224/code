# 12 · ENSŌ

*The clock as a single breath.*

![ENSŌ render](render.png)

| Up close | In a room |
|---|---|
| ![ENSŌ close-up](detail.jpg) | ![ENSŌ in a room](room.jpg) |

## Concept
- **Analogy:** a Zen brush circle. *Twelve* = the gap where the brush lifted.
  There are no other markers (Rams: as little design as possible).
- **Form:** one stroke on a deckle-edged sheet, simulated bristle by bristle.
  Twenty-six bristles start loaded and run dry one after another, so the stroke
  lands solid, streaks halfway round and ends in a few hairs. Bristle ridges
  stand 0.5 mm on the ink; a few drops are flung off at the start and the end.
- **Palette:** sumi black on washi white, a vermilion seal (hanko) and seconds
  hand.

**Methods used:** Zen ensō (one breath, one stroke) · Bristle-by-bristle dry-brush simulation · Ma: the gap is twelve o'clock · TRIZ 2 Taking out (no markers)

## Parts
Outline ≈ 238 × 238 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/paper.stl` | body | ![#F3ECDD](https://placehold.co/14x14/F3ECDD/F3ECDD.png) `#F3ECDD` | PLA Matte Ivory White | 1 |
| `stl/ink.stl` | body | ![#16130F](https://placehold.co/14x14/16130F/16130F.png) `#16130F` | PLA Basic Black | 2 |
| `stl/seal.stl` | body | ![#CF3520](https://placehold.co/14x14/CF3520/CF3520.png) `#CF3520` | PLA Matte Scarlet Red | 3 |
| `stl/hour.stl` | hour hand (46 mm) | ![#16130F](https://placehold.co/14x14/16130F/16130F.png) `#16130F` | PLA Basic Black | — |
| `stl/minute.stl` | minute hand (74 mm) | ![#16130F](https://placehold.co/14x14/16130F/16130F.png) `#16130F` | PLA Basic Black | — |
| `stl/second.stl` | second hand (78 mm) | ![#CF3520](https://placehold.co/14x14/CF3520/CF3520.png) `#CF3520` | PLA Matte Scarlet Red | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`12_enso.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. paper + ink + seal are one object. |
| layer height | 0.2 (try 0.28 for a visible 'brush grain') |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 15% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~7 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 12`.
