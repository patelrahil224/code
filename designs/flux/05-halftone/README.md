# 05 · HALFTONE

![HALFTONE](render.png)

| Up close | In a room |
|---|---|
| ![HALFTONE close-up](detail.jpg) | ![HALFTONE in a room](room.jpg) |

**The panel as a printed image seen through a magnifier.** One-second read: *"a sunset made of dots"*. 160 × 240 mm on the wall.

## Concept
- **Frame:** the panel as **a printed image seen through a magnifier**.
- **Analogy:** offset printing. Ink → orange pins; paper → navy ground; screen angle → 45° grid; tone → pin diameter *and* height.
- **Rule:** AM halftone, 45° grid, pitch 7.5 mm; tone image = a low sun (soft disc) over a horizon with a vertical tonal gradient; Ø = 1.2–6.6 mm, height 1–6 mm.
- **Discipline:** Swiss poster. **SCAMPER Substitute:** dots for tone.
- **Palette:** Midnight Blue ground, Mandarin Orange pins.
- **One-second read:** "a sunset made of dots."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/ground.stl` | panel | AMS 1 | `#141E3C` | PLA Matte Dark Blue | 160 × 240 × 8.0 | 306.4 |
| `stl/dots.stl` | panel | AMS 2 | `#FF9430` | PLA Matte Mandarin Orange | 151 × 222 × 6.0 | 25.0 |

3MF (one multi-part object per plate, colours pre-assigned): `05-halftone.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, as exported |
| layer height | 0.2 |
| walls | 2 |
| top bottom | 4 / 4 |
| infill | 12% gyroid (dots: 100%, they are solid at 2 walls) |
| supports | none |
| colour changes | one change: the ground is navy up to 8 mm, every layer above is orange (no purge per layer) |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **panel**: screw(s) at (0, 78) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
No generator: the whole design is the `.scad` file.
