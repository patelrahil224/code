# 09 · TWOFACE

![TWOFACE](render.png)

| Up close | In a room |
|---|---|
| ![TWOFACE close-up](detail.jpg) | ![TWOFACE in a room](room.jpg) |

**The panel as two pictures at once.** One-second read: *"a circle from the left, a diamond from the right"*. 216 × 216 mm on the wall.

## Concept
- **Frame:** the panel as **two pictures at once**.
- **Analogy:** a stage flat with two painted sides. Left-facing faces → picture A (a circle); right-facing faces → picture B (a diamond); the viewer's walk → the scene change.
- **Rule:** 54 vertical prisms (pitch 4 mm, height 3.4 mm); each picture is quantised per prism half so no sliver is printed; each face takes the colour of its own picture at that point.
- **Discipline:** Op art. **TRIZ 32 Colour change:** the colour depends on where you stand.
- **Palette:** Off-white field, Coral circle, Teal diamond (3 colours; ≈ 2 changes per layer over 22 layers — declared).
- **One-second read:** "a circle from the left, a diamond from the right."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/field.stl` | panel | AMS 1 | `#F6F1E6` | PLA Matte Ivory White | 216 × 216 × 11.4 | 426.5 |
| `stl/a.stl` | panel | AMS 2 | `#EC5A3C` | PLA Matte Coral / Scarlet | 134 × 136 × 3.4 | 12.3 |
| `stl/b.stl` | panel | AMS 3 | `#12807F` | PLA Matte Teal / Turquoise | 162 × 166 × 3.4 | 12.0 |

3MF (one multi-part object per plate, colours pre-assigned): `09-twoface.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, prisms run vertically on the wall |
| layer height | 0.16 |
| walls | 2 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| colour changes | per-layer colour mixing over the 3.4 mm prisms: ≈ 2 changes × 22 layers ≈ 44 changes (≈ 20 g purge at default flushing; flush into infill / lower the multiplier). This is the concept: the colour is on the slopes |
| note | taper_ok: prism halves are triangles, so their top slices are thin by design; min feature is checked on the lower half (prism) / lower 75 % (field) |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **panel**: screw(s) at (-55, 48), (55, 48) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
No generator: the whole design is the `.scad` file.
