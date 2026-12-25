# 05 · SPRINGBOARD: the stand as one bent line, drawn twice

*One-second read: "two ribbons bent into a springboard".*

| With a phone | Landscape | Empty |
|---|---|---|
| ![](../../renders/05_springboard-phone.png) | ![](../../renders/05_springboard-landscape.png) | ![](../../renders/05_springboard-empty.png) |

## Concept

- **Analogy:** A diving board and the principle of the cantilever chair: board = the band, fulcrum = the rear riser and bends, diver at the tip = the phone, the springy give of a cantilever = the slight bounce of the PETG band
- **Rule:** A chain of straight lines and clothoids (Euler spirals, curvature linear in arc length, as in road transition curves): foot, 100 deg bend, riser, 150 deg bend, arm; the curvature never jumps
- **Discipline:** Bauhaus economy (one member, one material) with Rams' 'as little design as possible'; TRIZ 15 dynamics (a deliberately flexible member)

## Parts

| Part | Print file | Colour | Material | Qty | Print size (mm) | Infill | Print pose |
|---|---|---|---|---|---|---|---|
| strand_l | [`print/strand_l.stl`](print/strand_l.stl) | deep petrol `#1E4D5C` | PETG | 1 | 193 × 141 × 22 | 100 % | Lies on its side: the side profile is on the plate, the 22 mm width is the print height, layer lines run along the ribbon. |
| strand_r | [`print/strand_r.stl`](print/strand_r.stl) | deep petrol `#1E4D5C` | PETG | 1 | 193 × 141 × 22 | 100 % | Lies on its side: the side profile is on the plate, the 22 mm width is the print height, layer lines run along the ribbon. |
| toe | [`print/toe.stl`](print/toe.stl) | coral `#E8765B` | PETG | 1 | 90 × 14 × 7 | 40 % | as modelled |
| head | [`print/head.stl`](print/head.stl) | coral `#E8765B` | PETG | 1 | 76 × 76 × 10 | 15 % | rotated, see the 3MF |
| pin | [`print/pin.stl`](print/pin.stl) | coral `#E8765B` | PETG | 4 | 6 × 6 × 12 | 100 % | as modelled |

Ready-to-slice plates: [`springboard-strands.3mf`](springboard-strands.3mf), [`springboard-strands-2.3mf`](springboard-strands-2.3mf), [`springboard-coral.3mf`](springboard-coral.3mf). Each plate groups the parts of one colour, already in their print pose.

## Process

- **layer height:** 0.2
- **walls:** 5
- **top bottom layers:** 5
- **supports:** none
- **brim:** 5 mm (tall, narrow parts)
- **note:** solid band (5 walls fill the 7 mm thickness); the band is a spring, not a shell
- Print time and filament use are not given here, because no slicer ran in the build. Read them from Bambu Studio after you load the 3MF.

## Assembly

Pin and glue the coral toe bar across the two feet, then pin and glue the head across the two arms (this squares the frame). Lay the cable in the notch, press the puck in, and let the cable fall through the gap between the ribbons and out at the back.

You also need an Apple MagSafe Charger (15 W or 25 W). It presses into the pocket, with the cable in the 6 o'clock notch. For a stand that doesn't charge, print [`calibration/magnet-insert.stl`](../../calibration/magnet-insert.stl) and glue an N52 ring magnet (54.1 × 46 × 2.55 mm) into it. Print [`calibration/fit-test.stl`](../../calibration/fit-test.stl) first.

## Verified

- Puck centre **133 mm** above the desk, phone leaning **20.4°** back from vertical.
- Static tip angle **20°** (rule ≥ 15°), with a 270 g phone and case, the 50 g puck and the estimated part masses. A 1 N tap at puck height leaves a **1.6×** margin.
- All 10 checks in `tools/check.py` pass: watertight, bed, head interface, puck, cable route, 360° phone turn and camera zone, part overlap, walls, overhangs, stability.
