# TWENTY — 3D-printable art wall clocks

Twenty original wall clocks. Every one prints on a Bambu Lab printer
(256 mm bed, no supports) and runs on the ordinary 56 × 56 mm quartz sweep
movement from Amazon or the Bambu Lab Clock Kit.

Each clock starts from a different answer to the question *"what is a clock?"*:
a seed head, a repaired heirloom, a landscape, a record, a window, a dataset,
a breath, a folded sheet… The CAD is fully parametric OpenSCAD, with Python
generators for the mathematical fields, and every design has Blender renders,
print-ready STL and multi-part 3MF files.

<!-- GALLERY -->
<!-- /GALLERY -->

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
tools/render_blender.py   studio render (Cycles), hands set to 10:09:30
tools/gen_*.py            generators: Voronoi, terrain, Turing, Penrose, harmonograph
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
- **Blender:** `tools/render_blender.py` builds the studio scene. Run
  `python3 tools/build.py NN --render-only` (Blender 3.6–4.x on your PATH).

## Rebuild everything

```bash
pip install manifold3d trimesh numpy scipy shapely scikit-image networkx lxml pillow
python3 tools/gen_kintsugi.py   # (and the other gen_*.py) only if you change a generator
python3 tools/build.py          # all 20: STL + checks + 3MF + render
python3 tools/build.py 07 --no-render
python3 tools/gen_docs.py && python3 tools/contact_sheet.py gallery/contact_sheet.png
```

`build.py` fails loudly if a part is not watertight, exceeds the 256 mm bed,
or rises more than 2 mm above the face datum inside the hand sweep.

## Movement

The default profile is the 56 × 56 × 16 mm "12888"-class silent sweep with a
17 mm shaft. The dial is clamped through 3.0 mm at the shaft (8.6 mm hole).
Hand bores are 5.15 mm (hour) and 3.2 mm with 2.6 mm flats (minute). Printed
minute hands are 80–104 mm long and about 1 g, well inside a standard
movement's torque. Everything is set in `lib/clock.scad`. **Print the
calibration piece first.**
