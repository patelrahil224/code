# Implementation plan — 20 printable art wall clocks

> Status checklist is the source of truth for the resume loop. Tick a box only
> once the artefact exists, renders, and is committed.

## Goal
Twenty original, gallery-grade wall clocks that print on any Bambu Lab printer
(256 mm bed; A1 mini variants noted) and run on a standard 56 × 56 × 16 mm quartz
sweep movement (Amazon "12888" class or Bambu Lab Clock Kit 011).

## Architecture
- `lib/clock.scad` — single source of truth for the movement interface
  (shaft hole, back pocket, clamp thickness), hand library, stand-off feet with
  keyhole, polar helpers. Every design `include`s it.
- `designs/NN_slug/clock.scad` — one parametric file per design. A `PART`
  variable selects one printable body (`"dial"`, `"inlay"`, `"hour"`, …) or
  `"assembly"` for a coloured preview.
- `designs/NN_slug/design.json` — metadata: frame, methods, parts → colour,
  material, slicer settings, hand stack heights.
- `tools/gen_*.py` — Python generators for geometry OpenSCAD cannot compute
  efficiently (reaction–diffusion, Penrose deflation, Voronoi shards). They emit
  `.scad` include files of polygons, so the CAD stays pure OpenSCAD.
- `tools/fastscad.py` — OpenSCAD flattens a design to CSG (instant); the Manifold kernel evaluates it (seconds instead of CGAL minutes).
- `tools/build.py` — exports every part to STL, assembles a multi-part 3MF for
  Bambu Studio / OrcaSlicer, and drives Blender for a studio render.
- `tools/render_blender.py` — Blender (Cycles) scene: wall, raking light,
  per-part materials, hands set to 10:09:30.
- `gallery/` — contact sheet of all 20.

## Global design rules (from research, see `docs/MOVEMENT_AND_DFM.md`)
1. Dial material clamped at the shaft = **3.0 mm** (`HUB_T`). Thicker faces are
   pocketed from the back with a 57.5 mm square pocket.
2. Shaft hole 8.6 mm. Hour bore 5.15 mm, minute bore 3.2 mm with flats
   (`MIN_FLAT`, default 2.6 mm — calibrate with `calibration/hand_fit_test.scad`).
3. Front datum (`FACE_Z`) = top of the hub. Inside the hand-sweep radius, relief
   may rise at most **+2.0 mm** above the datum; any depth below is free.
4. Printed minute hand ≤ 120 mm, ≤ 3 g; second hand optional/metal.
5. One-piece outline ≤ 250 mm. Larger designs split into keyed segments.
6. Colour changes only where a separate STL body exists (AMS part-per-colour).
7. Minimum wall 1.2 mm, min. positive feature 0.8 mm, overhang ≤ 45°.

## Tasks
- [x] T1 Deep research (3 parallel researchers + report) → `reports/`
- [x] T2 Plan + design briefs (`docs/PLAN.md`, `docs/DESIGN_BRIEFS.md`)
- [x] T3 Core library `lib/clock.scad` + calibration print
- [x] T4 Build pipeline (`tools/build.py`, `tools/render_blender.py`)
- [x] T5 Designs 01–05
- [x] T6 Designs 06–10
- [x] T7 Designs 11–15
- [x] T8 Designs 16–20
- [x] T9 Export all STL/3MF, Blender renders, contact sheet
- [x] T10 Docs: README gallery, printing guide, movement/DFM reference
- [x] T11a Verify: every part watertight, fits bed, sweep clearance, colour bodies disjoint (`tools/build.py --check` passes for all 20)
- [x] T11b Merge into local `main`
- [ ] T11c Push branch + `main` to GitHub (blocked: GitHub App lacks access to the repo — retry each resume), then delete the resume loop

## Verification per design
- `openscad` exports every part without CGAL errors.
- `tools/build.py --check` asserts: each mesh is watertight, bounding box fits
  256 × 256 mm, minute hand ≤ 120 mm, nothing above `FACE_Z + 2` inside the sweep.
- Render visually inspected.
