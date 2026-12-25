# 04 · SUNRISE

![SUNRISE](render.png)

**The panel as a time-lapse.** One-second read: *"the sun rising in three pictures"*. 644 × 200 mm on the wall.

## Concept
- **Frame:** the panel as **a time-lapse**.
- **Analogy:** photography sequence. Frames → three square panels; sun altitude → the arc's centre rising panel by panel; atmosphere → concentric bands.
- **Rule:** sun disc + bands with golden-ratio radii (26, 42, 68 mm) clipped by a common horizon; the sun's centre climbs −66 → −28 → +8 mm across the three panels. Each band is a terrace 3 mm higher toward the sun.
- **Discipline:** mid-century modern, flat earth colours. **TRIZ 1 Segmentation:** a triptych, read left to right.
- **Palette:** Cream ground, Terracotta, Mustard, Sage (one AMS load prints all three panels).
- **One-second read:** "the sun rising in three pictures."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/p1_base.stl` | p1 | AMS 1 | `#EDE3CF` | PLA Matte Ivory / Cream | 200 × 200 × 8.0 | 318.4 |
| `stl/p1_l1.stl` | p1 | AMS 2 | `#6F8B6A` | PLA Matte Sage / Grass Green | 184 × 94 × 3.0 | 36.1 |
| `stl/p1_l2.stl` | p1 | AMS 3 | `#B4492B` | PLA Matte Terracotta | 92 × 31 × 3.0 | 6.2 |
| `stl/p1_l3.stl` | p1 | AMS 4 | `#D9931E` | PLA Matte Mustard / Lemon Yellow | 49 × 12 × 3.0 | 1.2 |
| `stl/p2_base.stl` | p2 | AMS 1 | `#EDE3CF` | PLA Matte Ivory / Cream | 200 × 200 × 8.0 | 318.4 |
| `stl/p2_l1.stl` | p2 | AMS 2 | `#6F8B6A` | PLA Matte Sage / Grass Green | 184 × 140 × 3.0 | 58.1 |
| `stl/p2_l2.stl` | p2 | AMS 3 | `#B4492B` | PLA Matte Terracotta | 100 × 77 × 3.0 | 19.5 |
| `stl/p2_l3.stl` | p2 | AMS 4 | `#D9931E` | PLA Matte Mustard / Lemon Yellow | 62 × 58 × 3.0 | 8.8 |
| `stl/p3_base.stl` | p3 | AMS 1 | `#EDE3CF` | PLA Matte Ivory / Cream | 200 × 200 × 8.0 | 318.4 |
| `stl/p3_l1.stl` | p3 | AMS 2 | `#6F8B6A` | PLA Matte Sage / Grass Green | 184 × 183 × 3.0 | 74.4 |
| `stl/p3_l2.stl` | p3 | AMS 3 | `#B4492B` | PLA Matte Terracotta | 100 × 100 × 3.0 | 23.6 |
| `stl/p3_l3.stl` | p3 | AMS 4 | `#D9931E` | PLA Matte Mustard / Lemon Yellow | 62 × 62 × 3.0 | 9.1 |

3MF (one multi-part object per plate, colours pre-assigned): `04-sunrise-p1.3mf`, `04-sunrise-p2.3mf`, `04-sunrise-p3.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one panel per plate (same 4 AMS slots for all three) |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| colour changes | colour by height: 3 changes per panel |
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
