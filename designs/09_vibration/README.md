# 09 · VIBRATION

*The clock as an optical event.*

![VIBRATION render](render.png)

## Concept
- **Analogy:** a Soto vibration piece. *Hours* = 12 nodes where the moiré
  fringes converge.
- **Form:** a back disc of concentric rings, plus a radial-line grille floating
  6 mm in front of it on 12 posts (TRIZ 17, *Another dimension*). Walk past
  the clock and the field shimmers.
- **Palette:** black back, white grille, red seconds.

**Methods used:** Op / kinetic art (Soto vibration, Riley) · Moiré: concentric field vs radial grille with parallax gap · TRIZ 17 Another dimension · Black/white + one signal red

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 9 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/plate.stl` | body | ![#141414](https://placehold.co/14x14/141414/141414.png) `#141414` | PLA Matte Black | 1 |
| `stl/rings.stl` | body | ![#F5F5F2](https://placehold.co/14x14/F5F5F2/F5F5F2.png) `#F5F5F2` | PLA Matte White | 2 |
| `stl/grille.stl` | body | ![#F5F5F2](https://placehold.co/14x14/F5F5F2/F5F5F2.png) `#F5F5F2` | PLA Matte White (separate print) | — |
| `stl/hour.stl` | hour hand (60 mm) | ![#F5F5F2](https://placehold.co/14x14/F5F5F2/F5F5F2.png) `#F5F5F2` | PLA Matte White | — |
| `stl/minute.stl` | minute hand (96 mm) | ![#F5F5F2](https://placehold.co/14x14/F5F5F2/F5F5F2.png) `#F5F5F2` | PLA Matte White | — |
| `stl/second.stl` | second hand (100 mm) | ![#E10600](https://placehold.co/14x14/E10600/E10600.png) `#E10600` | PLA Red | — |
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
