# 07 · STRATA

![STRATA](render.png)

| Up close | In a room |
|---|---|
| ![STRATA close-up](detail.jpg) | ![STRATA in a room](room.jpg) |

**The panel as a cliff with a fault line.** One-second read: *"rock layers broken by a crack"*. 474 × 150 mm on the wall.

## Concept
- **Frame:** the panel as **a cliff with a fault line**.
- **Analogy:** geology. Sediment layers → wavy terraces; time → height (older = deeper); fault → the gap between the two panels, across which the layers jump 14 mm.
- **Rule:** layer boundaries = sums of three low-frequency sines with shared phase; each lower layer steps back 2 mm (receding cliff).
- **Discipline:** hard-edge colour fields. **TRIZ 1 Segmentation + 4 Asymmetry:** a diptych whose halves don't line up.
- **Palette:** four canyon tones used in seven beds: umber #3E1F1E, oxide #9A3B2A, clay #DB7F45, sand #F6DDB0.
- **Second edition:** three layers became seven (thick beds and thin marker bands), each with its own ripple on the shared fold.
- **One-second read:** "rock layers broken by a crack."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/p1_base.stl` | p1 | AMS 1 | `#3E1F1E` | PLA Matte Dark Chocolate | 230 × 150 × 8.0 | 274.4 |
| `stl/p1_l1.stl` | p1 | AMS 2 | `#9A3B2A` | PLA Matte Terracotta / Oxide | 230 × 135 × 1.8 | 50.0 |
| `stl/p1_l2.stl` | p1 | AMS 4 | `#F6DDB0` | PLA Matte Sand / Ivory | 230 × 115 × 1.8 | 42.8 |
| `stl/p1_l3.stl` | p1 | AMS 3 | `#DB7F45` | PLA Matte Clay / Mandarin | 230 × 109 × 1.8 | 40.3 |
| `stl/p1_l4.stl` | p1 | AMS 2 | `#9A3B2A` | PLA Matte Terracotta / Oxide | 230 × 92 × 1.8 | 32.8 |
| `stl/p1_l5.stl` | p1 | AMS 4 | `#F6DDB0` | PLA Matte Sand / Ivory | 230 × 72 × 1.8 | 25.7 |
| `stl/p1_l6.stl` | p1 | AMS 3 | `#DB7F45` | PLA Matte Clay / Mandarin | 230 × 64 × 1.8 | 23.2 |
| `stl/p1_l7.stl` | p1 | AMS 4 | `#F6DDB0` | PLA Matte Sand / Ivory | 230 × 43 × 1.8 | 14.8 |
| `stl/p2_base.stl` | p2 | AMS 1 | `#3E1F1E` | PLA Matte Dark Chocolate | 230 × 150 × 8.0 | 274.4 |
| `stl/p2_l1.stl` | p2 | AMS 2 | `#9A3B2A` | PLA Matte Terracotta / Oxide | 230 × 150 × 1.8 | 57.0 |
| `stl/p2_l2.stl` | p2 | AMS 4 | `#F6DDB0` | PLA Matte Sand / Ivory | 230 × 136 × 1.8 | 50.1 |
| `stl/p2_l3.stl` | p2 | AMS 3 | `#DB7F45` | PLA Matte Clay / Mandarin | 230 × 127 × 1.8 | 47.6 |
| `stl/p2_l4.stl` | p2 | AMS 2 | `#9A3B2A` | PLA Matte Terracotta / Oxide | 230 × 107 × 1.8 | 40.1 |
| `stl/p2_l5.stl` | p2 | AMS 4 | `#F6DDB0` | PLA Matte Sand / Ivory | 230 × 90 × 1.8 | 33.0 |
| `stl/p2_l6.stl` | p2 | AMS 3 | `#DB7F45` | PLA Matte Clay / Mandarin | 230 × 84 × 1.8 | 30.5 |
| `stl/p2_l7.stl` | p2 | AMS 4 | `#F6DDB0` | PLA Matte Sand / Ivory | 230 × 61 × 1.8 | 22.2 |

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
| colour changes | colour by height: 7 changes per panel, one every 1.8 mm from z = 8.0 mm |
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
