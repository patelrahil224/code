# 02 · KINTSUGI

*The clock as a repaired heirloom.*

![KINTSUGI render](render.png)

## Concept
- **Analogy:** a broken bowl mended with gold. *Hours* = 12 shard seeds,
  *centre* = the impact point.
- **Form:** a Voronoi fracture seeded so the shards radiate from the centre.
  Each shard is a separate raised plate, slightly tilted (wabi-sabi). The gold
  seam layer shows through the cracks (TRIZ 1, *Segmentation*; 40, *Composite*).
- **Palette:** charcoal "stoneware" shards on a gold (silk PLA) underlayer.

**Methods used:** Kintsugi / wabi-sabi / shibui · Voronoi fracture (impact-radial seeds) · TRIZ 1 Segmentation · TRIZ 40 Composite

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/shards.stl` | body | ![#2E2C2B](https://placehold.co/14x14/2E2C2B/2E2C2B.png) `#2E2C2B` | PLA Matte Charcoal (or Marble/Stone PLA) | 1 |
| `stl/gold.stl` | body | ![#B8892A](https://placehold.co/14x14/B8892A/B8892A.png) `#B8892A` | PLA Silk Gold | 2 |
| `stl/hour.stl` | hour hand (62 mm) | ![#B8892A](https://placehold.co/14x14/B8892A/B8892A.png) `#B8892A` | PLA Silk Gold | — |
| `stl/minute.stl` | minute hand (90 mm) | ![#B8892A](https://placehold.co/14x14/B8892A/B8892A.png) `#B8892A` | PLA Silk Gold | — |
| `stl/second.stl` | second hand (92 mm) | ![#EEE7D8](https://placehold.co/14x14/EEE7D8/EEE7D8.png) `#EEE7D8` | PLA Ivory (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`02_kintsugi.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Load shards + gold as one object with two parts; gold = AMS slot 2. The colour change happens once at z = 2.0 except inside the 12 hour bars. |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 (ironing on top surfaces for a glazed look) |
| infill | 15% gyroid |
| supports | none |
| hands | 0.12 mm, 100% infill, silk gold; print flat |
| time estimate | ~7 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 02`.
