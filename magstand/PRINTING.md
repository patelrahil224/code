# Printing guide: MAGSTAND

Printer: Bambu Lab P2S (any 256 mm-bed FDM printer works), 0.4 mm nozzle, textured PEI plate. Filament: **PETG** for every part.

## General settings

| Setting | Value | Why |
|---|---|---|
| Layer height | 0.2 mm (0.16 mm for SHUKHOV and CAIRN, which have visible curves) | research §2.5 |
| Walls | 4 (SPRINGBOARD ribbons: 5, which makes them solid) | 1.6 mm structural walls |
| Top and bottom layers | 5 | — |
| Infill | as given in each design's README (15–40 % gyroid; pins 100 %) | heavier bases help stability |
| Supports | **none, for every part** | the checker allows no overhang over 45° except declared bridges ≤ 10 mm |
| Elephant-foot compensation | 0.15 mm | the parts also carry a 0.6 mm 45° chamfer at the base |
| Brim | only SPRINGBOARD's tall ribbons and DERRICK's mast (5 mm) | tall, narrow parts |

Open each design's `*.3mf`. Each file is one colour group, with the parts already in their print pose. Assign the filament and slice.

## Order

1. `calibration/fit-test.stl`, about 20 min. Check the puck fit before anything else.
2. The pins (`calibration/pin.stl`). A design's README says how many it needs.
3. The design's parts.

## Per-design notes

- **ECLIPSE:** the ring lies flat with its back on the plate, 208 × 185 mm. The horizon block stands on its base. The cable groove under it is a 7 mm bridge.
- **DERRICK:** the mast stands 204 mm tall: print it slowly, with a brim. The jib lies on its side. The base and the tunnel under the hub are a 7 mm bridge.
- **SHUKHOV:** print it upright. Slow the outer walls, and turn on "avoid crossing walls" for clean struts. The diamond plate leans 20° and needs no support.
- **CAIRN:** every stone prints flat side down. The standing stone prints cut face down, and the short cable groove under the head is a 6.5 mm bridge. A matte or "stone" PETG looks best.
- **SPRINGBOARD:** each ribbon lies on its side, so the side profile sits on the plate and the layer lines run along the ribbon. Each ribbon needs a plate of its own (193 × 141 mm).

## After printing

Glue the pins with epoxy or CA. Press the puck into the pocket with the cable in the 6 o'clock notch, and route the cable as the design's README says.
