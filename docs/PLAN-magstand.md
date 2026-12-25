# PLAN: MAGSTAND (5 MagSafe phone stands)

> Superpowers (`superpowers:writing-plans` / `executing-plans`) is **not installed** in this environment. This plan follows the same discipline by hand: checkbox tasks, exact files, a verification command and its expected output for each, one task at a time, and checks before every commit. Resume a session from the first unchecked box.

Repository: this one, folder `magstand/`. Branch: `claude/ecstatic-ptolemy-srne7d`. This session may push only that branch, so the final merge into `main` waits for the user's go-ahead.

**Goal:** five original, printable, verified MagSafe stands that share one head interface.
**Architecture:** one OpenSCAD library holds the puck pocket, the head, the head placement, the phone envelope and the rules. Each design has a `stand.scad` with a `PART` selector and a `meta.json`. The Python tools build, check, render and document.

## Shared tasks

- [x] **T0 Research.** `research_notes/magstand/*.md` and `reports/MagSafe stand design methodology.md`, covering methodology, precedents with IP to avoid, and hard constraints with sources.
- [x] **T1 Spec, briefs, morph box.** `docs/SPEC-magstand.md`, `docs/DESIGN_BRIEFS-magstand.md` and `docs/morph-magstand.json`.
  Verify: `python3 magstand/tools/morph_check.py` prints `pass morph: 5 designs … most shared cells in a pair = 0`.
- [x] **T2 Library.** `magstand/lib/magstand.scad`: puck and cable constants, `pocket()`, `head()`, `place_head()`, `iface_echo()`, magnet insert, fit-test ring, phone envelope constants.
  Verify: `python3 magstand/tools/build.py --only calibration` writes `magstand/calibration/fit-test.stl` and `magnet-insert.stl`, both watertight.
- [x] **T3 Build tool.** `magstand/tools/build.py` exports every part of every design (assembled pose and print pose), the `.iface.json` from the SCAD echo, and one 3MF per design.
  Verify: exit 0, one `ok` line per part.
- [x] **T4 Check tool.** `magstand/tools/check.py` runs these rules: watertight · bed and flat first layer · head interface (pocket Ø, depth and pose) · puck and cable free · phone free (full 360° turn, plus desk) · colour bodies don't overlap · minimum wall · overhang · stability (static tip angle plus a tap) · morph box.
  Verify: exits 1 with a named rule on a broken sample, and 0 on a good design.
- [x] **T5 Check tests.** `magstand/tools/test_checks.py` feeds each check a deliberately broken sample.
  Verify: prints `all checks proven`.
- [x] **T6 Render tool.** `magstand/tools/render.py` and `render_blender.py`: a studio scene with a generic phone stand-in (a rounded slab with a camera plateau, not a product model) and a puck stand-in. Two views: with the phone in portrait, and empty.
  Verify: `magstand/renders/<slug>.png` and `<slug>-empty.png` exist.

## Design tasks (failing check first, then build until it passes, then commit)

Each one: write `meta.json`, run `check.py <slug>` and see it fail because the parts are missing, write `stand.scad`, build, check until it passes, render, look at the render, commit.

- [x] **D1 01_eclipse**: ring, hub and spokes (flat print) plus the horizon block with an angled socket.
- [x] **D2 02_derrick**: footplate and mast, jib, hook head, counterweight box with lid.
- [x] **D3 03_shukhov**: hyperboloid lattice tower with its head.
- [x] **D4 04_cairn**: three dome stones and the standing stone, joined with dowels.
- [x] **D5 05_springboard**: clothoid band and the dovetail head.

## Review and delivery

- [x] **R1 Visual review.** `magstand/tools/contact_sheet.py` builds `gallery/magstand-contact-sheet.jpg`. Score each design 1–5 on concept, silhouette, drama, colour, framing and difference, and show a blind subagent the renders. Fix every score under 4, for at most 4 rounds. Record the scores in `docs/REVIEW-magstand.md`.
- [x] **R2 Docs.** `magstand/tools/gen_docs.py` writes the per-design READMEs. Also write `magstand/README.md`, `magstand/PRINTING.md` and `magstand/INTERFACE.md`, and add a link from the root README.
- [x] **R3 Clean rebuild.** Run build, check, test_checks and morph_check in a fresh clone of the branch. All must pass.
- [ ] **R4 Deliver.** Push the branch, show the contact sheet, write the final report. Merging into `main` needs the user's go-ahead.
