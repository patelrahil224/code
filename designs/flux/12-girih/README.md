# 12 · GIRIH

![GIRIH](render.png)

| On a seam crossing | In a room |
|---|---|
| ![GIRIH close-up](detail.png) | ![GIRIH in a room](room.jpg) |

**The panel as a window onto an infinite pattern.** One-second read: *"an Islamic star pattern"*. 920 × 920 mm on the wall.

## Concept


## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/t00_c0.stl` | t00 | AMS 1 | `#1B3A86` | PLA Matte Lapis / Navy Blue | 230 × 230 × 10.2 | 485.9 |
| `stl/t00_c1.stl` | t00 | AMS 2 | `#1FA9A2` | PLA Matte Turquoise | 226 × 218 × 1.2 | 22.4 |
| `stl/t00_c2.stl` | t00 | AMS 3 | `#EBA32B` | PLA Matte Ochre | 170 × 35 × 1.2 | 1.0 |
| `stl/t00_c3.stl` | t00 | AMS 4 | `#F6EFDD` | PLA Matte Ivory White | 230 × 230 × 3.5 | 54.5 |
| `stl/t01_c0.stl` | t01 | AMS 1 | `#1B3A86` | PLA Matte Lapis / Navy Blue | 231 × 230 × 10.2 | 485.9 |
| `stl/t01_c1.stl` | t01 | AMS 2 | `#1FA9A2` | PLA Matte Turquoise | 226 × 218 × 1.2 | 22.4 |
| `stl/t01_c2.stl` | t01 | AMS 3 | `#EBA32B` | PLA Matte Ochre | 170 × 35 × 1.2 | 1.0 |
| `stl/t01_c3.stl` | t01 | AMS 4 | `#F6EFDD` | PLA Matte Ivory White | 230 × 230 × 3.5 | 54.5 |
| `stl/pins.stl` | pins | AMS 1 | `#B8B4AC` | any PLA (pins) | 92 × 44 × 20.0 | 15.9 |
| `stl/keys.stl` | keys | AMS 1 | `#B8B4AC` | any PLA (keys) | 224 × 66 × 2.6 | 18.7 |

3MF (one multi-part object per plate, colours pre-assigned): `3mf/ (18 files)`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one tile per plate (same 4 AMS slots) |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 10% gyroid |
| supports | none |
| colour changes | fields (1.2 mm) then strapwork: ≤ 3 changes per layer over 6 layers, then ivory only |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Tiles and assembly
![tile map](tiles.png)

16 tiles, 5197 mm of seams, **64 pins** and **24 bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/12-girih-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **2.7 kg** printed (shell + 12% infill model; 9.4 kg if printed solid) on
4 screws = 0.66 kg per screw.

Screws measured from the piece's **top-left corner** (x right, y down), all on one level line:

| Screw | x mm | y mm |
|---|---|---|
| 1 | 198 | 92 |
| 2 | 353 | 92 |
| 3 | 567 | 92 |
| 4 | 722 | 92 |

Use plugs rated (in your wall material) for at least 4 kg each; leave each head 2.4 mm off the wall
(the shim from `calibration/keyhole_test.scad`), put the round holes over the heads, slide the piece down 8 mm.



## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_xl_girih.py` (seeded): change its constants and run `python3 tools/flux/build.py 12`.
