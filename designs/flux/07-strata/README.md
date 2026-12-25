# 07 · STRATA

![STRATA](render.png)

**The panel as a cliff with a fault line.** One-second read: *"rock layers broken by a crack"*. 474 × 150 mm on the wall.

## Concept
- **Frame:** the panel as **a cliff with a fault line**.
- **Analogy:** geology. Sediment layers → wavy terraces; time → height (older = deeper); fault → the gap between the two panels, across which the layers jump 14 mm.
- **Rule:** layer boundaries = sums of three low-frequency sines with shared phase; each lower layer steps back 2 mm (receding cliff).
- **Discipline:** hard-edge colour fields. **TRIZ 1 Segmentation + 4 Asymmetry:** a diptych whose halves don't line up.
- **Palette:** four sandstone tones, dark at the base: #5A3B2E, #9A5B3C, #D08C5B, #EBC9A0.
- **One-second read:** "rock layers broken by a crack."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/p1_base.stl` | p1 | AMS 1 | `#4A2E24` | PLA Matte Dark Brown / Chocolate | 230 × 150 × 8.0 | 274.4 |
| `stl/p1_l1.stl` | p1 | AMS 2 | `#8E4A2F` | PLA Matte Terracotta / Clay | 230 × 127 × 3.0 | 79.2 |
| `stl/p1_l2.stl` | p1 | AMS 3 | `#C9824E` | PLA Matte Caramel / Desert Tan | 230 × 92 × 3.0 | 57.2 |
| `stl/p1_l3.stl` | p1 | AMS 4 | `#F0D3A6` | PLA Matte Latte / Sand | 230 × 56 × 3.0 | 33.7 |
| `stl/p2_base.stl` | p2 | AMS 1 | `#4A2E24` | PLA Matte Dark Brown / Chocolate | 230 × 150 × 8.0 | 274.4 |
| `stl/p2_l1.stl` | p2 | AMS 2 | `#8E4A2F` | PLA Matte Terracotta / Clay | 230 × 145 × 3.0 | 91.7 |
| `stl/p2_l2.stl` | p2 | AMS 3 | `#C9824E` | PLA Matte Caramel / Desert Tan | 230 × 111 × 3.0 | 69.6 |
| `stl/p2_l3.stl` | p2 | AMS 4 | `#F0D3A6` | PLA Matte Latte / Sand | 230 × 75 × 3.0 | 46.2 |

3MF (one multi-part object per plate, colours pre-assigned): `07-strata-p1.3mf`, `07-strata-p2.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one panel per plate (same 4 AMS slots) |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| colour changes | colour by height: 3 changes per panel |
| hanging | four screws on one level line: x = −187, −57, +57, +187 mm (panels 14 mm apart) |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **p1**: screw(s) at (-187, 36), (-57, 36) mm (wall coordinates, origin = centre of the piece)
- **p2**: screw(s) at (57, 36), (187, 36) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
No generator: the whole design is the `.scad` file.
