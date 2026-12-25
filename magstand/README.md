# MAGSTAND: five MagSafe phone stands

Five original, 3D-printable desk and nightstand stands. Each holds an iPhone by MagSafe: the official **Apple MagSafe Charger** (15 W or 25 W) presses into a shared head. A printed magnet insert makes any stand non-charging. In every design the phone can **turn a full 360°** on the magnet, for portrait, landscape and StandBy, without touching the stand or the desk.

![Contact sheet](../gallery/magstand-contact-sheet.jpg)

| | Design | One-second read | Puck height | Colours |
|---|---|---|---|---|
| [![](renders/01_eclipse-phone.png)](designs/01_eclipse/README.md) | **01 · ECLIPSE**: the stand as a sunset | a sun setting behind the phone | 108 mm | gold, ink |
| [![](renders/02_derrick-phone.png)](designs/02_derrick/README.md) | **02 · DERRICK**: the stand as a crane lifting the phone | a little crane holding up the phone | 112 mm | red, graphite, cream |
| [![](renders/03_shukhov-phone.png)](designs/03_shukhov/README.md) | **03 · SHUKHOV**: the stand as a structure made only of straight lines | a tiny lattice cooling tower carrying a dish | 170 mm (video calls) | cobalt, warm white |
| [![](renders/04_cairn-phone.png)](designs/04_cairn/README.md) | **04 · CAIRN**: the stand as a moment of balance | a stack of balanced stones | 140 mm | basalt, rust, bone, slate |
| [![](renders/05_springboard-phone.png)](designs/05_springboard/README.md) | **05 · SPRINGBOARD**: the stand as one bent line, drawn twice | two ribbons bent into a springboard | 133 mm | petrol, coral |

## Print this first

**[`calibration/fit-test.stl`](calibration/fit-test.stl)** is the standard head on its own (76 × 76 × 10 mm). Press your puck in. It should need a firm push and should stay put when you pull the phone off. The pocket is Ø 56.2 mm with six crush ribs to Ø 55.3, so it grips both the 15 W puck (Ø 55.9) and the 25 W puck (Ø 55.4). If yours doesn't fit, change `POCKET_D` or `RIB_ID` in [`lib/magstand.scad`](lib/magstand.scad), and all five designs follow. For a stand that doesn't charge, print [`calibration/magnet-insert.stl`](calibration/magnet-insert.stl) and glue in an N52 ring magnet (54.1 × 46 × 2.55 mm).

## How the designs were made

The method is in [`docs/DESIGN_BRIEFS-magstand.md`](../docs/DESIGN_BRIEFS-magstand.md), the research is in [`reports/MagSafe stand design methodology.md`](../reports/MagSafe%20stand%20design%20methodology.md), and the review is in [`docs/REVIEW-magstand.md`](../docs/REVIEW-magstand.md).

1. **Reframe the stand** (Dorst): a sunset, a crane, a lattice tower, a cairn, a gesture. A frame was kept only if it changed the load path, the footprint or the number of parts.
2. **Map a far analogy explicitly**, for example jib → truss, hook block → head, counter-jib → ballast box.
3. **Generate the form with a rule:** concentric circles and a chord, truss statics, a ruled hyperboloid, seeded superellipses, a clothoid chain.
4. **Discipline it with a style** and one TRIZ or SCAMPER operator (nesting, counterweight, elimination, rearrangement, dynamics).
5. **Design for the process:** 2.5D profiles printed flat, layer lines along the load, one colour per part, no supports anywhere.
6. **A morphological box** ([`docs/morph-magstand.json`](../docs/morph-magstand.json), 9 attributes): no two designs share a single cell. A script checks it.
7. **Eight briefs were drafted and five kept.** Two visual review rounds followed, including a blind read by a reviewer who didn't know the briefs.

## Repository

```
magstand/
  lib/magstand.scad          the head (pocket, ribs, cable notch, pins), phone envelope, rules, dome helper
  designs/NN_name/           stand.scad (PART selector) · meta.json · README · stl/ (assembled) · print/ (print pose) · *.3mf
  calibration/               fit test, magnet insert, pin
  renders/                   phone, landscape and empty studio renders of every design
  tools/build.py             OpenSCAD → CSG → Manifold → STL, print poses, 3MF plates, interface echo
  tools/check.py             10 automatic checks per design + the morph box (below)
  tools/test_checks.py       breaks each check on purpose to prove it can fail
  tools/morph_check.py       morphological box rule
  tools/gen_springboard.py   clothoid band generator (writes designs/05_springboard/profile.scad)
  tools/render.py, render_blender.py, contact_sheet.py, gen_docs.py
  PRINTING.md, INTERFACE.md  print guide; interface and constraint reference
docs/  SPEC-, DESIGN_BRIEFS-, PLAN-, REVIEW-magstand.md, morph-magstand.json
```

## Rebuild and verify

```
pip install trimesh manifold3d shapely scipy networkx lxml pillow rtree
sudo apt install openscad blender      # OpenSCAD 2021 is enough: fastscad evaluates with Manifold
python3 magstand/tools/gen_springboard.py
python3 magstand/tools/build.py        # every part of every design + calibration
python3 magstand/tools/check.py        # must end with "all designs pass"
python3 magstand/tools/test_checks.py  # must end with "all checks proven"
python3 magstand/tools/render.py && python3 magstand/tools/contact_sheet.py && python3 magstand/tools/gen_docs.py
```

**Checks:**

- every part is watertight
- every part fits a 240 mm bed, lies flat, and rests on enough plate
- head interface: pocket Ø, rib Ø and depth measured on the mesh, and the recline is 15–25°
- both puck sizes and the cable strain relief are free
- the declared cable route is free and reaches the desk
- the phone in a case turns 360° on the magnet without touching the stand, and stays out of the camera-plateau zone and 3 mm clear of the desk
- colour bodies don't overlap
- walls are ≥ 1.2 mm
- overhangs are ≤ 45°, except declared bridges ≤ 10 mm
- static tip angle ≥ 15°, and the stand survives a 1 N tap at puck height
- no two designs share more than 2 morph cells

**Not checked by software:**

- the real puck fit (print the fit test)
- the ring position and camera plateau of your phone model
- the size of the cable's strain relief
- whether the phone slides on the puck face
- the glued pin joints, and the spring of SPRINGBOARD's ribbons
- slicer print times
- the first real print of each design

## Use and sale

- **Removing the phone:** peel it off from a corner. A straight pull takes 8–11 N, which lifts any of these stands.
- **Charger:** the stand holds the unmodified Apple charger. Keep using Apple's cable and power adapter. Every part that touches the puck is PETG (heat deflection temperature ≥ 62 °C; the puck runs at about 40 °C).
- **Wording for a listing** (from the research; not legal advice): use your own product name, without "MagSafe", "iPhone" or "Apple" in it. Description line: *"Holds the Apple MagSafe Charger (15 W or 25 W, sold separately). Compatible with MagSafe® on iPhone 12 and later."* Disclaimer: *"MagSafe and iPhone are trademarks of Apple Inc., registered in the U.S. and other countries. This product is not made, certified or endorsed by Apple Inc."* Never say "Made for MagSafe", and make no Qi or Qi2 claims.
- **Small parts:** the pins are small. Glue them, and keep loose pins away from small children.
