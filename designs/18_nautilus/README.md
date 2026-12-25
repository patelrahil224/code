# 18 · NAUTILUS

*The clock as growth by proportion.*

![NAUTILUS render](render.png)

## Concept
- **Analogy:** a golden spiral and the chambered nautilus. *Centre* = the
  spiral's eye (the shaft), *hours* = the septa.
- **Form:** an outline built from golden-ratio quarter-circle chambers. Septum
  walls are curved ridges, and each chamber is recessed to a different depth.
  The shaft sits in the eye, so the hands sweep over an asymmetric silhouette.
- **Palette:** pearl white chambers, tiger-stripe bronze septa.

**Methods used:** Golden logarithmic spiral (×φ per quarter turn) · Biomimicry: chambered nautilus septa · Hours repeat at every scale (self-similarity) · Asymmetric silhouette around a true pole

## Parts
Outline ≈ 206 × 150 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/shell.stl` | body | ![#F2EAE0](https://placehold.co/14x14/F2EAE0/F2EAE0.png) `#F2EAE0` | PLA Silk/Satin Pearl White | 1 |
| `stl/septa.stl` | body | ![#9A6B3F](https://placehold.co/14x14/9A6B3F/9A6B3F.png) `#9A6B3F` | PLA Silk Bronze / Copper | 2 |
| `stl/hour.stl` | hour hand (56 mm) | ![#3B2A1E](https://placehold.co/14x14/3B2A1E/3B2A1E.png) `#3B2A1E` | PLA Dark Brown | — |
| `stl/minute.stl` | minute hand (92 mm) | ![#3B2A1E](https://placehold.co/14x14/3B2A1E/3B2A1E.png) `#3B2A1E` | PLA Dark Brown | — |
| `stl/second.stl` | second hand (96 mm) | ![#9A6B3F](https://placehold.co/14x14/9A6B3F/9A6B3F.png) `#9A6B3F` | PLA Silk Copper (optional) | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`18_nautilus.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up, shell + septa one object (AMS 1/2). |
| layer height | 0.16 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 15% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~4 h |
| balance | The shell is asymmetric: hang it from the keyhole foot nearest the top of the silhouette, or add a 20 g coin in the large chamber back pocket to level it. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 18`.
