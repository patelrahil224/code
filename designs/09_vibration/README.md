# 09 · VIBRATION

*The clock as an optical event.*

![VIBRATION render](render.png)

| Up close | In a room |
|---|---|
| ![VIBRATION close-up](detail.jpg) | ![VIBRATION in a room](room.jpg) |

## Concept
- **Analogy:** a Soto vibration piece. *Hours* = the 12 lobes of the moiré figure.
- **Form:** a back plate with 180 straight rays and a grille with 180 bent rays
  3.7 mm in front of it (TRIZ 17, *Another dimension*). The bend is 7° of twist
  plus a twelve-lobed ripple, so the moiré settles into scalloped rings whose
  lobes sit on the hours. Walk past and they crawl.
- **Palette:** black plate, white rays and grille, red hands and hour pins.

**Methods used:** Kinetic / Op art (Jesús Rafael Soto, Bridget Riley) · Moiré of two ray fields, phase-tuned to 12 lobes · TRIZ 17 Another dimension (parallax)

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 9 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/plate.stl` | body | ![#141414](https://placehold.co/14x14/141414/141414.png) `#141414` | PLA Matte Charcoal | 1 |
| `stl/rays.stl` | body | ![#F5F5F2](https://placehold.co/14x14/F5F5F2/F5F5F2.png) `#F5F5F2` | PLA Matte Ivory White | 2 |
| `stl/grille.stl` | body | ![#F5F5F2](https://placehold.co/14x14/F5F5F2/F5F5F2.png) `#F5F5F2` | PLA Matte Ivory White (separate plate) | 2 |
| `stl/pins.stl` | body | ![#E3221B](https://placehold.co/14x14/E3221B/E3221B.png) `#E3221B` | PLA Matte Scarlet Red | 3 |
| `stl/hour.stl` | hour hand (56 mm) | ![#E3221B](https://placehold.co/14x14/E3221B/E3221B.png) `#E3221B` | PLA Matte Scarlet Red | — |
| `stl/minute.stl` | minute hand (96 mm) | ![#E3221B](https://placehold.co/14x14/E3221B/E3221B.png) `#E3221B` | PLA Matte Scarlet Red | — |
| `stl/second.stl` | second hand (100 mm) | ![#141414](https://placehold.co/14x14/141414/141414.png) `#141414` | PLA Matte Charcoal | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`09_vibration.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | plate + rings: face up, one object, 2 parts (AMS). grille: separate print, flat (it is a 1.5 mm sheet) — it drops onto the 12 locating pegs; a dot of CA on 4 pegs. |
| layer height | 0.2 plate / 0.12 grille |
| walls | 2 |
| top bottom | 4 / 4 |
| infill | 15% gyroid (plate), 100% (grille) |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~6 h + 1.5 h |
| assembly | Stack: movement → plate (hollow platform) → grille hub → washer + nut. Material at the shaft = 1.5 platform roof + 1.5 grille = 3.0 mm. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 09`.
