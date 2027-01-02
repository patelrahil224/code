# 10 · FIN

![FIN](render.png)

| Up close | In a room |
|---|---|
| ![FIN close-up](detail.jpg) | ![FIN in a room](room.jpg) |

**The panel as a parametric façade.** One-second read: *"a wave hidden in lines"*. 240 × 150 mm on the wall.

## Concept
- **Frame:** the panel as **a parametric façade**.
- **Analogy:** architecture. Building → panel; louvres → 1.3 mm fins on a 4.6 mm pitch; massing → a smooth height field (two soft dunes); sunlight → raking light.
- **Rule:** one dune field F bends each fin in plan (x = x₀ − A·∂F/∂x, a lens: lines spread over each dune) and sets its height 2.5 + 13.5·F.
- **Discipline:** parametricism, sand fins on forest green. **TRIZ 2 Taking out:** only the envelope of the form remains, written twice (plan and height).
- **Palette:** Matte Forest ground, Matte Sand fins (black/white read as a radiator in the blind test).
- **One-second read:** "a wave hidden in lines."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/ground.stl` | panel | AMS 1 | `#153B34` | PLA Matte Dark Green / Forest | 240 × 150 × 8.0 | 286.4 |
| `stl/fins.stl` | panel | AMS 2 | `#F3E6CB` | PLA Matte Latte / Sand | 230 × 136 × 16.0 | 51.8 |

3MF (one multi-part object per plate, colours pre-assigned): `10-fin.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, as exported (fins run along Y) |
| layer height | 0.2 |
| walls | 2 |
| top bottom | 4 / 4 |
| infill | 12% gyroid (fins print solid: 2 walls ≈ 1.3 mm) |
| supports | none |
| speed | outer wall ≤ 150 mm/s for the fins; turn on 'avoid crossing walls' |
| colour changes | one change at z = 8 mm |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **panel**: screw(s) at (-70, 33), (70, 33) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_fin.py` (seeded): change its constants and run `python3 tools/flux/build.py 10`.
