# 16 · CHLADNI

![CHLADNI](render.png)

| On a seam crossing | In a room |
|---|---|
| ![CHLADNI close-up](detail.png) | ![CHLADNI in a room](room.jpg) |

**The panel as sound made visible.** One-second read: *"a symmetrical gold pattern, sound waves made visible"*. 960 × 960 mm on the wall.

## Concept


## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/t00_c0.stl` | t00 | AMS 1 | `#16181D` | PLA Matte Black | 245 × 235 × 9.0 | 515.4 |
| `stl/t00_c1.stl` | t00 | AMS 2 | `#E0AE4C` | PLA Silk Gold | 221 × 211 × 2.4 | 16.5 |
| `stl/t01_c0.stl` | t01 | AMS 1 | `#16181D` | PLA Matte Black | 245 × 235 × 9.0 | 514.4 |
| `stl/t01_c1.stl` | t01 | AMS 2 | `#E0AE4C` | PLA Silk Gold | 245 × 211 × 2.4 | 20.0 |
| `stl/t02_c0.stl` | t02 | AMS 1 | `#16181D` | PLA Matte Black | 235 × 235 × 9.0 | 493.3 |
| `stl/t02_c1.stl` | t02 | AMS 2 | `#E0AE4C` | PLA Silk Gold | 235 × 211 × 2.4 | 17.3 |
| `stl/t03_c0.stl` | t03 | AMS 1 | `#16181D` | PLA Matte Black | 235 × 235 × 9.0 | 494.3 |
| `stl/t03_c1.stl` | t03 | AMS 2 | `#E0AE4C` | PLA Silk Gold | 211 × 211 × 2.4 | 16.1 |
| `stl/pins.stl` | pins | AMS 1 | `#B8B4AC` | any PLA (pins) | 92 × 44 × 20.0 | 17.9 |
| `stl/keys.stl` | keys | AMS 1 | `#B8B4AC` | any PLA (keys) | 224 × 66 × 2.6 | 18.7 |

3MF (one multi-part object per plate, colours pre-assigned): `3mf/ (18 files)`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one tile per plate |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 10% gyroid |
| supports | none |
| colour changes | one change at 9 mm: everything above the slab is gold |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Tiles and assembly
![tile map](tiles.png)

16 tiles, 5760 mm of seams, **72 pins** and **24 bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/16-chladni-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **2.7 kg** printed (shell + 12% infill model; 10.6 kg if printed solid) on
4 screws = 0.67 kg per screw.

Screws measured from the piece's **top-left corner** (x right, y down), all on one level line:

| Screw | x mm | y mm |
|---|---|---|
| 1 | 144 | 32 |
| 2 | 368 | 32 |
| 3 | 592 | 32 |
| 4 | 816 | 32 |

Use plugs rated (in your wall material) for at least 4 kg each; leave each head 2.4 mm off the wall
(the shim from `calibration/keyhole_test.scad`), put the round holes over the heads, slide the piece down 8 mm.



## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_xl_chladni.py` (seeded): change its constants and run `python3 tools/flux/build.py 16`.
