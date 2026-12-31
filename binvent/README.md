# BINVENT: keeps the Mülltonne lid open for air

![Clamped to a bin rim, holding the lid up](renders/on-the-bin.png)

One small clamp and two screws. The lower, smaller screw grips the bin; the upper, bigger screw sets how far the lid stays open. No hardware, no supports.

## Check the fit first

Print `stl/gauge.stl`, a 3 mm slice of the clamp, and hang it on the middle of the front rim. The short leg goes outside.

- It must drop on fully, so the bridge sits on the rim.
- Lower the lid gently. If its front lip lands on the gauge, the clamp still works, but you need a higher setting.
- The notches are 10 mm apart: along the bridge they show the rim width, down the leg the lip depth.

## Print

Open `stl/binvent.3mf` in Bambu Studio (all three parts are already laid out), or load `stl/body.stl`, `stl/height.stl` and `stl/clamp.stl`, exactly as they lie.

| Setting | Value |
|---|---|
| Filament | **PETG**. PLA softens in a hot summer bin |
| Layers / walls / infill | 0.2 mm / 4 / 25 % |
| Supports | off |
| Brim | on for the two screws (tall and slim) |

## Use

1. **Clamp:** hang it on the middle of the front rim, short leg outside. Tighten the lower screw by hand.
2. **Set the height:** turn the upper screw. One turn is 5 mm. Keep at least three turns in the body.
3. **Close the lid** onto the screw.

**Take it off before collection.** Otherwise it can end up in the truck.

![Lowest and highest setting](renders/low-and-high.png)

## What fits

| | |
|---|---|
| Rim width (jaw opening) | 1 to 50 mm |
| Rim lip depth | 10 to 60 mm checked. The outer jaw reaches 42 mm down, the clamp screw presses on the smooth wall 53 to 69 mm down |
| Space above the rim, at the clamp | 20 to 65 mm |

**Where the numbers come from.** The bin standard EN 840-1 checks the hollow in the front rim, where the truck's comb grips, at 33 mm depth. The width of that hollow could not be read (only search excerpts of the standard were available), so the 50 mm opening is a generous margin, not a confirmed maximum. That is why the gauge exists. If your rim is wider, raise `RIM_MAX` in `binvent.scad` (and `SCREW_L` by the same amount).

The lid's own lip hangs down outside the rim. At low settings that lip can rest on the clamp instead of the screw; just turn the screw higher until you see a gap.

**An open gap also lets flies in.** City waste services such as Nuremberg's advise keeping the lid shut for that reason. The gap helps against damp and smell, so in fly season wrap food waste in paper, or cover the gap with fly mesh.

## Status

**Not test-printed yet.** The software checks cover thread fit, collisions, rims 4 to 50 mm wide with lips 10 to 60 mm deep, overhangs and rough strength (10 kg pressed on the lid). If the screws are too tight, raise `CLR` from 0.40 to 0.50.

`python3 build.py` rebuilds and checks everything, `python3 render.py` redraws the pictures.

Earlier spacers that informed this one: [Trash Can Lid Spacer](https://makerworld.com/en/models/2328862-trash-can-lid-spacer), [Garbage Can Spacer](https://makerworld.com/en/models/1617196-garbage-can-spacer), [Wheelie Bin Vent](https://www.printables.com/en/model/2889-wheelie-bin-vent-updated) (seen as search summaries only).
