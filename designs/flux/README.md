# FLUX — ten modern geometric & flowing wall art panels

Ten original low-relief wall pieces: geometric, flowing, **not sculpture** (≤ 25 mm deep).
Every part prints face-up on a Bambu Lab P2S (or any 256 mm printer) with **no supports**,
in up to four PLA colours from one AMS, and hangs **flush** on Ø4 mm screws through
printed keyhole slots.

![Contact sheet](../../gallery/flux/contact_sheet.png)

<!-- GALLERY -->
<!-- /GALLERY -->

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
designs/flux/NN-name/         art.scad · data.scad (generated) · meta.json · README · render.png · stl/ · *.3mf
tools/flux/build.py           generator → STL per colour (OpenSCAD → CSG → Manifold) → checks → 3MF → render
tools/flux/check.py           every rule from docs/SPEC-flux.md as an automatic check
tools/flux/gen_*.py           seeded generators (stream, ripple, weave)
tools/flux/render_blender.py  studio render: raking light, true colours, light switch as scale cue
tools/flux/contact_sheet.py · gen_docs.py · morph_check.py · lib.py · gen_util.py
tests/flux/test_checks.py     each check is fed a deliberately broken sample and must fail
calibration/keyhole_test.scad keyhole fit test + screw-depth shim (print this first)
docs/SPEC-flux.md · DESIGN_BRIEFS-flux.md · PLAN-flux.md · REVIEW-flux.md · PRINTING-flux.md · INTERFACE-flux.md
```

## Rebuild
```bash
pip install manifold3d trimesh shapely scikit-image pillow numpy   # + OpenSCAD and Blender on PATH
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
