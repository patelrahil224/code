# 19 · HARMONOGRAPH

*The clock as a pendulum's drawing.*

![HARMONOGRAPH render](render.png)

| Up close | In a room |
|---|---|
| ![HARMONOGRAPH close-up](detail.jpg) | ![HARMONOGRAPH in a room](room.jpg) |

## Concept
- **Analogy:** a decaying harmonograph trace. *Hours* = 12 nodes where the curve
  crosses itself on the outer orbit.
- **Form:** a single continuous 1.7 mm line (two-pendulum rotary harmonograph,
  twelve beats per turn, slow decay) as openwork around a small medallion. It
  starts where it first crosses itself, so there is no loose end.
- **Palette:** silk copper, ivory hands; it wants a dark wall.

**Methods used:** Physics / kinetic art: rotary harmonograph · Beat frequency = 12 lobes = hours · Detune → precession weave · Openwork single line (ma)

## Parts
Outline ≈ 232 × 232 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/line.stl` | body | ![#CF8A52](https://placehold.co/14x14/CF8A52/CF8A52.png) `#CF8A52` | PLA Silk Copper | 1 |
| `stl/hour.stl` | hour hand (58 mm) | ![#F6EEDC](https://placehold.co/14x14/F6EEDC/F6EEDC.png) `#F6EEDC` | PLA Matte Ivory White | — |
| `stl/minute.stl` | minute hand (92 mm) | ![#F6EEDC](https://placehold.co/14x14/F6EEDC/F6EEDC.png) `#F6EEDC` | PLA Matte Ivory White | — |
| `stl/second.stl` | second hand (96 mm) | ![#F6EEDC](https://placehold.co/14x14/F6EEDC/F6EEDC.png) `#F6EEDC` | PLA Matte Ivory White | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`19_harmonograph.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Flat, single colour. The line is 1.8 mm wide (4 lines at 0.45): set 'Wall generator: Arachne' so it prints as continuous perimeters. |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 3 / 3 |
| infill | 100% (it is all wall anyway) |
| supports | none |
| brim | 5 mm brim recommended — long thin line, lots of edge |
| hands | 0.12 mm, 100% |
| time estimate | ~3 h |
| variation | Edit A, B, DET, TURNS in tools/gen_harmonograph.py: DET = 0 gives a crisp 12-petal rose; 0.1 a dense weave. |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 19`.
