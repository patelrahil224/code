# 02 · MOIRÉ

![MOIRÉ](render.png)

| Up close | In a room |
|---|---|
| ![MOIRÉ close-up](detail.jpg) | ![MOIRÉ in a room](room.jpg) |

**The panel as two radio stations slightly out of tune.** One-second read: *"it shimmers and moves when I walk past"*. 240 × 240 mm on the wall.

## Concept
- **Frame:** the panel as **two radio stations slightly out of tune**.
- **Analogy:** signal beat frequency. Carrier A → printed radial lines on the ground; carrier B → ivory ring walls standing 3.5 mm proud; beat → large moiré fringes; tuning → the viewer's position (parallax shifts the centres).
- **Rule:** two concentric-ring gratings of 3 mm pitch, centres 8 mm apart and both off-centre: ivory ring walls 3.5 mm tall stand over black rings printed flush into the ivory ground.
- **Discipline:** Op art, strict black/white. **TRIZ 17 Another dimension:** the second grating stands 3.5 mm off the ground so the pattern moves as you walk.
- **Palette:** Matte Ivory ground and walls, Matte Black flush rings.
- **One-second read:** "it shimmers and moves when I walk past."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/ground.stl` | ground | AMS 1 | `#F1EFEA` | PLA Matte Ivory White | 240 × 240 × 11.5 | 400.1 |
| `stl/black.stl` | ground | AMS 2 | `#1E1E1E` | PLA Matte Charcoal / Black | 224 × 224 × 0.8 | 15.5 |

3MF (one multi-part object per plate, colours pre-assigned): `02-moire.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, as exported |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 5 / 4 (the black rings are the top 0.8 mm of the ground) |
| infill | 12% gyroid |
| supports | none |
| colour changes | one change per layer over the top 4 ground layers only (flush black rings); walls are ivory |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **ground**: screw(s) at (-60, 48), (60, 48) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
No generator: the whole design is the `.scad` file.
