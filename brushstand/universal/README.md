# UNIVERSAL: one stand for almost every charger

![Three different chargers in the same print](../renders/universal-in-use.png)

A low ring with four printed spring fingers. Push your charger in and the fingers close around it. No measuring, no tools, no settings.

![From above: empty, and holding three different chargers](../renders/universal-top.png)

## For you: three steps

1. **Print** `stl/universal-1.stl` (one brush) or `stl/universal-2.stl` (two brushes). Use **PETG**, 0.2 mm layers, 3 walls, **no supports**. Wiggle each finger once to make sure it moves freely.
2. **Turn** the charger so its cable points to the opening at the back.
3. **Push** the charger down into the middle. Done.

## What fits

| Fits | Does not fit |
|---|---|
| Chargers 40 to 64 mm across, round or oval: the usual pin chargers and flat round ones | Glass chargers, and anything wider than 64 mm |
| Any charger height and any brush: nothing reaches up to them | A cable sleeve thicker than about 7 mm |

**Not yet test-printed.** The bending figures are calculated (at most about 1.4 % strain at 64 mm; PETG gives way at about 4 %). Use PETG: PLA slowly loses its spring.

## For makers

`python3 universal.py` builds and checks (fit across five footprints, fingers never touching, cable path open, wall and overhang). `--selftest` proves each check can fail. `python3 render.py` draws the pictures. All sizes are constants at the top of `universal.py`.
