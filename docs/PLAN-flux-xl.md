# FLUX XL — implementation plan (designs 11–20, up to 1 m, tiled)

> Source of truth for resuming: continue at the first unchecked box; tick in the same commit as the work.
> Superpowers is not installed; plan/execute by hand with the same discipline.

**Goal:** ten large pieces (≤ 1000 mm) assembled from ≤ 250 mm tiles that read as one piece.

**Architecture (added to FLUX):**
- `lib/wallart.scad` XL section — joint numbers + `dowel_cut`, `bowtie_cut`, `xl_cuts`, `pin`, `bowtie_key` modules.
- `tools/flux/xl.py` — layout engine: tiles (grid or custom footprints) ∩ outline, seams, hardware placement
  (dowels, bowties, keyholes), per-tile clipping of colour layers with sliver removal, writes `data.scad` and `meta.json`.
- `tools/flux/gen_xl_*.py` — one generator per design (parameters at the top), calling `xl.py`.
- `designs/flux/NN-name/art.scad` — generic XL template: `TILE`/`COL` selectors, `PART` for pins/keys.
- `check.py` — XL checks (size, seam fit, dowel/pin, bowtie/key, rigid hanging, mass model); tests with broken samples.
- `build.py` — optional parts, defines per part, 3MF per tile centred on the bed, detail render of a seam.

**Verify:** `python3 tools/flux/build.py --check && python3 tests/flux/test_checks.py` → ALL CHECKS PASS / ALL CHECK TESTS PASS.

## Tasks
- [x] X1 Research (joining, anchors, new rules, precedents) → `research_notes/flux/4_xl_large_format.md`
- [x] X2 Spec, briefs (15 → 10), morphological box for all 20 (exit 0)
- [x] X3 This plan
- [ ] X4 lib XL section + joint calibration piece `calibration/joint_test.scad`
- [ ] X5 `tools/flux/xl.py` layout engine + generic `art.scad` template
- [ ] X6 XL checks + broken-sample tests; build/render support (optional parts, defines, 3MF centring, detail render)
- [ ] X7 Design 15 DAYLIGHT end-to-end (pilot: simplest, seams in gaps)
- [ ] X8 Design 11 DIFFUSER
- [ ] X9 Design 18 METAMORPH
- [ ] X10 Design 13 FACET
- [ ] X11 Design 16 CHLADNI
- [ ] X12 Design 12 GIRIH
- [ ] X13 Design 20 VORTEX
- [ ] X14 Design 17 FROST
- [ ] X15 Design 14 RIBBON
- [ ] X16 Design 19 CELLS (jigsaw tiles)
- [ ] X17 Visual review loop (contact sheet, seam detail renders, blind read, ≤ 4 rounds) → `docs/REVIEW-flux-xl.md`
- [ ] X18 Docs: collection README (XL section), per-design READMEs with tile map + assembly, `docs/ASSEMBLY-flux-xl.md`
- [ ] X19 Clean-checkout build + check; merge into local `main`; push branch
