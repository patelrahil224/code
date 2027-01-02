# 18 · METAMORPH

![METAMORPH](render.png)

| On a seam crossing | In a room |
|---|---|
| ![METAMORPH close-up](detail.png) | ![METAMORPH in a room](room.jpg) |

**The panel as evolution in one glance.** One-second read: *"squares turning into circles turning into stars"*. 960 × 720 mm on the wall.

## Concept


## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/t00_c0.stl` | t00 | AMS 1 | `#F3ECDD` | PLA Matte Bone White | 240 × 240 × 9.0 | 515.6 |
| `stl/t00_c1.stl` | t00 | AMS 2 | `#1C3263` | PLA Matte Navy | 232 × 232 × 5.6 | 108.1 |
| `stl/t00_c2.stl` | t00 | AMS 3 | `#16868A` | PLA Matte Teal | 32 × 32 × 5.4 | 3.6 |
| `stl/t01_c0.stl` | t01 | AMS 1 | `#F3ECDD` | PLA Matte Bone White | 240 × 240 × 9.0 | 514.6 |
| `stl/t01_c1.stl` | t01 | AMS 2 | `#1C3263` | PLA Matte Navy | 152 × 232 × 6.0 | 46.1 |
| `stl/t01_c2.stl` | t01 | AMS 3 | `#16868A` | PLA Matte Teal | 192 × 232 × 6.4 | 104.2 |
| `stl/t02_c0.stl` | t02 | AMS 1 | `#F3ECDD` | PLA Matte Bone White | 240 × 240 × 9.0 | 514.6 |
| `stl/t02_c2.stl` | t02 | AMS 3 | `#16868A` | PLA Matte Teal | 230 × 232 × 7.0 | 110.6 |
| `stl/pins.stl` | pins | AMS 1 | `#B8B4AC` | any PLA (pins) | 92 × 36 × 20.0 | 12.7 |
| `stl/keys.stl` | keys | AMS 1 | `#B8B4AC` | any PLA (keys) | 224 × 52 × 2.6 | 13.3 |

3MF (one multi-part object per plate, colours pre-assigned): `3mf/ (14 files)`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one tile per plate (same 4 AMS slots) |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| colour changes | colour by column band: ≤ 3 changes per layer over ≤ 40 layers |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Tiles and assembly
![tile map](tiles.png)

12 tiles, 4080 mm of seams, **51 pins** and **17 bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/18-metamorph-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **2.4 kg** printed (shell + 12% infill model; 9.4 kg if printed solid) on
4 screws = 0.59 kg per screw.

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
Generative data comes from `tools/flux/gen_xl_metamorph.py` (seeded): change its constants and run `python3 tools/flux/build.py 18`.
