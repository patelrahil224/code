# 04 · CAIRN: the stand as a moment of balance

*One-second read: "a stack of balanced stones".*

| With a phone | Landscape | Empty |
|---|---|---|
| ![](../../renders/04_cairn-phone.png) | ![](../../renders/04_cairn-landscape.png) | ![](../../renders/04_cairn-empty.png) |

## Concept

- **Analogy:** A cairn of flat sea stones topped by a standing stone: footing = basalt base stone, height = slate and sandstone, menhir = the chalk standing stone with the puck set in its cut face
- **Rule:** Lame superellipses |x/a|^n + |y/b|^n = 1, n 2.3-2.8, domed with a superellipse profile and cut flat for a landing; each stone turned a little more than the one below and the stack drifting back so the centre of mass stays over the base
- **Discipline:** Wabi-sabi: irregular, quiet, earthy; SCAMPER rearrange (a stand that looks unstable and is not)

## Parts

| Part | Print file | Colour | Material | Qty | Print size (mm) | Infill | Print pose |
|---|---|---|---|---|---|---|---|
| base_stone | [`print/base_stone.stl`](print/base_stone.stl) | basalt `#2E3133` | PETG | 1 | 141 × 115 × 23 | 35 % | as modelled |
| middle_stone | [`print/middle_stone.stl`](print/middle_stone.stl) | rust `#A95C3B` | PETG | 1 | 112 × 97 × 20 | 25 % | as modelled |
| top_stone | [`print/top_stone.stl`](print/top_stone.stl) | bone `#E9E2D0` | PETG | 1 | 94 × 76 × 17 | 25 % | as modelled |
| standing_stone | [`print/standing_stone.stl`](print/standing_stone.stl) | slate `#56697A` | PETG | 1 | 101 × 128 × 38 | 15 % | Prints cut face down; the dome is the top. |
| head | [`print/head.stl`](print/head.stl) | bone `#E9E2D0` | PETG | 1 | 76 × 76 × 10 | 15 % | rotated, see the 3MF |
| pin | [`print/pin.stl`](print/pin.stl) | bone `#E9E2D0` | PETG | 8 | 6 × 6 × 12 | 100 % | as modelled |

Ready-to-slice plates: [`cairn-base_stone.3mf`](cairn-base_stone.3mf), [`cairn-stones.3mf`](cairn-stones.3mf), [`cairn-standing_stone.3mf`](cairn-standing_stone.3mf). Each plate groups the parts of one colour, already in their print pose.

## Process

- **layer height:** 0.16
- **walls:** 3
- **top bottom layers:** 6
- **supports:** none
- **brim:** none
- **note:** matte or 'stone' textured PETG suits it; ironing off
- Print time and filament use are not given here, because no slicer ran in the build. Read them from Bambu Studio after you load the 3MF.

## Assembly

Stack with the pins (two per joint, glue them): base stone, middle stone, top stone, then the standing stone, cut face forward. Pin and glue the head to the standing stone's face. Lay the cable in the notch, press the puck in, feed the cable through the hole under the head to the back of the standing stone, then down through the three stones and out of the groove under the base stone.

You also need an Apple MagSafe Charger (15 W or 25 W). It presses into the pocket, with the cable in the 6 o'clock notch. For a stand that doesn't charge, print [`calibration/magnet-insert.stl`](../../calibration/magnet-insert.stl) and glue an N52 ring magnet (54.1 × 46 × 2.55 mm) into it. Print [`calibration/fit-test.stl`](../../calibration/fit-test.stl) first.

## Verified

- Puck centre **140 mm** above the desk, phone leaning **22.0°** back from vertical.
- Static tip angle **29°** (rule ≥ 15°), with a 270 g phone and case, the 50 g puck and the estimated part masses. A 1 N tap at puck height leaves a **2.5×** margin.
- All 10 checks in `tools/check.py` pass: watertight, bed, head interface, puck, cable route, 360° phone turn and camera zone, part overlap, walls, overhangs, stability.
