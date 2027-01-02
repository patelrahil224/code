# TWENTY — 3D-printable art wall clocks

> **Also in this repository: [FLUX](designs/flux/README.md)**, twenty modern geometric & flowing
> wall-art panels (low relief, multi-colour PLA, keyhole-mounted), ten of them in XL up to 1 m, built with the same pipeline.


Twenty original wall clocks. Every one prints on a Bambu Lab printer
(256 mm bed, no supports) and runs on the ordinary 56 × 56 mm quartz sweep
movement from Amazon or the Bambu Lab Clock Kit.

Each clock starts from a different answer to the question *"what is a clock?"*:
a seed head, a repaired heirloom, a landscape, a record, a window, a dataset,
a breath, a folded sheet… The CAD is fully parametric OpenSCAD, with Python
generators for the mathematical fields, and every design has Blender renders
(hero, close-up and in a room), print-ready STL and multi-part 3MF files.

![Twelve of the designs in a room](gallery/rooms.jpg)

<!-- GALLERY -->
| [![PHYLLO](gallery/01_phyllo.jpg)](designs/01_phyllo/README.md) | [![KINTSUGI](gallery/02_kintsugi.jpg)](designs/02_kintsugi/README.md) | [![GUILLOCHÉ](gallery/03_guilloche.jpg)](designs/03_guilloche/README.md) | [![TERRAIN](gallery/04_terrain.jpg)](designs/04_terrain/README.md) |
|---|---|---|---|
| **01 · PHYLLO**<br><sub>The clock as a seed head</sub> | **02 · KINTSUGI**<br><sub>The clock as a repaired heirloom</sub> | **03 · GUILLOCHÉ**<br><sub>The clock as an engine-turned jewel</sub> | **04 · TERRAIN**<br><sub>The clock as a landscape (an atoll)</sub> |
| [![GROOVE](gallery/05_groove.jpg)](designs/05_groove/README.md) | [![COFFER](gallery/06_coffer.jpg)](designs/06_coffer/README.md) | [![ROSE WINDOW](gallery/07_rose_window.jpg)](designs/07_rose_window/README.md) | [![NEOPLASTIC](gallery/08_neoplastic.jpg)](designs/08_neoplastic/README.md) |
| **05 · GROOVE**<br><sub>The clock as a record of a sound</sub> | **06 · COFFER**<br><sub>The clock as brutalist architecture</sub> | **07 · ROSE WINDOW**<br><sub>The clock as a window</sub> | **08 · NEOPLASTIC**<br><sub>The clock as a composition</sub> |
| [![VIBRATION](gallery/09_vibration.jpg)](designs/09_vibration/README.md) | [![ASTROLABE](gallery/10_astrolabe.jpg)](designs/10_astrolabe/README.md) | [![NIGHTINGALE](gallery/11_nightingale.jpg)](designs/11_nightingale/README.md) | [![ENSŌ](gallery/12_enso.jpg)](designs/12_enso/README.md) |
| **09 · VIBRATION**<br><sub>The clock as an optical event</sub> | **10 · ASTROLABE**<br><sub>The clock as an instrument</sub> | **11 · NIGHTINGALE**<br><sub>The clock as a dataset</sub> | **12 · ENSŌ**<br><sub>The clock as a single breath</sub> |
| [![GNOMON](gallery/13_gnomon.jpg)](designs/13_gnomon/README.md) | [![TURING](gallery/14_turing.jpg)](designs/14_turing/README.md) | [![TRUCHET](gallery/15_truchet.jpg)](designs/15_truchet/README.md) | [![DISSONANCE](gallery/16_dissonance.jpg)](designs/16_dissonance/README.md) |
| **13 · GNOMON**<br><sub>The clock as light and shadow</sub> | **14 · TURING**<br><sub>The clock as a living pattern</sub> | **15 · TRUCHET**<br><sub>The clock as a labyrinth</sub> | **16 · DISSONANCE**<br><sub>The clock as two rhythms</sub> |
| [![TYPECROP](gallery/17_typecrop.jpg)](designs/17_typecrop/README.md) | [![NAUTILUS](gallery/18_nautilus.jpg)](designs/18_nautilus/README.md) | [![HARMONOGRAPH](gallery/19_harmonograph.jpg)](designs/19_harmonograph/README.md) | [![ORIGAMI](gallery/20_origami.jpg)](designs/20_origami/README.md) |
| **17 · TYPECROP**<br><sub>The clock as a poster</sub> | **18 · NAUTILUS**<br><sub>The clock as growth by proportion</sub> | **19 · HARMONOGRAPH**<br><sub>The clock as a pendulum's drawing</sub> | **20 · ORIGAMI**<br><sub>The clock as a folded sheet</sub> |
<!-- /GALLERY -->

## Also in this repository

- **[BRUSHSTAND](brushstand/README.md)**: charging stands for electric toothbrushes (Oral-B 3757 and Philips Sonicare HX6100 chargers), in ten designs, from calm (MINIMAL) to sculptural (TORSION, NAUTILUS, VEIL, ORGAN, SOLITAIRE, DISSOLVE), for one or two brushes.

