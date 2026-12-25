# FLUX — implementation plan (10 modern geometric & flowing wall art panels)

> Source of truth for resuming. A fresh session reads this file and continues at the
> first unchecked box. Tick a box in the same commit as the work.
> Superpowers is not installed; this plan follows writing-plans/executing-plans by hand.

**Goal:** ten original, low-relief, multi-colour PLA wall panels that print face-up on a P2S
without supports and hang flush on Ø4 screws in printed keyholes.

**Architecture:**
- `lib/wallart.scad` — single source of every shared number (bed, depth cap, minima, keyhole, screw) and the `keyhole_cut()` / `keyholes()` modules. Every design `include`s it.
- `tools/flux/lib.py` — reads the constants from `lib/wallart.scad` (no copies in Python).
- `tools/flux/gen_*.py` — generators (fixed seeds) that write `designs/flux/NN-name/data.scad`.
- `designs/flux/NN-name/art.scad` — named parameters at the top, `PART` selector (each colour body, plus `"assembly"`), `meta.json` (parts → plate, colour, filament, AMS slot; plates → wall placement; keyholes; print settings).
- `tools/flux/build.py` — generator → STL per part (fastscad) → 3MF per plate → checks → Blender render.
- `tools/flux/check.py` — all rule checks; exit 1 with design/part/rule/measured/limit.
- `tools/flux/render_blender.py`, `tools/flux/contact_sheet.py`, `tools/flux/gen_docs.py`.
- `tests/flux/test_checks.py` — every check fed a deliberately broken sample must fail.

**Verify command:** `python3 tools/flux/build.py --check && python3 tests/flux/test_checks.py` → exit 0, "ALL CHECKS PASS".

## Tasks
- [x] T1 Research (3 threads) → `research_notes/flux/`, `reports/Flux wall art research.md`
- [x] T2 Spec, briefs (15 → 10), morphological box + `tools/flux/morph_check.py` (exit 0)
- [x] T3 This plan
- [x] T4 `lib/wallart.scad` + `tools/flux/lib.py` + keyhole calibration print `calibration/keyhole_test.scad`
- [x] T5 `tools/flux/check.py` + `tests/flux/test_checks.py` (each check fails on its broken sample)
- [x] T6 `tools/flux/build.py` + `render_blender.py` (wall, raking light, light-switch scale cue)
- [x] T7 Design 01 STREAM end-to-end (check fails first → build → check passes → render)
- [x] T8 Design 02 MOIRÉ
- [x] T9 Design 03 RIPPLE
- [x] T10 Design 04 SUNRISE
- [x] T11 Design 05 HALFTONE
- [x] T12 Design 06 WEAVE
- [x] T13 Design 07 STRATA
- [x] T14 Design 08 PORTAL
- [x] T15 Design 09 TWOFACE
- [x] T16 Design 10 FIN
- [x] T17 Visual review loop (contact sheet, score 1–5 × 6 criteria, blind read, fix < 4, ≤ 4 rounds) → `docs/REVIEW-flux.md`
- [x] T18 Docs: collection README, per-design READMEs, `docs/PRINTING-flux.md`, `docs/INTERFACE-flux.md`, root README link
- [x] T19 Clean-checkout full build + check (all pass, generated data byte-identical); merge into local `main`; push branch

## Per-design task template (T7–T16)
1. Add `meta.json` + brief reference → run `python3 tools/flux/build.py NN --check` → **expect FAIL** (missing STL).
2. Write generator (if any) + `art.scad`.
3. `python3 tools/flux/build.py NN` → expect "NN-name: all checks pass" and `render.png`.
4. Look at the render; fix obvious problems.
5. Commit "flux: NN NAME", tick the box, push the branch.
