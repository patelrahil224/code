# 18 · NAUTILUS

*The clock as growth by proportion.*

![NAUTILUS render](render.png)

| Up close | In a room |
|---|---|
| ![NAUTILUS close-up](detail.jpg) | ![NAUTILUS in a room](room.jpg) |

## Concept
- **Analogy:** the chambered nautilus. *Centre* = the pole of the spiral (the shaft),
  *hours* = the septa.
- **Form:** the outline grows 1.33 per quarter turn, as measured shells do; the
  golden-spiral nautilus is a myth. Bowed septa fall on the hour angles in every
  whorl. Each chamber is a pillow of three steps set in a dark shell.
- **Palette:** pearl → apricot → coral from the youngest chamber inward, in a
  dark umber shell.

**Methods used:** Measured nautilus growth (×1.33 per quarter turn) · Septa on the hour angles, self-similar · TRIZ 4 Asymmetry · Tonal gradient by age

## Parts
Outline ≈ 206 × 150 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/shell.stl` | body | ![#33201D](https://placehold.co/14x14/33201D/33201D.png) `#33201D` | PLA Matte Dark Chocolate | 1 |
| `stl/pearl.stl` | body | ![#F5E7D0](https://placehold.co/14x14/F5E7D0/F5E7D0.png) `#F5E7D0` | PLA Matte Ivory White | 2 |
| `stl/apricot.stl` | body | ![#EFA566](https://placehold.co/14x14/EFA566/EFA566.png) `#EFA566` | PLA Matte Apricot / Mandarin | 3 |
| `stl/coral.stl` | body | ![#CC4F38](https://placehold.co/14x14/CC4F38/CC4F38.png) `#CC4F38` | PLA Matte Terracotta / Scarlet | 4 |
| `stl/hour.stl` | hour hand (54 mm) | ![#33201D](https://placehold.co/14x14/33201D/33201D.png) `#33201D` | PLA Matte Dark Chocolate | — |
| `stl/minute.stl` | minute hand (90 mm) | ![#33201D](https://placehold.co/14x14/33201D/33201D.png) `#33201D` | PLA Matte Dark Chocolate | — |
| `stl/second.stl` | second hand (92 mm) | ![#EFA566](https://placehold.co/14x14/EFA566/EFA566.png) `#EFA566` | PLA Matte Apricot / Mandarin | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`18_nautilus.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Four parts, one object. |
| layer height | 0.16 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 15% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~8 h |
| balance | The shell is asymmetric: hang it from the keyhole foot nearest the top of the silhouette, or add a 20 g coin in the large chamber back pocket to level it. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 18`.
