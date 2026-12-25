# Interface and constraints: MAGSTAND

Every number here is set **once**, in [`lib/magstand.scad`](lib/magstand.scad), and read by the checker from the SCAD echo. Sources and status are in [`docs/SPEC-magstand.md`](../docs/SPEC-magstand.md).

## The head (head frame: face at z = 0 looking +z, +y up, 6 o'clock = −y)

```
            ┌───────── boss Ø 60, 3.7 high ─────────┐
  face z=0  │  ┌── pocket Ø 56.2, 3.5 deep ──────┐  │   puck 15 W: Ø 55.9 × 5.5 (stands 2.0 proud)
            │  │  6 crush ribs → Ø 55.3          │  │   puck 25 W: Ø 55.4 × 4.5 (stands 1.0 proud)
  z=-3.7  ──┴──┴──── floor, Ø 14 push-out hole ──┴──┴──  flange Ø 76, 6 thick (head total 9.7)
  z=-9.7    pins Ø 6 at (±31, 0): 5 into the head, 8 into the structure
            cable: 8.5 mm notch at 6 o'clock, open to the face
```

| Constant | Value | Status |
|---|---|---|
| `POCKET_D`, `POCKET_DEPTH` | 56.2, 3.5 | derived, so **print the fit test** |
| `RIB_N`, `RIB_ID` | 6, 55.3 | derived |
| `BOSS_R`, `BOSS_H`, `FLANGE_R`, `HEAD_T` | 30, 3.7, 38, 9.7 | — |
| `RELIEF_W`, `CABLE_W`, `CABLE_D` | 8.5, 4.6, 4.0 | cable and strain-relief sizes **unconfirmed** |
| `PIN_D`, `PIN_X`, `PIN_CLR` | 6.0, 31, 0.15 | — |

## The phone envelope

| Constant | Value | Status |
|---|---|---|
| `PHONE_H × PHONE_W × PHONE_T` | 167.2 × 81.8 × 11.4 mm (iPhone 16 Pro Max + 2.1 mm case) | sourced |
| `PHONE_G` | 270 g | sourced plus case estimate |
| `RING_TOL`, `R_SWEEP` | 5 mm, 98 mm (the phone turns freely inside this radius) | ring offset **unconfirmed** |
| `CAM_R`, `CAM_DEPTH` | the camera plateau sits outside r = 30.5 and stands 4.5 mm proud | plateau outline **unconfirmed** |

## Rules the checker enforces

| Rule | Limit |
|---|---|
| bed | ≤ 240 mm per axis, flat on z = 0, ≥ 300 mm² contact (small parts ≥ 60 % of their footprint) |
| wall | nothing thinner than 1.2 mm over 3 layers |
| overhang | ≤ 45° from vertical; declared bridges ≤ 10 mm |
| recline | 15–25° |
| phone | 360° turn free of the stand; camera zone free; ≥ 3 mm above the desk |
| puck and cable | both puck sizes and the strain relief free; cable route (Ø 4) free and reaching the desk |
| stability | tip angle ≥ 15°; a 1 N tap at puck height cannot tip the stand |
| colour bodies | overlap ≤ 1 mm³ |

## Adding a design

Include the library, place the head with `place_head(C, recline)`, call `iface_echo(C, recline, CABLE)` with a cable polyline, give every part a `PART` branch, and describe the parts in `meta.json` (colour, `print_rotate`, infill, plate, bridges). Then add a row to `docs/morph-magstand.json`, and run build and check.
