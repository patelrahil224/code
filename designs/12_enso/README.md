# 12 · ENSŌ

*The clock as a single breath.*

![ENSŌ render](render.png)

## Concept
- **Analogy:** a Zen brush circle. *Twelve* = the gap where the brush lifted.
  There are no other markers (Rams: as little design as possible).
- **Form:** a ring of varying width and height that swells like a loaded brush
  and frays into dry-brush "bristle" tails near the gap. The hub floats on three
  thin spokes printed in the wall colour (they disappear).
- **Palette:** sumi black ensō, a vermilion seal (hanko) square at 5 o'clock.

**Methods used:** Japanese aesthetics: ensō, ma, wabi-sabi · Rams: as little design as possible (no indices) · The gap is the marker (TRIZ 2 Taking out) · Brush dynamics modelled as width/height functions

## Parts
Outline ≈ 232 × 238 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/ink.stl` | body | ![#141414](https://placehold.co/14x14/141414/141414.png) `#141414` | PLA Matte Charcoal / Ink Black | 1 |
| `stl/spokes.stl` | body | ![#ECE8E0](https://placehold.co/14x14/ECE8E0/ECE8E0.png) `#ECE8E0` | PLA in your WALL colour (they vanish) | 2 |
| `stl/seal.stl` | body | ![#D2381F](https://placehold.co/14x14/D2381F/D2381F.png) `#D2381F` | PLA Matte Vermilion / Scarlet | 3 |
| `stl/hour.stl` | hour hand (54 mm) | ![#141414](https://placehold.co/14x14/141414/141414.png) `#141414` | PLA Matte Black | — |
| `stl/minute.stl` | minute hand (80 mm) | ![#141414](https://placehold.co/14x14/141414/141414.png) `#141414` | PLA Matte Black | — |
| `stl/second.stl` | second hand (84 mm) | ![#D2381F](https://placehold.co/14x14/D2381F/D2381F.png) `#D2381F` | PLA Vermilion (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`12_enso.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. ink + spokes + seal as one object, 3 parts. The spokes join the stroke's underside; the seal nests into a cut-out in the stroke. |
| layer height | 0.2 (try 0.28 for a visible 'brush grain') |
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
preview). Rebuild everything with `python3 tools/build.py 12`.
