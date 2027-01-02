# 19 · CELLS

![CELLS](render.png)

| On a seam crossing | In a room |
|---|---|
| ![CELLS close-up](detail.png) | ![CELLS in a room](room.jpg) |

**The panel as living tissue under a microscope.** One-second read: *"cells, pebbles, a honeycomb of domes"*. 960 × 960 mm on the wall.

## Concept


## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/t00_c0.stl` | t00 | AMS 1 | `#2B2A28` | PLA Matte Charcoal | 188 × 156 × 9.0 | 181.9 |
| `stl/t00_c1.stl` | t00 | AMS 2 | `#1C7C7D` | PLA Matte Teal | 63 × 73 × 5.3 | 10.8 |
| `stl/t00_c2.stl` | t00 | AMS 3 | `#9CC08F` | PLA Matte Sage | 174 × 153 × 5.6 | 56.8 |
| `stl/t01_c0.stl` | t01 | AMS 1 | `#2B2A28` | PLA Matte Charcoal | 226 × 171 × 9.0 | 219.5 |
| `stl/t01_c2.stl` | t01 | AMS 3 | `#9CC08F` | PLA Matte Sage | 223 × 159 × 5.3 | 67.6 |
| `stl/t01_c3.stl` | t01 | AMS 4 | `#F6D9A0` | PLA Matte Sand | 65 × 66 × 5.2 | 10.5 |
| `stl/t02_c0.stl` | t02 | AMS 1 | `#2B2A28` | PLA Matte Charcoal | 208 × 164 × 9.0 | 135.0 |
| `stl/t02_c1.stl` | t02 | AMS 2 | `#1C7C7D` | PLA Matte Teal | 177 × 159 × 5.4 | 36.4 |
| `stl/pins.stl` | pins | AMS 1 | `#B8B4AC` | any PLA (pins) | 92 × 76 × 20.0 | 29.1 |
| `stl/keys.stl` | keys | AMS 1 | `#B8B4AC` | any PLA (keys) | 224 × 192 × 2.6 | 53.1 |

3MF (one multi-part object per plate, colours pre-assigned): `3mf/ (35 files)`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one tile per plate (same 4 AMS slots) |
| layer height | 0.16 |
| walls | 3 |
| top bottom | 5 / 4 |
| infill | 10% gyroid |
| supports | none |
| colour changes | cells of up to 3 colours share each tile's dome layers (≤ 3 changes per layer) |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Tiles and assembly
![tile map](tiles.png)

33 tiles, 9617 mm of seams, **117 pins** and **68 bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/19-cells-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **3.0 kg** printed (shell + 12% infill model; 11.0 kg if printed solid) on
4 screws = 0.75 kg per screw.

Screws measured from the piece's **top-left corner** (x right, y down), all on one level line:

| Screw | x mm | y mm |
|---|---|---|
| 1 | 204 | 106 |
| 2 | 368 | 106 |
| 3 | 592 | 106 |
| 4 | 756 | 106 |

Use plugs rated (in your wall material) for at least 4 kg each; leave each head 2.4 mm off the wall
(the shim from `calibration/keyhole_test.scad`), put the round holes over the heads, slide the piece down 8 mm.



## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_xl_cells.py` (seeded): change its constants and run `python3 tools/flux/build.py 19`.
