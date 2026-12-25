# Movement interface & design-for-manufacture rules

Every clock in this collection uses the same movement interface, defined once
in [`lib/clock.scad`](../lib/clock.scad). The numbers below come from the deep
research (see `reports/Wall clock design methodology.md` and
`research_notes/…/movement_and_dfm_specs.md`). Where sources disagreed, the
value chosen for the CAD is the safe one.

## The movement

| Item | Typical value | Used in CAD |
|---|---|---|
| Body (Amazon "12888" silent sweep, Bambu Clock Kit 011 class) | 56 × 56 × 16 mm | 57.5 mm square pocket (when needed), 18 mm stand-off feet |
| Threaded bushing | 7.7–8.0 mm (M8 / 5⁄16″ class) | **8.6 mm** clearance hole (`SHAFT_HOLE`) |
| Usable dial thickness | thread length − ~3 mm (washer + nut) | **3.0 mm** at the shaft (`HUB_T`) — works with 17 mm shafts (9.5 mm thread) and Kit 011 |
| Hour-hand bore | 5.0–5.5 mm, round | **5.15 mm** (`HOUR_BORE`) |
| Minute-hand bore | 3.15–3.55 mm, two flats | **3.20 mm, flats 2.6 mm apart** (`MIN_BORE`, `MIN_FLAT`) |
| Second-hand pin | ≈ 1.0 mm | 1.0 mm (`SEC_BORE`) — or use the kit's metal hand |
| Standard-torque hand limit | minute hand ≲ 127 mm (5″) | printed minute hands **80–104 mm**, 1.2 mm thick (≈ 1 g) |
| Hand stack above the dial | hour ≈ +3.5, minute ≈ +6, second ≈ +8.5 mm | used for previews and the clearance check |

> **Measure before you print.** Hand bores vary by ±0.3 mm between brands.
> Print [`calibration/hand_fit_test.scad`](../calibration/hand_fit_test.scad)
> (5 hour bores, 5 minute bores, 3 shaft holes; 15 min) and copy the best
> values into `lib/clock.scad`. Every clock picks them up automatically.

## The clearance rule (why every design looks the way it does)

The **face datum** is the surface the nut clamps on. Inside the circle the
minute hand sweeps, nothing may rise more than **+2.0 mm** above that datum,
or the hour hand will hit it. Relief going *down* is unlimited. Outside the
sweep, anything goes.

This one rule produced most of the design moves in this collection:

- **COFFER** cuts everything down into a 12 mm slab, so the rib tops *are* the datum.
- **VIBRATION** lifts the hub on a hollow platform, so the floating grille is the datum.
- **PHYLLO** is shaped like a bowl: the florets are low under the hands and swell at the rim.
- **TERRAIN** keeps the mountains outside the sweep: the lagoon holds the hub.
- **NEOPLASTIC** uses flush colour inlays inside the sweep and raised planes outside it.

`tools/build.py` checks the rule automatically on every body part (see `check_design`).

## Bambu Lab printing rules used

| Rule | Value |
|---|---|
| Single-piece outline | ≤ 250 mm (X1C/P1S/P1P/A1 bed 256 mm). All 20 designs fit. ASTROLABE (236 × 252) and NEOPLASTIC (240 × 248) are the tightest |
| A1 mini (180 mm) | scale designs to 72 % (`scale` in the slicer) and use a mini movement, or split the dial |
| Minimum positive feature | 0.8 mm (2 extrusion widths); line-work uses 0.9 mm |
| Structural walls | ≥ 1.2 mm; fins 1.6 mm with 4 perimeters |
| Overhangs | none > 45°; every design prints face-up with **no supports** |
| Multi-colour | one STL body per colour, all sharing one coordinate frame. Colour changes are by height or inlay, so purge stays small |
| Fits | glued pegs 6.0 mm into 6.3 mm sockets; grille pegs 2.8 mm into 3.1 mm holes |
| Material | PLA for indoor use. Use PETG or ASA for a sunny wall: PLA creeps above about 50 °C |

## Hanging

There are two ways to hang a clock. Use both together on asymmetric designs
(NEOPLASTIC, NAUTILUS, NIGHTINGALE):

1. **The movement's own hanger loop** on a nail or screw.
2. **Stand-off feet:** three printed feet (`PART="foot"` ×2, `PART="foot_key"` ×1)
   glued with CA into the 2.4 mm sockets on the back. They hold the dial 18 mm
   off the wall, which hides the 16 mm movement and casts a floating shadow.
   The keyhole foot takes a 4 mm screw.

## Changing movement

All of these values are variables at the top of `lib/clock.scad`:

- **High-torque movement** for longer hands: raise `MAX_MIN_HAND`.
- **Longer shaft** for a thicker clamp: raise `HUB_T`. Designs whose face is
  thicker than `HUB_T` already pocket the back automatically.
