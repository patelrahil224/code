# 03 · SHUKHOV: the stand as a structure made only of straight lines

*One-second read: "a tiny lattice cooling tower carrying a dish".*

| With a phone | Landscape | Empty |
|---|---|---|
| ![](../../renders/03_shukhov-phone.png) | ![](../../renders/03_shukhov-landscape.png) | ![](../../renders/03_shukhov-empty.png) |

## Concept

- **Analogy:** Shukhov's hyperboloid radio towers: tower = stand, antenna dish = head, steel rods = printed straight struts, ring beams = base ring and top ring
- **Rule:** Hyperboloid of one sheet as a ruled surface: two rings of 16 points, the top ring turned by +-110 deg, every pair joined by a straight strut; the two families cross into a diamond lattice with a waist
- **Discipline:** Structural expressionism (Shukhov, Candela, Nervi): the structure is the ornament; SCAMPER eliminate (no walls, only lines)

## Parts

| Part | Print file | Colour | Material | Qty | Print size (mm) | Infill | Print pose |
|---|---|---|---|---|---|---|---|
| tower | [`print/tower.stl`](print/tower.stl) | cobalt `#2C4F9E` | PETG | 1 | 160 × 160 × 202 | 30 % | Upright as modelled. Struts lean at most 37 deg. |
| head | [`print/head.stl`](print/head.stl) | warm white `#F1EFEA` | PETG | 1 | 76 × 76 × 10 | 15 % | rotated, see the 3MF |
| pin | [`print/pin.stl`](print/pin.stl) | warm white `#F1EFEA` | PETG | 2 | 6 × 6 × 12 | 100 % | as modelled |

Ready-to-slice plates: [`shukhov-tower.3mf`](shukhov-tower.3mf), [`shukhov-head.3mf`](shukhov-head.3mf). Each plate groups the parts of one colour, already in their print pose.

## Process

- **layer height:** 0.16
- **walls:** 3
- **top bottom layers:** 5
- **supports:** none
- **brim:** none
- **note:** 0.16 mm layers and 'avoid crossing walls' give the cleanest struts; slow outer walls to 60 mm/s
- Print time and filament use are not given here, because no slicer ran in the build. Read them from Bambu Studio after you load the 3MF.

## Assembly

Pin and glue the head to the plate on top of the tower. Lay the cable in the notch, press the puck in, take the cable back through the hole in the plate, down the empty core of the tower, through the hole in the plinth and out of the groove at the back.

You also need an Apple MagSafe Charger (15 W or 25 W). It presses into the pocket, with the cable in the 6 o'clock notch. For a stand that doesn't charge, print [`calibration/magnet-insert.stl`](../../calibration/magnet-insert.stl) and glue an N52 ring magnet (54.1 × 46 × 2.55 mm) into it. Print [`calibration/fit-test.stl`](../../calibration/fit-test.stl) first.

## Verified

- Puck centre **170 mm** above the desk, phone leaning **20.0°** back from vertical.
- Static tip angle **28°** (rule ≥ 15°), with a 270 g phone and case, the 50 g puck and the estimated part masses. A 1 N tap at puck height leaves a **2.0×** margin.
- All 10 checks in `tools/check.py` pass: watertight, bed, head interface, puck, cable route, 360° phone turn and camera zone, part overlap, walls, overhangs, stability.
