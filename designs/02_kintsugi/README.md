# 02 · KINTSUGI

*The clock as a repaired heirloom.*

![KINTSUGI render](render.png)

| Up close | In a room |
|---|---|
| ![KINTSUGI close-up](detail.jpg) | ![KINTSUGI in a room](room.jpg) |

## Concept
- **Analogy:** a broken bowl mended with gold. *Hours* = 12 gold drops on the rim,
  *centre* = the quiet side of the dish; the blow landed elsewhere.
- **Form:** a shallow glazed dish with a coved rim, broken by one off-centre
  blow. Shards are small near the blow and large far from it, and one noise
  field bends every crack. The gold is raised 0.5 mm like real lacquer and pools
  where cracks meet (TRIZ 1, *Segmentation*; 40, *Composite*). Two shards are
  *yobitsugi*: called in from another vessel.
- **Palette:** indigo glaze, two celadon shards, silk gold, porcelain hands.

**Methods used:** Kintsugi / yobitsugi (called-in shards) · Wabi-sabi, shibui · Impact fracture (Voronoi, noise-bent cracks) · TRIZ 1 Segmentation · 40 Composite

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/shards.stl` | body | ![#17283F](https://placehold.co/14x14/17283F/17283F.png) `#17283F` | PLA Silk / Glossy Dark Blue | 1 |
| `stl/patch.stl` | body | ![#A9C4B4](https://placehold.co/14x14/A9C4B4/A9C4B4.png) `#A9C4B4` | PLA Matte Pale Green (celadon) | 2 |
| `stl/gold.stl` | body | ![#D9A441](https://placehold.co/14x14/D9A441/D9A441.png) `#D9A441` | PLA Silk Gold | 3 |
| `stl/hour.stl` | hour hand (60 mm) | ![#F3ECDD](https://placehold.co/14x14/F3ECDD/F3ECDD.png) `#F3ECDD` | PLA Matte Ivory White | — |
| `stl/minute.stl` | minute hand (88 mm) | ![#F3ECDD](https://placehold.co/14x14/F3ECDD/F3ECDD.png) `#F3ECDD` | PLA Matte Ivory White | — |
| `stl/second.stl` | second hand (90 mm) | ![#D9A441](https://placehold.co/14x14/D9A441/D9A441.png) `#D9A441` | PLA Silk Gold | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`02_kintsugi.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Three parts, one object: the gold body is the dish, the shards are a 1.2 mm glaze skin on top of it. |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 (ironing on top surfaces for a glazed look) |
| infill | 15% gyroid |
| supports | none |
| hands | 0.12 mm, 100% infill, silk gold; print flat |
| time estimate | ~10 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 02`.
