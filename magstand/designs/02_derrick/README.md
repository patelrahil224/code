# 02 · DERRICK: the stand as a crane lifting the phone

*One-second read: "a little crane holding up the phone".*

| With a phone | Landscape | Empty |
|---|---|---|
| ![](../../renders/02_derrick-phone.png) | ![](../../renders/02_derrick-landscape.png) | ![](../../renders/02_derrick-empty.png) |

## Concept

- **Analogy:** Tower crane: load = the phone, hook block = the head, jib = the red truss, counter-jib weight = the graphite box, mast = the lattice tower, outriggers = the graphite X base
- **Rule:** Statics as form-giver: Warren truss jib, diamond-lattice mast (every window apex-up, sides 30 deg from vertical), outriggers spread past the centre of mass
- **Discipline:** Russian Constructivism, honest members, red/black/cream; TRIZ 8 anti-weight (counterweight)

## Parts

| Part | Print file | Colour | Material | Qty | Print size (mm) | Infill | Print pose |
|---|---|---|---|---|---|---|---|
| base | [`print/base.stl`](print/base.stl) | graphite `#2B2B2B` | PETG | 1 | 176 × 233 × 14 | 25 % | as modelled |
| mast | [`print/mast.stl`](print/mast.stl) | signal red `#C8372D` | PETG | 1 | 30 × 30 × 204 | 15 % | as modelled |
| jib | [`print/jib.stl`](print/jib.stl) | signal red `#C8372D` | PETG | 1 | 30 × 161 × 12 | 15 % | rotated, see the 3MF |
| counterweight | [`print/counterweight.stl`](print/counterweight.stl) | graphite `#2B2B2B` | PETG | 1 | 44 × 36 × 52 | 40 % | as modelled |
| hook | [`print/hook.stl`](print/hook.stl) | graphite `#2B2B2B` | PETG | 1 | 72 × 157 × 6 | 15 % | rotated, see the 3MF |
| head | [`print/head.stl`](print/head.stl) | cream `#EDE6D6` | PETG | 1 | 76 × 76 × 10 | 15 % | rotated, see the 3MF |
| pin | [`print/pin.stl`](print/pin.stl) | cream `#EDE6D6` | PETG | 2 | 6 × 6 × 12 | 100 % | as modelled |

Ready-to-slice plates: [`derrick-graphite.3mf`](derrick-graphite.3mf), [`derrick-graphite-2.3mf`](derrick-graphite-2.3mf), [`derrick-red.3mf`](derrick-red.3mf), [`derrick-cream.3mf`](derrick-cream.3mf). Each plate groups the parts of one colour, already in their print pose.

## Process

- **layer height:** 0.2
- **walls:** 4
- **top bottom layers:** 5
- **supports:** none
- **brim:** none (mast: 5 mm brim if the plate is not freshly cleaned)
- Print time and filament use are not given here, because no slicer ran in the build. Read them from Bambu Studio after you load the 3MF.

## Assembly

Glue the mast into the hub of the base, drop the jib into the slot on the mast cap, slide the counterweight over the rear of the jib. Pin and glue the head to the hook (the pins show behind the hook like rivets) and push the hanger up through the slot at the jib tip. Lay the cable in the notch, press the puck in, let the cable hang straight down and run it back through the tunnel under the hub.

You also need an Apple MagSafe Charger (15 W or 25 W). It presses into the pocket, with the cable in the 6 o'clock notch. For a stand that doesn't charge, print [`calibration/magnet-insert.stl`](../../calibration/magnet-insert.stl) and glue an N52 ring magnet (54.1 × 46 × 2.55 mm) into it. Print [`calibration/fit-test.stl`](../../calibration/fit-test.stl) first.

## Verified

- Puck centre **112 mm** above the desk, phone leaning **15.0°** back from vertical.
- Static tip angle **35°** (rule ≥ 15°), with a 270 g phone and case, the 50 g puck and the estimated part masses. A 1 N tap at puck height leaves a **4.2×** margin.
- All 10 checks in `tools/check.py` pass: watertight, bed, head interface, puck, cable route, 360° phone turn and camera zone, part overlap, walls, overhangs, stability.
