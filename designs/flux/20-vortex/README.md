# 20 · VORTEX

![VORTEX](render.png)

| On a seam crossing | In a room |
|---|---|
| ![VORTEX close-up](detail.png) | ![VORTEX in a room](room.jpg) |

**The panel as a galaxy seen at an angle.** One-second read: *"a spiral galaxy"*. 1000 × 640 mm on the wall.

## Concept


## Parts
| File | Plate | Slot | Colour | Filament | Size mm (x × y × z) | Volume cm³ |
|---|---|---|---|---|---|---|
| `stl/t00_c0.stl` | t00 | AMS 1 | `#0B1028` | PLA Matte Midnight Blue | 250 × 216 × 9.0 | 451.3 |
| `stl/t00_c1.stl` | t00 | AMS 2 | `#3B2C7E` | PLA Matte Deep Violet | 250 × 169 × 3.0 | 103.5 |
| `stl/t00_c2.stl` | t00 | AMS 3 | `#C23B6E` | PLA Matte Magenta / Raspberry | 250 × 124 × 3.0 | 38.4 |
| `stl/t00_c3.stl` | t00 | AMS 4 | `#FFC75E` | PLA Silk Gold | 211 × 151 × 7.5 | 0.6 |
| `stl/t01_c0.stl` | t01 | AMS 1 | `#0B1028` | PLA Matte Midnight Blue | 250 × 216 × 9.0 | 451.3 |
| `stl/t01_c1.stl` | t01 | AMS 2 | `#3B2C7E` | PLA Matte Deep Violet | 217 × 133 × 3.0 | 48.0 |
| `stl/t01_c2.stl` | t01 | AMS 3 | `#C23B6E` | PLA Matte Magenta / Raspberry | 153 × 83 × 3.0 | 21.0 |
| `stl/t01_c3.stl` | t01 | AMS 4 | `#FFC75E` | PLA Silk Gold | 245 × 196 × 7.5 | 2.9 |
| `stl/pins.stl` | pins | AMS 1 | `#B8B4AC` | any PLA (pins) | 92 × 28 × 20.0 | 9.4 |
| `stl/keys.stl` | keys | AMS 1 | `#B8B4AC` | any PLA (keys) | 224 × 52 × 2.6 | 13.3 |

3MF (one multi-part object per plate, colours pre-assigned): `3mf/ (14 files)`

## Print settings (Bambu Lab P2S, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | face up, one tile per plate (same 4 AMS slots) |
| layer height | 0.2 |
| walls | 3 |
| top bottom | 4 / 4 |
| infill | 10% gyroid |
| supports | none |
| colour changes | colour by height (z = 9, 12 and 15 mm); the gold stars add a few on sky tiles: 2–9 changes per tile |

**Print time / filament:** Not given: no slicer was run for this repository. Slice the 3MF in Bambu Studio for time and grams.

## Tiles and assembly
![tile map](tiles.png)

12 tiles, 3631 mm of seams, **38 pins** and **17 bowtie keys**
(print `stl/pins.stl` and `stl/keys.stl`, or `3mf/20-vortex-pins.3mf` and `-keys.3mf`). One 3MF per tile in `3mf/`.

1. Print `calibration/joint_test.scad` first and check the pin and key fit (dry).
2. Lay the tiles **face down** on a flat, clean table in the map's mirror image.
3. Dry-fit row by row: pins into the edge holes, keys into the back pockets. Front faces must be flush.
4. Glue: CA (or 2-part epoxy for more open time) in the dowel holes and pockets, push the seams closed,
   weigh the tiles flat until cured. Wipe squeeze-out on the front immediately.
5. Hang only after full cure (CA: 1 h; epoxy: 24 h).

## Hanging
Estimated weight **2.0 kg** printed (shell + 12% infill model; 7.0 kg if printed solid) on
4 screws = 0.50 kg per screw.

Screws measured from the piece's **top-left corner** (x right, y down), all on one level line:

| Screw | x mm | y mm |
|---|---|---|
| 1 | 210 | 76 |
| 2 | 383 | 76 |
| 3 | 617 | 76 |
| 4 | 790 | 76 |

Use plugs rated (in your wall material) for at least 4 kg each; leave each head 2.4 mm off the wall
(the shim from `calibration/keyhole_test.scad`), put the round holes over the heads, slide the piece down 8 mm.



## Edit
Open `art.scad` in OpenSCAD: every dimension is a named variable at the top; `PART="assembly"` previews in colour.
Generative data comes from `tools/flux/gen_xl_vortex.py` (seeded): change its constants and run `python3 tools/flux/build.py 20`.
