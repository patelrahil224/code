# 01 · STREAM

![STREAM](render.png)

| Up close | In a room |
|---|---|
| ![STREAM close-up](detail.jpg) | ![STREAM in a room](room.jpg) |

**The panel as a riverbed seen from above.** One-second read: *"flowing lines, like wind or water"*. 240 × 240 mm on the wall.

## Concept
- **Frame:** the panel as a **riverbed seen from above**.
- **Analogy:** hydrology / wind maps. Current → vector field; water threads → streamlines; banks → panel edge; one dyed thread → accent lines.
- **Rule:** curl of 2-octave gradient noise (divergence-free, so lines never pile up); Jobard–Lefer evenly-spaced streamlines, separation 4.4 mm; ridges 1.4 mm wide tapering to 0.9 mm at the ends, 2.2 mm high.
- **Discipline:** Swiss minimal; white on white. **TRIZ 3 Local quality:** only the four longest streamlines are coloured.
- **Palette:** Matte Ivory White panel + Matte Terracotta accent ridges.
- **One-second read:** "flowing lines, like wind or water."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/base.stl` | panel | AMS 1 | `#F2EBDD` | PLA Matte Ivory White | 240 × 240 × 10.2 | 487.4 |
| `stl/accent.stl` | panel | AMS 2 | `#C4512F` | PLA Matte Terracotta | 227 × 146 × 2.2 | 4.2 |

3MF (one multi-part object per plate, colours pre-assigned): `01-stream.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up (as exported); load the 3MF, keep both parts as one object |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| colour changes | 1 per layer over the 11 ridge layers only (accent ridges) |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **panel**: screw(s) at (-70, 68), (70, 68) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_stream.py` (seeded): change its constants and run `python3 tools/flux/build.py 01`.
