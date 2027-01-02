# FLUX — modern geometric & flowing wall art (10 panels + 10 large pieces up to 1 m)

Ten original low-relief wall pieces: geometric, flowing, **not sculpture** (≤ 25 mm deep).
Every part prints face-up on a Bambu Lab P2S (or any 256 mm printer) with **no supports**,
in up to four PLA colours from one AMS, and hangs **flush** on Ø4 mm screws through
printed keyhole slots.

![Contact sheet](../../gallery/flux/contact_sheet.png)

**Designs 01–10** are single panels (or small sets) up to 250 mm. **Designs 11–20 (FLUX XL)** are large pieces up to
1 m, assembled from printed tiles that join into one piece — see [below](#flux-xl-large-pieces-up-to-1-m).

<!-- GALLERY -->
| [![STREAM](../../gallery/flux/01-stream.jpg)](01-stream/README.md) | [![MOIRÉ](../../gallery/flux/02-moire.jpg)](02-moire/README.md) | [![RIPPLE](../../gallery/flux/03-ripple.jpg)](03-ripple/README.md) | [![SUNRISE](../../gallery/flux/04-sunrise.jpg)](04-sunrise/README.md) | [![HALFTONE](../../gallery/flux/05-halftone.jpg)](05-halftone/README.md) |
|---|---|---|---|---|
| **01 · STREAM**<br><sub>The panel as a riverbed seen from above</sub> | **02 · MOIRÉ**<br><sub>The panel as two radio stations slightly out of tune</sub> | **03 · RIPPLE**<br><sub>The panel as two stones dropped into a still pond</sub> | **04 · SUNRISE**<br><sub>The panel as a time-lapse</sub> | **05 · HALFTONE**<br><sub>The panel as a printed image seen through a magnifier</sub> |
| [![WEAVE](../../gallery/flux/06-weave.jpg)](06-weave/README.md) | [![STRATA](../../gallery/flux/07-strata.jpg)](07-strata/README.md) | [![PORTAL](../../gallery/flux/08-portal.jpg)](08-portal/README.md) | [![TWOFACE](../../gallery/flux/09-twoface.jpg)](09-twoface/README.md) | [![FIN](../../gallery/flux/10-fin.jpg)](10-fin/README.md) |
| **06 · WEAVE**<br><sub>The panel as a piece of cloth</sub> | **07 · STRATA**<br><sub>The panel as a cliff with a fault line</sub> | **08 · PORTAL**<br><sub>The panel as a doorway you could walk through</sub> | **09 · TWOFACE**<br><sub>The panel as two pictures at once</sub> | **10 · FIN**<br><sub>The panel as a parametric façade</sub> |
| [![DIFFUSER](../../gallery/flux/11-diffuser.jpg)](11-diffuser/README.md) | [![GIRIH](../../gallery/flux/12-girih.jpg)](12-girih/README.md) | [![FACET](../../gallery/flux/13-facet.jpg)](13-facet/README.md) | [![RIBBON](../../gallery/flux/14-ribbon.jpg)](14-ribbon/README.md) | [![DAYLIGHT](../../gallery/flux/15-daylight.jpg)](15-daylight/README.md) |
| **11 · DIFFUSER**<br><sub>The panel as an instrument for the room</sub> | **12 · GIRIH**<br><sub>The panel as a window onto an infinite pattern</sub> | **13 · FACET**<br><sub>The panel as a moon whose phase is set by the light in your room</sub> | **14 · RIBBON**<br><sub>The panel as one brushstroke of wind</sub> | **15 · DAYLIGHT**<br><sub>The panel as a year of daylight</sub> |
| [![CHLADNI](../../gallery/flux/16-chladni.jpg)](16-chladni/README.md) | [![FROST](../../gallery/flux/17-frost.jpg)](17-frost/README.md) | [![METAMORPH](../../gallery/flux/18-metamorph.jpg)](18-metamorph/README.md) | [![CELLS](../../gallery/flux/19-cells.jpg)](19-cells/README.md) | [![VORTEX](../../gallery/flux/20-vortex.jpg)](20-vortex/README.md) |
| **16 · CHLADNI**<br><sub>The panel as sound made visible</sub> | **17 · FROST**<br><sub>The panel as frost growing up a window</sub> | **18 · METAMORPH**<br><sub>The panel as evolution in one glance</sub> | **19 · CELLS**<br><sub>The panel as living tissue under a microscope</sub> | **20 · VORTEX**<br><sub>The panel as a galaxy seen at an angle</sub> |
<!-- /GALLERY -->

## FLUX XL: large pieces up to 1 m
![XL contact sheet](../../gallery/flux/contact_sheet_xl.png)

Ten more designs, same method, up to 1000 mm: DIFFUSER (a working acoustic diffuser), GIRIH (Hankin star pattern),
FACET (an ivory moon whose craters appear in raking light), RIBBON (a shaped cut-paper brushstroke), DAYLIGHT (a year of daylight
at 52° N), CHLADNI (sound made visible in gold), FROST (space-colonisation growth), METAMORPH (squares → circles → stars),
CELLS (Voronoi domes on jigsaw tiles), VORTEX (a spiral galaxy with frayed, nebula-like arms).

**How the tiles become one piece** (full guide: [`docs/ASSEMBLY-flux-xl.md`](../../docs/ASSEMBLY-flux-xl.md)):
- Tiles ≤ 250 mm butt edge to edge with sharp front edges; printed **teardrop dowel holes** (pins, alignment + flush face)
  and **bowtie keys** in back pockets (strength), glued.
- Seams are hidden where the design allows: in the grooves (DIFFUSER, METAMORPH, DAYLIGHT), on facet steps (FACET), or along
  the grout lines — CELLS cuts its tiles along the cells themselves (jigsaw). Each design has a seam close-up render (`detail.png`).
- One layout engine ([`tools/flux/xl.py`](../../tools/flux/xl.py)) cuts tiles, finds every seam, places pins, keys and keyholes,
  and clips each colour per tile without slivers. Eleven extra checks prove the joints fit (and fail on broken samples).

![Seam close-ups](../../gallery/flux/contact_sheet_xl_seams.png)

## Method
Each panel was designed in the same five moves (full write-up: [`docs/DESIGN_BRIEFS-flux.md`](../../docs/DESIGN_BRIEFS-flux.md),
research: [`reports/Flux wall art research.md`](../../reports/Flux%20wall%20art%20research.md)):

1. **Reframe.** "The panel as a ___": a riverbed, two out-of-tune radios, a pond, a time-lapse, a magnified print, a cloth, a cliff with a fault, a doorway, two pictures at once, a façade.
2. **Borrow from a far domain** and map it explicitly (hydrology, signal beats, wave physics, photography, offset printing, weaving, geology, perspective, stagecraft, architecture).
3. **Generate the form with a rule:** curl-noise streamlines (Jobard–Lefer), concentric-grating moiré, two-source interference, golden-ratio bands, AM halftone, triaxial weave, sine strata, nested scaled arches, two-faced prisms, sampled height field.
4. **Restrain it with a discipline** (Swiss, Op art, Japanese/Scandinavian calm, mid-century, Bauhaus textile, hard-edge, Art deco, parametricism) and push it with **one TRIZ/SCAMPER operator**.
5. **Keep them apart:** a 7-attribute morphological box ([`docs/morph-flux.json`](../../docs/morph-flux.json)); no two panels share more than two cells (checked by script).

Fifteen briefs were drafted; the ten strongest were kept and then refined in a visual review loop
([`docs/REVIEW-flux.md`](../../docs/REVIEW-flux.md)).

## Repository map (this collection)
```
lib/wallart.scad              every shared number (bed, depth cap, minima, keyhole, screw) + keyhole module
designs/flux/NN-name/         art.scad · data.scad (generated) · meta.json · README · render.png · detail · room.jpg · stl/ · *.3mf
tools/flux/build.py           generator → STL per colour (OpenSCAD → CSG → Manifold) → checks → 3MF → render
tools/flux/check.py           every rule from docs/SPEC-flux.md as an automatic check
tools/flux/gen_*.py           seeded generators (stream, ripple, weave, fin) and gen_xl_*.py (designs 11–20)
tools/flux/xl.py              XL layout engine: tiles, seams, pins, keys, keyholes, per-tile clipping
tools/studio.py               photo studio shared with the clocks: hero, close-up, room; true filament colours
tools/flux/contact_sheet.py · gen_docs.py · morph_check.py · lib.py · gen_util.py
tests/flux/test_checks.py     each check is fed a deliberately broken sample and must fail
calibration/keyhole_test.scad keyhole fit test + screw-depth shim (print this first)
calibration/joint_test.scad   XL joint test: dowel pin + bowtie key fit
docs/SPEC-flux.md · DESIGN_BRIEFS-flux.md · PLAN-flux.md · REVIEW-flux.md · PRINTING-flux.md · INTERFACE-flux.md
docs/SPEC-flux-xl.md · DESIGN_BRIEFS-flux-xl.md · PLAN-flux-xl.md · REVIEW-flux-xl.md · ASSEMBLY-flux-xl.md
```

## Rebuild
```bash
pip install manifold3d trimesh shapely scikit-image pillow numpy bpy   # + OpenSCAD on PATH
python3 tools/flux/build.py                 # all 10: generate, export, check, 3MF, render
python3 tools/flux/build.py 03 --no-render  # one design, no render
python3 tools/flux/build.py --check         # checks only (+ morphological box)
python3 tests/flux/test_checks.py           # prove every check can fail
python3 tools/flux/contact_sheet.py gallery/flux/contact_sheet.png && python3 tools/flux/gen_docs.py
```
Generators use fixed seeds, so rebuilds are identical.

## Print and hang
Start with [`docs/PRINTING-flux.md`](../../docs/PRINTING-flux.md) and print
`calibration/keyhole_test.scad` (15 min) to check the keyhole on your own screw.
Interface and rule reference: [`docs/INTERFACE-flux.md`](../../docs/INTERFACE-flux.md).
