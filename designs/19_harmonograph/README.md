# 19 · HARMONOGRAPH

*The clock as a pendulum's drawing.*

![HARMONOGRAPH render](render.png)

## Concept
- **Analogy:** a decaying harmonograph trace. *Hours* = 12 nodes where the curve
  crosses itself on the outer orbit.
- **Form:** a single continuous 1.6 mm wire-line (damped Lissajous, ratio 12:11
  with slow decay) drawn as an openwork relief on a thin transparent backing
  disc. Printed in one colour, so the line seems to float on the wall.
- **Palette:** black line on clear PETG (or white backing), white hands.

**Methods used:** Physics / kinetic art: rotary harmonograph · Beat frequency = 12 lobes = hours · Detune → precession weave · Openwork single line (ma)

## Parts
Outline ≈ 232 × 232 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/line.stl` | body | ![#141414](https://placehold.co/14x14/141414/141414.png) `#141414` | PLA Matte Charcoal / Black | 1 |
| `stl/hour.stl` | hour hand (58 mm) | ![#B48A4A](https://placehold.co/14x14/B48A4A/B48A4A.png) `#B48A4A` | PLA Silk Bronze | — |
| `stl/minute.stl` | minute hand (92 mm) | ![#B48A4A](https://placehold.co/14x14/B48A4A/B48A4A.png) `#B48A4A` | PLA Silk Bronze | — |
| `stl/second.stl` | second hand (96 mm) | ![#D2381F](https://placehold.co/14x14/D2381F/D2381F.png) `#D2381F` | PLA Red (optional) | — |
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
