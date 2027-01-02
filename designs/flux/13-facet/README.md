# 13 · FACET

![FACET](render.png)

| On a seam crossing | In a room |
|---|---|
| ![FACET close-up](detail.png) | ![FACET in a room](room.jpg) |

**The panel as a moon whose phase is set by the light in your room.** One-second read: *"a cratered moon over a night sky"*. 960 × 960 mm on the wall.

## Concept


## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/t00_c0.stl` | t00 | AMS 1 | `#18233F` | PLA Matte Dark Blue | 240 × 240 × 9.8 | 553.5 |
| `stl/t00_c1.stl` | t00 | AMS 2 | `#F6EEDD` | PLA Matte Ivory White | 216 × 224 × 8.1 | 9.6 |
| `stl/t01_c0.stl` | t01 | AMS 1 | `#18233F` | PLA Matte Dark Blue | 240 × 240 × 9.8 | 536.1 |
| `stl/t01_c1.stl` | t01 | AMS 2 | `#F6EEDD` | PLA Matte Ivory White | 240 × 216 × 8.1 | 90.7 |
| `stl/t02_c0.stl` | t02 | AMS 1 | `#18233F` | PLA Matte Dark Blue | 240 × 240 × 9.8 | 541.2 |
| `stl/t02_c1.stl` | t02 | AMS 2 | `#F6EEDD` | PLA Matte Ivory White | 240 × 224 × 8.1 | 69.0 |
| `stl/t03_c0.stl` | t03 | AMS 1 | `#18233F` | PLA Matte Dark Blue | 240 × 240 × 9.8 | 555.3 |
| `stl/t03_c1.stl` | t03 | AMS 2 | `#F6EEDD` | PLA Matte Ivory White | 224 × 200 × 0.8 | 0.5 |
| `stl/pins.stl` | pins | AMS 1 | `#B8B4AC` | any PLA (pins) | 92 × 44 × 20.0 | 17.9 |
| `stl/keys.stl` | keys | AMS 1 | `#B8B4AC` | any PLA (keys) | 224 × 66 × 2.6 | 18.7 |

3MF (one multi-part object per plate, colours pre-assigned): `3mf/ (18 files)`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one tile per plate |
| layer height | 0.12 |
| walls | 3 |
| top bottom | 5 / 4 |
| infill | 10% gyroid |
| supports | none |
| note | fine layers make the facet slopes smooth; two colours side by side above the slab |
| colour changes | 1 per layer over the facet layers, on tiles that hold both moon and sky |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Tiles and assembly
![tile map](tiles.png)

16 tiles, 5760 mm of seams, **72 pins** and **24 bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/13-facet-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **3.1 kg** printed (shell + 12% infill model; 12.0 kg if printed solid) on
4 screws = 0.77 kg per screw.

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
Generative data comes from `tools/flux/gen_xl_facet.py` (seeded): change its constants and run `python3 tools/flux/build.py 13`.
