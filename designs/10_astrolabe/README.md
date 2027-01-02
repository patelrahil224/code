# 10 · ASTROLABE

*The clock as an instrument.*

![ASTROLABE render](render.png)

| Up close | In a room |
|---|---|
| ![ASTROLABE close-up](detail.jpg) | ![ASTROLABE in a room](room.jpg) |

## Concept
- **Analogy:** an astrolabe and orrery. *Hour hand* = a sun disc on a pierced
  arm, *minute hand* = a crescent moon, *dial* = the tympan.
- **Form:** nested stand-off rings: mater, limb with 72 graduations and Roman
  hours as a flush dark inlay, and a pierced rete whose star pointers are
  tendrils growing out of the ecliptic ring, all curling the same way round
  (mirrored pairs read as a face). The tympan has almucantar-like arcs (TRIZ 7,
  *Nesting*).
- **Palette:** silk gold and bronze on a dark-blue tympan, silver moon hand.

**Methods used:** Astronomy: astrolabe mater / tympan / rete · TRIZ 7 Nesting (stacked instrument layers) · Sun & moon hands (orrery analogy) · Roman numerals engraved on the limb

## Parts
Outline ≈ 236 × 252 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/mater.stl` | body | ![#C79A4E](https://placehold.co/14x14/C79A4E/C79A4E.png) `#C79A4E` | PLA Silk Gold / Bronze | 1 |
| `stl/tympan.stl` | body | ![#1B2D55](https://placehold.co/14x14/1B2D55/1B2D55.png) `#1B2D55` | PLA Matte Dark Blue | 2 |
| `stl/rete.stl` | body | ![#E2BC68](https://placehold.co/14x14/E2BC68/E2BC68.png) `#E2BC68` | PLA Silk Gold | 3 |
| `stl/marks.stl` | body | ![#1B2D55](https://placehold.co/14x14/1B2D55/1B2D55.png) `#1B2D55` | PLA Matte Dark Blue | 2 |
| `stl/hour.stl` | hour hand (62 mm) | ![#E8C468](https://placehold.co/14x14/E8C468/E8C468.png) `#E8C468` | PLA Silk Gold | — |
| `stl/minute.stl` | minute hand (90 mm) | ![#E3E5E8](https://placehold.co/14x14/E3E5E8/E3E5E8.png) `#E3E5E8` | PLA Silk Silver | — |
| `stl/second.stl` | second hand (92 mm) | ![#E8C468](https://placehold.co/14x14/E8C468/E8C468.png) `#E8C468` | PLA Silk Gold | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`10_astrolabe.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | mater + tympan: face up, one object two parts (AMS). The throne at 12 makes the outline 236 × 252 mm — it fits a 256 mm bed. rete: separate flat print in silk gold, glued on the tympan. |
| layer height | 0.16 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 15% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~7 h + 1 h rete |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 10`.
