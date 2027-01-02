# 16 · DISSONANCE

*The clock as two rhythms.*

![DISSONANCE render](render.png)

| Up close | In a room |
|---|---|
| ![DISSONANCE close-up](detail.jpg) | ![DISSONANCE in a room](room.jpg) |

## Concept
- **Analogy:** girih / Penrose tenfold order (Darb-i Imam, 1453) against the
  twelvefold order of time.
- **Form:** a Penrose P3 rhomb tiling (thick and thin rhombs in two heights). A
  12-fold index ring floats over it. Where the two symmetries nearly agree
  (12, 6) the indices are longer. The tension is the subject.
- **Palette:** lapis + turquoise rhombs, gold index ring.

**Methods used:** Islamic girih / Penrose P3 quasicrystal (Lu & Steinhardt 2007) · Robinson-triangle deflation · 10-fold vs 12-fold symmetry: agreement only at 12 and 6 · Inlay with gold grout (Composite)

## Parts
Outline ≈ 236 × 236 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/gold.stl` | body | ![#D9A441](https://placehold.co/14x14/D9A441/D9A441.png) `#D9A441` | PLA Silk Gold | 1 |
| `stl/lapis.stl` | body | ![#1D3C8C](https://placehold.co/14x14/1D3C8C/1D3C8C.png) `#1D3C8C` | PLA Matte Marine Blue | 2 |
| `stl/turquoise.stl` | body | ![#2BA3A0](https://placehold.co/14x14/2BA3A0/2BA3A0.png) `#2BA3A0` | PLA Matte Turquoise | 3 |
| `stl/hour.stl` | hour hand (58 mm) | ![#FBF3E0](https://placehold.co/14x14/FBF3E0/FBF3E0.png) `#FBF3E0` | PLA Matte Ivory White | — |
| `stl/minute.stl` | minute hand (88 mm) | ![#FBF3E0](https://placehold.co/14x14/FBF3E0/FBF3E0.png) `#FBF3E0` | PLA Matte Ivory White | — |
| `stl/second.stl` | second hand (92 mm) | ![#D9A441](https://placehold.co/14x14/D9A441/D9A441.png) `#D9A441` | PLA Silk Gold | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`16_dissonance.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up, 3 parts one object (AMS 1–3). Colour changes start at z = 1.8. |
| layer height | 0.2 |
| walls | 2 |
| top bottom | 4 / 3 |
| infill | 15% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~6 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 16`.
