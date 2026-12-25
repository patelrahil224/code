# Printing guide — Bambu Studio / OrcaSlicer

## Workflow for any clock

1. **Calibrate once.** Print `calibration/hand_fit_test.scad`. Try each tab on
   your movement, then put the best bores into `lib/clock.scad` and rebuild:
   `python3 tools/build.py`.
2. **Open `designs/NN_name/NN_name.3mf`**, or drag in all the STLs from `stl/`.
   When asked *"Load these files as a single object with multiple parts?"*,
   choose **Yes**. The body parts are modelled in one shared coordinate frame,
   so they snap together exactly.
3. **Assign filaments per part** using the table in that design's README (AMS
   slot column).
4. **Move the hands and feet** into their own plate (Plate 2). They print best
   at 0.12 mm, 100 % infill, without a brim.
5. **Apply the design's settings** (layer height, walls, infill) from its
   README. The defaults below cover everything that isn't listed there.

## Defaults (0.4 mm nozzle, textured PEI plate)

| Setting | Body | Hands |
|---|---|---|
| Layer height | 0.2 mm (0.16 for line-work) | 0.12 mm |
| Wall loops | 2–3 | 4 |
| Top / bottom shells | 4 / 4 | — |
| Sparse infill | 10–15 % gyroid | 100 % |
| Seam | aligned, back | — |
| Ironing | optional, top surfaces only | off |
| Supports | **off** (no design needs them) | off |
| Prime tower (AMS) | on, 35 mm wide | — |
| Flush into infill / objects | on: saves 20–30 % purge on inlay designs | — |

## Colour strategies used

| Strategy | Designs | Tip |
|---|---|---|
| **Colour by height**: each colour starts at a fixed z | KINTSUGI, TERRAIN, NIGHTINGALE, DISSONANCE, TURING, TRUCHET, GROOVE, VIBRATION | Few changes per layer, so purge is cheap |
| **Flush inlay**: the colour is the top 1 mm | NEOPLASTIC, TYPECROP | Printing face-down puts the inlay in the first layers and gives a glass-flat face |
| **Separate prints, assembled** | VIBRATION grille, ASTROLABE rete | Print flat; glue with CA on the pegs |
| **Mono + light** | COFFER, ROSE WINDOW, GNOMON, ORIGAMI, GUILLOCHÉ, HARMONOGRAPH | Matte or marble PLA shows relief best; silk shows line-work best |

## Filament count per design

1 colour: 03, 06, 07, 13, 19, 20 · 2 colours: 01, 02, 05, 09, 14, 15, 18 · 3 colours: 10, 12, 16, 17 · 4 colours: 04, 11 · 5 colours: 08

## Assembly

1. Glue the three stand-off feet into the back sockets with CA. The keyhole
   foot goes at the top.
2. Movement: rubber washer → dial (back) → metal washer → hex nut. Tighten by
   hand plus a quarter turn.
3. Push on the hour hand pointing at 12. Then the minute hand at 12, then
   (optionally) the second hand.
4. Check that no hand touches the dial or another hand through a full turn.
   If one does, bend nothing: the printed hands are rigid, so raise
   `HOUR_Z`/`COLLAR_H` instead, or use a movement with a longer shaft.

## Bed-size notes

- X1C / X1E / P1S / P1P / A1 (256 mm): every design fits as-is.
- H2D: every design fits, with room to print the hands on the same plate.
- A1 mini (180 mm): scale to 72 %. Keep the hands at 100 % scale and shorten
  them in the `.scad` file (`MIN_LEN`, the hand lengths), because the bores
  must not scale.
