# FLUX XL — assembly and hanging guide (designs 11–20)

The ten large pieces are printed as tiles (≤ 250 mm) and glued into one rigid piece. Each design's README has
its tile map (`tiles.png`), the number of pins and keys, the estimated weight and the screw positions.

## What you need
- The tiles (one 3MF per tile in `designs/flux/NN-name/3mf/`, all tiles of a design use the same AMS slots).
- Pins and bowtie keys: `stl/pins.stl`, `stl/keys.stl` (or `3mf/NN-name-pins.3mf` and `-keys.3mf`), any PLA, 0.12–0.16 mm layers, 100 % infill.
- CA glue (thin + gel) or 5-minute / slow 2-part epoxy, a flat table larger than the piece, painter's tape, weights.
- 2–4 Ø4 mm pan/round-head screws and plugs rated for ≥ 4 kg each in your wall; a level; the 2.4 mm shim.

## Before printing the set
1. Print `calibration/joint_test.scad` (~25 min): two blocks, one pin, one key. Push together dry.
   Faces flush, seam closed, key snug → print the set. Too tight → raise `DOWEL_HOLE` / `KEY_CLEAR` in
   `lib/wallart.scad` by 0.05–0.1 mm and rebuild; too loose → lower them.
2. Use the **same filament spool** per colour for all tiles of a piece: colour batches differ, and a colour
   step at a seam is more visible than the seam itself.

## Why the seams disappear
- Tiles butt edge to edge; the front edges are sharp (elephant foot is on the hidden back).
- Pins in teardrop holes at mid-thickness align neighbouring tiles to a flush face; keys in the back lock them.
- Where the design allows it, seams run inside an existing groove or along an existing edge:
  DIFFUSER and METAMORPH (in the gaps between blocks/tiles), DAYLIGHT (between bars and along the noon line),
  FACET (on facet steps), CELLS (tiles are cut along the grout lines — jigsaw).
  GIRIH, CHLADNI, FROST, RIBBON and VORTEX cross the pattern with a hairline seam.
- Each README has `detail.png`: a close-up render centred on a seam crossing.

## Gluing
1. Lay all tiles **face down** on the flat table (the tile map is a front view: mirror it).
2. Dry-fit everything: pins into edge holes, keys into the back pockets. Fix anything that does not close.
3. Glue one row at a time: glue in the dowel holes of one tile, pins in, glue on the edge faces (thin film,
   away from the front edge), push the next tile on, key pockets glued and keys pressed in.
4. Tape across the seams on the back, weigh flat, wipe any squeeze-out on the front at once.
5. Cure fully before lifting (CA ≈ 1 h, epoxy 24 h). Lift by the long edges, never by a corner.

## Hanging
- Screw positions are in each README, measured from the piece's top-left corner. Mark them with a level
  (shaped pieces such as RIBBON have keyholes at different heights).
- Drive each screw until the underside of its head is 2.4 mm off the wall (shim). Hold the piece flat against
  the wall a little above its final position, find the heads through the round holes, slide down 8 mm.
- Weight: every piece is ≤ 1.5 kg per screw estimated (≤ 4 kg per screw even if printed solid). Use the
  **plasterboard** rating of your plug, not the masonry one, unless you are fixing into brick or concrete.

## Not verified
No physical piece has been printed or glued: joint fit, tile flatness over 250 mm, glue strength and the real
weight are untested. Print and glue two tiles first.
