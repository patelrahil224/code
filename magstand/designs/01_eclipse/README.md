# 01 · ECLIPSE: the stand as a sunset

*One-second read: "a sun setting behind the phone".*

| With a phone | Landscape | Empty |
|---|---|---|
| ![](../../renders/01_eclipse-phone.png) | ![](../../renders/01_eclipse-landscape.png) | ![](../../renders/01_eclipse-empty.png) |

## Concept

- **Analogy:** Total eclipse at the horizon: sun = gold ring, moon = the phone, horizon = ink block, corona = the rim left visible around the phone
- **Rule:** Concentric circles and one chord: ring, hub and puck share one centre; the horizon chord cuts the ring 0.65 R below it; spokes on the ring's thirds
- **Discipline:** Art Deco sunburst geometry cut back to Japanese ma; TRIZ 7 nesting

## Parts

| Part | Print file | Colour | Material | Qty | Print size (mm) | Infill | Print pose |
|---|---|---|---|---|---|---|---|
| ring | [`print/ring.stl`](print/ring.stl) | warm gold `#D9A441` | PETG | 1 | 208 × 185 × 15 | 20 % | Lies flat, back down; the puck pocket faces up. |
| horizon | [`print/horizon.stl`](print/horizon.stl) | deep ink `#1F2A44` | PETG | 1 | 228 × 78 × 42 | 25 % | Stands on its base; slots and cable hole open at the top. |

Ready-to-slice plates: [`eclipse-ring.3mf`](eclipse-ring.3mf), [`eclipse-horizon.3mf`](eclipse-horizon.3mf). Each plate groups the parts of one colour, already in their print pose.

## Process

- **layer height:** 0.2
- **walls:** 4
- **top bottom layers:** 5
- **supports:** none
- **brim:** none
- Print time and filament use are not given here, because no slicer ran in the build. Read them from Bambu Studio after you load the 3MF.

## Assembly

Lay the cable into the notch at 6 o'clock, press the puck into the pocket, take the cable back through the gap under the hub, down through the hole in the horizon and out of the groove at the back. Push the ring's two tenons into the horizon (glue optional).

You also need an Apple MagSafe Charger (15 W or 25 W). It presses into the pocket, with the cable in the 6 o'clock notch. For a stand that doesn't charge, print [`calibration/magnet-insert.stl`](../../calibration/magnet-insert.stl) and glue an N52 ring magnet (54.1 × 46 × 2.55 mm) into it. Print [`calibration/fit-test.stl`](../../calibration/fit-test.stl) first.

## Verified

- Puck centre **108 mm** above the desk, phone leaning **18.0°** back from vertical.
- Static tip angle **25°** (rule ≥ 15°), with a 270 g phone and case, the 50 g puck and the estimated part masses. A 1 N tap at puck height leaves a **2.4×** margin.
- All 10 checks in `tools/check.py` pass: watertight, bed, head interface, puck, cable route, 360° phone turn and camera zone, part overlap, walls, overhangs, stability.
