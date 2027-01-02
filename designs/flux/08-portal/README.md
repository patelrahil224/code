# 08 · PORTAL

![PORTAL](render.png)

| Up close | In a room |
|---|---|
| ![PORTAL close-up](detail.jpg) | ![PORTAL in a room](room.jpg) |

**The panel as a doorway you could walk through.** One-second read: *"an arch tunnel going back into the wall"*. 168 × 240 mm on the wall.

## Concept
- **Frame:** the panel as **a doorway you could walk through**.
- **Analogy:** architecture / perspective. Arches → nested arch outlines; walking in → each smaller arch is cut deeper; vanishing point → centres drifting upward.
- **Rule:** 6 nested arches, scale 0.82ⁿ, centre offset +6 mm per step; each step recessed 2.2 mm from an 18 mm slab.
- **Discipline:** Art deco / postmodern arch revival. **SCAMPER Reverse:** relief carved *into* the panel instead of built up.
- **Palette:** Plum frame → Burgundy → Orange → glowing Saffron at the deepest arch (by depth).
- **Second edition:** six shallower arches instead of four, and the gradient is reversed: it used to darken inward, now there is light on the far side.
- **One-second read:** "an arch tunnel going back into the wall."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/b0.stl` | panel | AMS 1 | `#FFBE4A` | PLA Matte Mandarin / Saffron | 168 × 240 × 9.2 | 337.0 |
| `stl/b1.stl` | panel | AMS 2 | `#EE7440` | PLA Matte Mandarin Orange | 168 × 240 × 3.2 | 93.8 |
| `stl/b2.stl` | panel | AMS 3 | `#A83446` | PLA Matte Scarlet / Burgundy | 168 × 240 × 3.2 | 71.6 |
| `stl/b3.stl` | panel | AMS 4 | `#3D1E3C` | PLA Matte Plum | 168 × 240 × 2.4 | 29.9 |

3MF (one multi-part object per plate, colours pre-assigned): `08-portal.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, as exported |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 10% gyroid |
| supports | none |
| colour changes | colour by height: 3 changes in total (z = 9.2, 12.4, 15.6 mm) |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **panel**: screw(s) at (-40, 68), (40, 68) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
No generator: the whole design is the `.scad` file.
