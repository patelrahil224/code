# 03 · RIPPLE

![RIPPLE](render.png)

| Up close | In a room |
|---|---|
| ![RIPPLE close-up](detail.jpg) | ![RIPPLE in a room](room.jpg) |

**The panel as two stones dropped into a still pond.** One-second read: *"ripples in water"*. 246 × 196 mm on the wall.

## Concept
- **Frame:** the panel as **two stones dropped into a still pond**.
- **Analogy:** wave physics. Stones → two point sources; rings → iso-bands of the summed wave; calm water → the pebble-shaped outline with no frame.
- **Rule:** h = cos(k·r₁)·e^(−r₁/λ) + 0.8·cos(k·r₂)·e^(−r₂/λ), quantised into 4 terraces of 1.6 mm (marching squares).
- **Discipline:** Japanese/Scandinavian calm; generous empty water. **SCAMPER Combine:** two sources, so the rings interfere instead of repeating.
- **Palette:** four cool tones, deep ink → ice: #10304F, #2F77A6, #8FCBDD, #F4F8F6.
- **One-second read:** "ripples in water."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/base.stl` | panel | AMS 1 | `#10304F` | PLA Matte Dark Blue | 246 × 196 × 8.0 | 324.6 |
| `stl/t1.stl` | panel | AMS 2 | `#2F77A6` | PLA Matte Marine / Steel Blue | 242 × 192 × 1.6 | 36.2 |
| `stl/t2.stl` | panel | AMS 3 | `#8FCBDD` | PLA Matte Sky / Ice Blue | 240 × 192 × 1.6 | 22.1 |
| `stl/t3.stl` | panel | AMS 4 | `#F4F8F6` | PLA Matte Ivory / Bone White | 234 × 192 × 1.6 | 10.1 |

3MF (one multi-part object per plate, colours pre-assigned): `03-ripple.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, as exported |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| colour changes | colour by height: one change at each of the 3 terrace steps (≈ 3 changes in total, no per-layer purge) |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **panel**: screw(s) at (-60, 38), (60, 38) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_ripple.py` (seeded): change its constants and run `python3 tools/flux/build.py 03`.
