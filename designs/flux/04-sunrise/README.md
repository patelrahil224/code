# 04 · SUNRISE

![SUNRISE](render.png)

| Up close | In a room |
|---|---|
| ![SUNRISE close-up](detail.jpg) | ![SUNRISE in a room](room.jpg) |

**The panel as a time-lapse.** One-second read: *"a sunrise over water in three frames"*. 644 × 200 mm on the wall.

## Concept
- **Frame:** the panel as **a time-lapse**.
- **Analogy:** photography sequence. Frames → three square panels; sun altitude → the arc's centre rising panel by panel; atmosphere → concentric bands.
- **Rule:** sun disc + bands with golden-ratio radii (26, 42, 68 mm) clipped by a common horizon; the sun's centre climbs −66 → −28 → +8 mm across the three panels. Each band is a terrace 3 mm higher toward the sun.
- **Discipline:** mid-century modern, flat earth colours. **TRIZ 1 Segmentation:** a triptych, read left to right.
- **Palette:** each panel has its own four: night (indigo, plum, coral, gold), dawn (rose, terracotta, orange, butter), day (cream, butter, orange, scarlet).
- **Second edition:** the sky turns with the sun, and the sage field became water: the reflection breaks into bars below the horizon.
- **One-second read:** "the sun rising in three pictures."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/p1_base.stl` | p1 | AMS 1 | `#27284A` | PLA Matte Dark Blue / Indigo | 200 × 200 × 8.0 | 318.4 |
| `stl/p1_l1.stl` | p1 | AMS 2 | `#6E3A5E` | PLA Matte Plum | 162 × 75 × 3.0 | 28.0 |
| `stl/p1_l2.stl` | p1 | AMS 3 | `#D8584A` | PLA Matte Scarlet / Coral | 99 × 95 × 6.0 | 11.9 |
| `stl/p1_l3.stl` | p1 | AMS 4 | `#F7B347` | PLA Matte Mandarin / Saffron | 61 × 75 × 7.4 | 3.9 |
| `stl/p2_base.stl` | p2 | AMS 1 | `#9C4458` | PLA Matte Dusty Rose | 200 × 200 × 8.0 | 318.4 |
| `stl/p2_l1.stl` | p2 | AMS 2 | `#DC6A50` | PLA Matte Terracotta | 162 × 109 × 3.0 | 44.2 |
| `stl/p2_l2.stl` | p2 | AMS 3 | `#F29A58` | PLA Matte Mandarin Orange | 124 × 129 × 6.0 | 22.4 |
| `stl/p2_l3.stl` | p2 | AMS 4 | `#FBD57C` | PLA Matte Lemon / Butter | 75 × 109 × 7.4 | 9.7 |
| `stl/p3_base.stl` | p3 | AMS 1 | `#F4E2BF` | PLA Matte Ivory / Cream | 200 × 200 × 8.0 | 318.4 |
| `stl/p3_l1.stl` | p3 | AMS 2 | `#F6C677` | PLA Matte Lemon / Butter | 162 × 126 × 3.0 | 54.3 |
| `stl/p3_l2.stl` | p3 | AMS 3 | `#F0924C` | PLA Matte Mandarin Orange | 108 × 161 × 6.0 | 25.9 |
| `stl/p3_l3.stl` | p3 | AMS 4 | `#D84B2C` | PLA Matte Scarlet Red | 65 × 141 × 7.4 | 9.7 |

3MF (one multi-part object per plate, colours pre-assigned): `04-sunrise-p1.3mf`, `04-sunrise-p2.3mf`, `04-sunrise-p3.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one panel per plate (each panel has its own 4 filaments: reload the AMS between plates) |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| colour changes | 17–19 changes per panel: colour by height, and the water bars share a few layers with the sky |
| hanging | six screws on one level line, 110 mm apart per panel; panels 22 mm apart (centres 222 mm) |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **p1**: screw(s) at (-277, 43), (-167, 43) mm (wall coordinates, origin = centre of the piece)
- **p2**: screw(s) at (-55, 43), (55, 43) mm (wall coordinates, origin = centre of the piece)
- **p3**: screw(s) at (167, 43), (277, 43) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
No generator: the whole design is the `.scad` file.
