# 17 · FROST

![FROST](render.png)

| On a seam crossing | In a room |
|---|---|
| ![FROST close-up](detail.png) | ![FROST in a room](room.jpg) |

**The panel as frost growing up a window.** One-second read: *"frost, coral, a tree of ice"*. 720 × 960 mm on the wall.

## Concept


## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/t00_c0.stl` | t00 | AMS 1 | `#123A52` | PLA Matte Deep Ice / Petrol | 240 × 240 × 9.0 | 515.6 |
| `stl/t00_c1.stl` | t00 | AMS 2 | `#7FC0DC` | PLA Matte Ice Blue | 225 × 224 × 1.8 | 3.3 |
| `stl/t00_c2.stl` | t00 | AMS 3 | `#F8F8F4` | PLA Matte White | 225 × 221 × 4.0 | 36.2 |
| `stl/t01_c0.stl` | t01 | AMS 1 | `#123A52` | PLA Matte Deep Ice / Petrol | 240 × 240 × 9.0 | 514.6 |
| `stl/t01_c1.stl` | t01 | AMS 2 | `#7FC0DC` | PLA Matte Ice Blue | 240 × 224 × 1.8 | 3.9 |
| `stl/t01_c2.stl` | t01 | AMS 3 | `#F8F8F4` | PLA Matte White | 240 × 212 × 4.0 | 33.5 |
| `stl/t02_c0.stl` | t02 | AMS 1 | `#123A52` | PLA Matte Deep Ice / Petrol | 240 × 240 × 9.0 | 515.6 |
| `stl/t02_c1.stl` | t02 | AMS 2 | `#7FC0DC` | PLA Matte Ice Blue | 225 × 223 × 1.8 | 3.3 |
| `stl/pins.stl` | pins | AMS 1 | `#B8B4AC` | any PLA (pins) | 92 × 36 × 20.0 | 12.7 |
| `stl/keys.stl` | keys | AMS 1 | `#B8B4AC` | any PLA (keys) | 224 × 52 × 2.6 | 13.3 |

3MF (one multi-part object per plate, colours pre-assigned): `3mf/ (14 files)`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one tile per plate (same 3 AMS slots) |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 10% gyroid |
| supports | none |
| colour changes | twigs and limbs share 9 layers (≤ 2 changes each), then white only |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Tiles and assembly
![tile map](tiles.png)

12 tiles, 4080 mm of seams, **51 pins** and **17 bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/17-frost-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **2.1 kg** printed (shell + 12% infill model; 8.3 kg if printed solid) on
3 screws = 0.70 kg per screw.

Screws measured from the piece's **top-left corner** (x right, y down), all on one level line:

| Screw | x mm | y mm |
|---|---|---|
| 1 | 108 | 32 |
| 2 | 360 | 32 |
| 3 | 612 | 32 |

Use plugs rated (in your wall material) for at least 4 kg each; leave each head 2.4 mm off the wall
(the shim from `calibration/keyhole_test.scad`), put the round holes over the heads, slide the piece down 8 mm.



## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_xl_frost.py` (seeded): change its constants and run `python3 tools/flux/build.py 17`.
