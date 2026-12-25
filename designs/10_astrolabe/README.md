# 10 · ASTROLABE

*The clock as an instrument.*

![ASTROLABE render](render.png)

## Concept
- **Analogy:** an astrolabe and orrery. *Hour hand* = a sun disc on a pierced
  arm, *minute hand* = a crescent moon, *dial* = the tympan.
- **Form:** nested stand-off rings (mater, limb with 72 graduations, pierced
  rete with star pointers). The tympan has almucantar-like arcs (TRIZ 7,
  *Nesting*).
- **Palette:** antique brass / bronze PLA, a dark-blue tympan.

**Methods used:** Astronomy: astrolabe mater / tympan / rete · TRIZ 7 Nesting (stacked instrument layers) · Sun & moon hands (orrery analogy) · Roman numerals engraved on the limb

## Parts
Outline ≈ 236 × 252 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/mater.stl` | body | ![#B08D57](https://placehold.co/14x14/B08D57/B08D57.png) `#B08D57` | PLA Silk Bronze / Antique Brass | 1 |
| `stl/tympan.stl` | body | ![#1C2B4A](https://placehold.co/14x14/1C2B4A/1C2B4A.png) `#1C2B4A` | PLA Matte Dark Blue | 2 |
| `stl/rete.stl` | body | ![#C9A45C](https://placehold.co/14x14/C9A45C/C9A45C.png) `#C9A45C` | PLA Silk Gold (separate print, glued) | — |
| `stl/hour.stl` | hour hand (62 mm) | ![#D4AF37](https://placehold.co/14x14/D4AF37/D4AF37.png) `#D4AF37` | PLA Silk Gold | — |
| `stl/minute.stl` | minute hand (90 mm) | ![#D9D9D9](https://placehold.co/14x14/D9D9D9/D9D9D9.png) `#D9D9D9` | PLA Silk Silver | — |
| `stl/second.stl` | second hand (92 mm) | ![#D4AF37](https://placehold.co/14x14/D4AF37/D4AF37.png) `#D4AF37` | PLA Silk Gold (optional) | — |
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
