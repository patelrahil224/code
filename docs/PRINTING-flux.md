# FLUX — printing guide (Bambu Lab P2S, 0.4 mm nozzle, AMS)

## Before the first panel
1. Print `calibration/keyhole_test.scad` (block + shim, ~15 min). Hang the block on your screw.
   If the head binds, raise `KH_HEAD_D` or `KH_CAV` in `lib/wallart.scad` and rebuild: every panel follows.
2. Dry PLA if it has been open for weeks. Matte PLA hides layer lines best on relief.

## Loading a design
- Open `designs/flux/NN-name/NN-name.3mf` (or `NN-name-p1.3mf` … for multi-panel designs).
  Each plate is one object made of colour parts; colours are pre-assigned by part. If your slicer
  splits them into separate objects, select all and *Assemble* (they share one coordinate frame).
- Map each part to the AMS slot listed in the design README ("Slot").
- Orientation: as exported, **face up, wall side on the plate**. No supports anywhere.
- Textured PEI plate: the wall side comes out with a fine texture, which nobody sees and which grips the wall.

## Default settings
| Setting | Value | Why |
|---|---|---|
| Layer height | 0.2 mm (TWOFACE 0.16 mm) | terraces are multiples of 0.2 / 0.4 |
| Walls | 3 (FIN 2: its fins are 1.25 mm = 2 lines) | stiffness of 8 mm slabs |
| Top / bottom | 4 / 4 | flat colour fields |
| Infill | 10–12 % gyroid | ~40 % of the solid weight |
| Supports | off | every overhang ≤ 45°, only the keyhole cavities bridge (9.5 mm) |
| Brim | off (on for FIN if your plate is worn) | |
| Prime tower | on (multi-colour) | |

## Colour strategy and purge
Most panels change colour **by height**: the AMS changes filament only a few times per print
(RIPPLE 3, PORTAL 3, STRATA 7 per panel, STREAM/HALFTONE/FIN/MOIRÉ: a few layers). SUNRISE needs 17–19 per
panel, because its water reflections share layers with the sky, and each panel has its own four filaments.
Two panels mix colours inside the same layers because that *is* the concept:
- **WEAVE**: three strand colours share ≈ 28 layers (≈ 80 changes).
- **TWOFACE**: two picture colours on every prism layer (≈ 62 changes).
For those two, set *Flushing volumes → multiplier* 0.6–0.7 and enable *Flush into infill*.
Expect roughly 0.3–0.5 g per change (community figures; calibrate for your colour pairs).

## Material
PLA for normal indoor walls. **PLA softens above ~50 °C**: for sunny walls, near radiators or in
bathrooms print in PETG (same files; raise the keyhole clearance by 0.1 mm).

## Hanging
See each design README for screw positions. Use a level; multi-panel sets (SUNRISE, STRATA) hang
all screws on one level line. Drive each screw until the underside of its head is 2.4 mm off the wall
(the printed shim), slide the panel down 8 mm.

## What has not been verified
No slicer ran in this repository, so print times and filament weights are not given.
**Print one panel first** (see the main report) before a series: no software check replaces a test print.
