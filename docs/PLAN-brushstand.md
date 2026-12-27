# Plan: brushstand (8 charging stands for electric toothbrushes)

> The checkboxes are the resume point: a new session continues from the first unchecked task.
> Resume by saying "continue the brushstand collection".

## Goal
Two designs (MINIMAL, ORGANIZER) × two chargers (Oral-B 3757, Sonicare HX6100) × one or two brushes, all printable without supports on a 256 mm bed, verified by automatic checks.

## Architecture
- `brushstand/lib/brushstand.scad`: the only source of interface numbers (charger table, pocket, cord channel, spine, sloped collar, bay sizes, process rules) and the `report()` echo that the tools read.
- `brushstand/designs/NN_name/stand.scad`: layout only. `BRAND`, `BRUSHES` and `PART` are set from the command line.
- `brushstand/tools/build.py` → STL + 3MF + `.iface.json` per variant; fit-test rings.
- `brushstand/tools/check.py`: 10 checks; `tools/test_checks.py` proves that each one can fail.
- `brushstand/tools/render.py` + `render_blender.py`: loaded and empty studio renders; `contact_sheet.py`.

## Tasks
- [x] 1. Research: charger footprints, existing holders, FDM rules → `docs/SPEC-brushstand.md` (sources at the end)
  - verify: spec lists every interface number with its status (measured / assumed)
- [x] 2. Spec, briefs (4 drafted, 2 kept) → `docs/SPEC-brushstand.md`, `docs/DESIGN_BRIEFS-brushstand.md`
- [x] 3. Shared library `brushstand/lib/brushstand.scad`
- [x] 4. Build tool: `python3 brushstand/tools/build.py` → 8 STLs + 2 fit tests, exit 0
- [x] 5. Check tool: `python3 brushstand/tools/check.py` fails with no STLs (seen), then passes
- [x] 6. Check self-test: `python3 brushstand/tools/test_checks.py` → "all checks proven"
- [x] 7. Design 01 MINIMAL: build → check → render
- [x] 8. Design 02 ORGANIZER: build → check → render
- [x] 9. Visual review (3 rounds):
  - Round 1: wedge brackets read as boxy chimneys (MINIMAL 2.5, ORGANIZER 3). Replaced them with a sloped collar band.
  - Round 2: collar reads as a cupped hand. MINIMAL plinth read as a coaster, so the rim went from 8 to 11 mm with a 6 mm round-over.
  - Round 3: MINIMAL 4, ORGANIZER 4. Empty-stand views added so the form is visible without brushes.
- [x] 10. Final renders, contact sheet `gallery/brushstand-contact-sheet.jpg`
- [x] 11. READMEs (collection, per design), link from the main README
- [x] 12. Clean rebuild + check + self-test, commit, push the development branch

## Round 2: luxury designs (2026-12-27)
- [x] 13. Visual references → `docs/REFERENCES-brushstand.md`
- [x] 14. Briefs: 4 drafted, 2 kept (FLUTE, ARCADE) → `docs/DESIGN_BRIEFS-brushstand.md`
- [x] 15. Library: flush stations, floating slab, arc-length points, arch panel, V-line grooves, cap-stone line
- [x] 16. Accent parts: build to `stl/accent/`, check (closed, bed, wall, no overlap, seated), self-test (sunk, floating)
- [x] 17. `check.py` reports missing variants (seen failing for 03/04 before the build)
- [x] 18. Design 03 FLUTE: build → check → render
- [x] 19. Design 04 ARCADE: build → check → render
- [x] 20. Visual review:
  - Round 1: FLUTE 4; ARCADE 3 (box + separate tombstones). Joined the arches into one screen and softened the block.
  - Round 2: luxe bathroom scene (travertine, limewash, brass). ARCADE white read as plastic, so it became terracotta clay, with a cap-stone line. The cap line exposed panel corners poking past the rounded block (overhang check), so the panels are now clipped to the block.
  - Round 3: FLUTE 4.5, ARCADE 4.
- [x] 21. Final renders (studio + luxe bathroom), contact sheet, docs, commit, push

## Round 3: sculptural designs (2026-12-27)
- [x] 22. Research across nine fields → `reports/Toothbrush stand design inspiration.md`
- [x] 23. Python geometry kit; build, check and render support (brush stations, lift-up removal, rotated bays, colour split); self-tests
- [x] 24. 05 TORSION, 06 NAUTILUS, 07 VEIL, 08 ORGAN, 09 SOLITAIRE, 10 DISSOLVE: build → check → render → revise
- [ ] 25. Final renders, contact sheet, docs, commit, push
