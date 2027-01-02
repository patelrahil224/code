# 15 · DAYLIGHT

![DAYLIGHT](render.png)

| On a seam crossing | In a room |
|---|---|
| ![DAYLIGHT close-up](detail.png) | ![DAYLIGHT in a room](room.jpg) |

**The panel as a year of daylight.** One-second read: *"a glowing band of light that swells and fades, a chart of the year"*. 1000 × 420 mm on the wall.

## Concept


## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/t00_c0.stl` | t00 | AMS 1 | `#1A1E2E` | PLA Matte Midnight | 250 × 210 × 9.0 | 469.9 |
| `stl/t00_c1.stl` | t00 | AMS 2 | `#3A6EA8` | PLA Matte Marine Blue | 179 × 125 × 3.0 | 22.8 |
| `stl/t00_c2.stl` | t00 | AMS 3 | `#F4DDB0` | PLA Matte Latte / Sand | 179 × 133 × 3.0 | 22.4 |
| `stl/t01_c0.stl` | t01 | AMS 1 | `#1A1E2E` | PLA Matte Midnight | 250 × 210 × 9.0 | 469.1 |
| `stl/t01_c2.stl` | t01 | AMS 3 | `#F4DDB0` | PLA Matte Latte / Sand | 172 × 177 × 3.0 | 26.9 |
| `stl/t01_c3.stl` | t01 | AMS 4 | `#F07A2A` | PLA Matte Mandarin Orange | 232 × 187 × 3.0 | 59.6 |
| `stl/t02_c0.stl` | t02 | AMS 1 | `#1A1E2E` | PLA Matte Midnight | 250 × 210 × 9.0 | 469.1 |
| `stl/t02_c1.stl` | t02 | AMS 2 | `#3A6EA8` | PLA Matte Marine Blue | 14 × 123 × 3.0 | 1.3 |
| `stl/pins.stl` | pins | AMS 1 | `#B8B4AC` | any PLA (pins) | 92 × 12 × 20.0 | 6.0 |
| `stl/keys.stl` | keys | AMS 1 | `#B8B4AC` | any PLA (keys) | 224 × 24 × 2.6 | 7.8 |

3MF (one multi-part object per plate, colours pre-assigned): `3mf/ (10 files)`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one tile per plate (same 4 AMS slots for all) |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| colour changes | colour by area at the same height: ≤ 3 changes per layer over the 15 bar layers |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Tiles and assembly
![tile map](tiles.png)

8 tiles, 2260 mm of seams, **24 pins** and **10 bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/15-daylight-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **1.6 kg** printed (shell + 12% infill model; 5.3 kg if printed solid) on
4 screws = 0.41 kg per screw.

Screws measured from the piece's **top-left corner** (x right, y down), all on one level line:

| Screw | x mm | y mm |
|---|---|---|
| 1 | 150 | 32 |
| 2 | 383 | 32 |
| 3 | 617 | 32 |
| 4 | 850 | 32 |

Use plugs rated (in your wall material) for at least 4 kg each; leave each head 2.4 mm off the wall
(the shim from `calibration/keyhole_test.scad`), put the round holes over the heads, slide the piece down 8 mm.



## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_xl_daylight.py` (seeded): change its constants and run `python3 tools/flux/build.py 15`.
