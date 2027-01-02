# 14 · RIBBON

![RIBBON](render.png)

| On a seam crossing | In a room |
|---|---|
| ![RIBBON close-up](detail.png) | ![RIBBON in a room](room.jpg) |

**The panel as one brushstroke of wind.** One-second read: *"flowing ribbons, a brushstroke"*. 997 × 492 mm on the wall.

## Concept


## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/t00_c0.stl` | t00 | AMS 1 | `#F6DCA8` | PLA Matte Sand / Cream | 233 × 127 × 9.0 | 148.5 |
| `stl/t00_c1.stl` | t00 | AMS 2 | `#F0A057` | PLA Matte Mandarin / Apricot | 233 × 126 × 6.0 | 99.9 |
| `stl/t01_c0.stl` | t01 | AMS 1 | `#F6DCA8` | PLA Matte Sand / Cream | 245 × 140 × 9.0 | 147.6 |
| `stl/t01_c2.stl` | t01 | AMS 3 | `#D24A3A` | PLA Matte Scarlet / Coral | 188 × 99 × 9.0 | 42.9 |
| `stl/t01_c3.stl` | t01 | AMS 4 | `#54203F` | PLA Matte Plum | 206 × 140 × 12.0 | 142.5 |
| `stl/t02_c0.stl` | t02 | AMS 1 | `#F6DCA8` | PLA Matte Sand / Cream | 250 × 146 × 9.0 | 196.4 |
| `stl/t02_c2.stl` | t02 | AMS 3 | `#D24A3A` | PLA Matte Scarlet / Coral | 212 × 73 × 9.0 | 33.0 |
| `stl/t02_c3.stl` | t02 | AMS 4 | `#54203F` | PLA Matte Plum | 250 × 146 × 12.0 | 221.5 |
| `stl/pins.stl` | pins | AMS 1 | `#B8B4AC` | any PLA (pins) | 92 × 20 × 20.0 | 6.7 |
| `stl/keys.stl` | keys | AMS 1 | `#B8B4AC` | any PLA (keys) | 224 × 52 × 2.6 | 13.3 |

3MF (one multi-part object per plate, colours pre-assigned): `3mf/ (16 files)`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one tile per plate (same 4 AMS slots) |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 10% gyroid |
| supports | none |
| colour changes | colour by ribbon: ≤ 3 changes per layer while two ribbons overlap a tile |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Tiles and assembly
![tile map](tiles.png)

14 tiles, 2339 mm of seams, **27 pins** and **17 bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/14-ribbon-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **1.4 kg** printed (shell + 12% infill model; 5.8 kg if printed solid) on
4 screws = 0.34 kg per screw.

Screws measured from the piece's **top-left corner** (x right, y down), **at different heights** (shaped piece): mark each one:

| Screw | x mm | y mm |
|---|---|---|
| 1 | 207 | 43 |
| 2 | 368 | 39 |
| 3 | 673 | 107 |
| 4 | 851 | 39 |

Use plugs rated (in your wall material) for at least 4 kg each; leave each head 2.4 mm off the wall
(the shim from `calibration/keyhole_test.scad`), put the round holes over the heads, slide the piece down 8 mm.



## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_xl_ribbon.py` (seeded): change its constants and run `python3 tools/flux/build.py 14`.
