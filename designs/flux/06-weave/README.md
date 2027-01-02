# 06 · WEAVE

![WEAVE](render.png)

| Up close | In a room |
|---|---|
| ![WEAVE close-up](detail.jpg) | ![WEAVE in a room](room.jpg) |

**The panel as a piece of cloth.** One-second read: *"woven basket / fabric"*. 248 × 215 mm on the wall.

## Concept
- **Frame:** the panel as **a piece of cloth**.
- **Analogy:** textile weaving. Threads → three families of strands at 0°, 60°, 120°; over/under → height; selvedge → hexagon edge.
- **Rule:** triaxial (kagome) weave; each strand's height follows a piecewise-linear over/under wave across crossings; the under strand is cut away where it passes beneath.
- **Discipline:** Bauhaus textile. **TRIZ 17 Another dimension:** interlacing as real depth.
- **Palette:** Ink-green ground; strands in Linen, Rust, Ochre.
- **One-second read:** "woven basket / fabric."

## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/ground.stl` | panel | AMS 1 | `#1F2E33` | PLA Matte Charcoal | 248 × 215 × 8.0 | 318.0 |
| `stl/a.stl` | panel | AMS 2 | `#F0E5CF` | PLA Matte Ivory / Latte | 168 × 128 × 5.6 | 16.7 |
| `stl/b.stl` | panel | AMS 3 | `#C04A2B` | PLA Matte Terracotta / Rust | 178 × 172 × 5.6 | 21.1 |
| `stl/c.stl` | panel | AMS 4 | `#E2A23A` | PLA Matte Ochre / Mustard | 191 × 150 × 5.6 | 21.1 |

3MF (one multi-part object per plate, colours pre-assigned): `06-weave.3mf`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, as exported |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| colour changes | the three strand colours share layers 8–13.6 mm: up to 3 changes per layer over ≈ 28 layers (≈ 80 changes; set flushing into infill to cut purge) |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Assembly and hanging
- **panel**: screw(s) at (-55, 48), (55, 48) mm (wall coordinates, origin = centre of the piece)
- Screw: Ø4 mm pan/round head (head ≤ Ø8.5 × 3.2 mm) with a wall plug. Leave the underside of the head **2.4 mm** off the wall (use the shim from `calibration/keyhole_test.scad`).
- Put the round holes over the heads and slide the panel **down 8 mm**. The back sits flat on the wall.

## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_weave.py` (seeded): change its constants and run `python3 tools/flux/build.py 06`.