## How the designs were made

A deep-research pass (3 parallel research threads, see
[`reports/Wall clock design methodology.md`](reports/Wall%20clock%20design%20methodology.md))
produced one repeatable method. It is written up in full in
[`docs/DESIGN_BRIEFS.md`](docs/DESIGN_BRIEFS.md).

1. **Reframe the clock first** (Kees Dorst, *Frame Innovation*). Changing the
   frame gives a new object; changing the colour only gives a variant.
2. **Borrow from a far domain and map it explicitly.** Write down what plays
   the centre, the hour and the minute (design-by-analogy research; the
   Biomimicry Design Spiral).
3. **Generate the form with a rule.** Phyllotaxis, Voronoi fracture,
   hypotrochoids, Gray–Scott reaction–diffusion, Penrose deflation, Truchet
   tiles, harmonograph traces, golden spirals, contour fields.
4. **Discipline it with a style.** Rams/Braun restraint, De Stijl, Swiss
   typography, Brutalism, Gothic tracery, wabi-sabi / ma.
5. **Push it with one TRIZ or SCAMPER operator.** Segmentation, taking out,
   asymmetry, nesting, another dimension, colour change, porosity.
6. **Nelson/Harper's rule:** people read the *angle* of the hands, not the
   numerals, so the twelve positions can be carried by anything.
7. **DFM gate:** the movement interface and the +2 mm hand-clearance rule
   ([`docs/MOVEMENT_AND_DFM.md`](docs/MOVEMENT_AND_DFM.md)).

A Zwicky morphological box (outline × field × markers × hands × depth ×
colour × metaphor) keeps the twenty designs apart: no two share more than
two cells.

## Repository

```
lib/clock.scad            movement interface, hand library, feet/keyhole, helpers
designs/NN_name/          clock.scad · design.json · README · render.png · stl/ · NN_name.3mf
calibration/              hand-bore & shaft fit test (print this first)
tools/build.py            STL export → checks → 3MF → Blender render
tools/fastscad.py         OpenSCAD → CSG → Manifold evaluator (minutes → seconds)
tools/studio.py           photo studio (Cycles + OIDN): hero, close-up, room; true filament colours
tools/studio_run.py       starts it with the `bpy` module or the Blender binary
tools/gen_*.py            generators: phyllotaxis, kintsugi, terrain, ensō, Turing, Truchet, Penrose, nautilus, harmonograph
tools/gen_docs.py         per-design READMEs + gallery
tools/contact_sheet.py    contact sheet of all renders
docs/                     plan, design briefs, printing guide, movement & DFM
reports/, research_notes/ the deep-research report and its sources
gallery/                  thumbnails + contact sheet
```

## Using the files

- **Just print:** open `designs/NN_name/NN_name.3mf` in Bambu Studio or
  OrcaSlicer and follow that design's README (filament per AMS slot, layer
  height, walls, infill). The general guide is
  [`docs/PRINTING.md`](docs/PRINTING.md).
- **Edit in OpenSCAD:** open `designs/NN_name/clock.scad`. All key dimensions
  are named variables. Set `PART="assembly"` for the coloured preview. The
  code is plain OpenSCAD and works in 2021.01 and in the 2024+ Manifold builds.
- **Other CAD (Fusion, SolidWorks and others):** import the STLs or the 3MF.
  Each colour is a separate body in a shared coordinate frame.
- **Blender:** `tools/studio.py` builds the studio scenes. Run
  `python3 tools/build.py NN --render-only` (`pip install bpy`, or Blender 4.2+ on your PATH).

## Rebuild everything

```bash
pip install manifold3d trimesh numpy scipy shapely scikit-image networkx lxml pillow bpy
python3 tools/gen_kintsugi.py   # (and the other gen_*.py) only if you change a generator
python3 tools/build.py          # all 20: STL + checks + 3MF + render
python3 tools/build.py 07 --no-render
python3 tools/build.py --check  # verify only
python3 tools/gen_docs.py && python3 tools/contact_sheet.py gallery/contact_sheet.png --cols 5 --size 400
python3 tools/contact_sheet.py gallery/rooms.jpg --rooms
```

`build.py` fails loudly if a part is not watertight, exceeds the 256 mm bed,
rises more than 2 mm above the face datum inside the hand sweep, or if two
colour bodies overlap (which would confuse AMS part assignment), or a part that must be
one piece falls apart into loose ones.

## Movement

The default profile is the 56 × 56 × 16 mm "12888"-class silent sweep with a
17 mm shaft. The dial is clamped through 3.0 mm at the shaft (8.6 mm hole).
Hand bores are 5.15 mm (hour) and 3.2 mm with 2.6 mm flats (minute). Printed
minute hands are 80–104 mm long and about 1 g, well inside a standard
movement's torque. Everything is set in `lib/clock.scad`. **Print the
calibration piece first.**
