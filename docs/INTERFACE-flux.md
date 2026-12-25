# FLUX — interface and constraints reference

All numbers live in **`lib/wallart.scad`** (single source). `tools/flux/lib.py` parses them for the
checks, so a change there flows into every design and every check.

## Keyhole slot (wall side)
| Constant | Value | Meaning |
|---|---|---|
| `KH_HEAD_D` | 9.5 mm | entry hole and head cavity width (head ≤ 8.5) |
| `KH_SLOT` | 4.8 mm | slot width (shank 4.0 + 0.4/side) |
| `KH_TRAVEL` | 8 mm | slide distance; screw seats at `y + KH_TRAVEL` |
| `KH_LIP` | 2.0 mm | lip the head bears on |
| `KH_CAV` | 4.0 mm | head cavity height |
| `KH_SKIN` | 1.6 mm | material above the cavity |
| `KH_MIN_T` | 7.6 mm | minimum panel thickness at a keyhole |
| `SCREW_GAP` | 2.4 mm | underside of the head to the wall when installed |

The cavity ceiling is a 9.5 mm **bridge** (≤ `BRIDGE_MAX` 10 mm) and the only declared overhang.

## Rules and their checks (`tools/flux/check.py`)
| Rule | Limit | Check |
|---|---|---|
| Watertight, positive volume | — | every STL |
| Build volume per plate | ≤ 250 mm per axis | bounding box of the plate's colour parts |
| Plate on the bed | z min = 0 | plate union |
| Colours per plate | ≤ 4 | distinct AMS slots |
| Colour bodies disjoint | overlap < 0.5 mm³ | Manifold intersection, pairwise |
| Relief depth | ≤ 25 mm | assembled on the wall |
| Plates don't collide | < 0.5 mm³ | assembled |
| Keyhole matches the library | 8 probes | entry, slot, cavity open; lips, cavity walls, skin solid |
| Screw fits | 0 mm³ | seated screw, screw sliding in, head through the entry |
| Min positive feature | 0.8 mm (fins 1.2) | slices every 0.8 mm, morphological opening; sloped parts declare `taper_ok` |
| Min gap | 0.6 mm | slices, morphological closing, must persist 0.6 mm higher (slot, not a V-valley) |
| Overhang | ≤ 45° unless a declared bridge | down-facing faces; seam voids between colour bodies ignored |
| Flat back | ≥ 60 % of the footprint on the wall | bed-contact faces |
| Keyholes on wide panels | ≥ 2 when wider than 170 mm | — |
| Centre of mass | between the screws (single: ±3 mm) and below them | volume-weighted, assembled |
| Mass per screw | ≤ 0.6 kg | solid-PLA upper bound |
| Diversity | ≤ 2 shared morphological cells | `morph_check.py` |

`tests/flux/test_checks.py` feeds every check a deliberately broken sample and confirms it fails.

## Not checked automatically
- Fit of the keyhole on a real screw (print the calibration piece).
- Visual quality of thin top layers on sloped faces (TWOFACE, WEAVE): judge on the first print.
- Stiffness of FIN's 16 mm fins against knocks (the check guarantees 1.25 mm walls, not impact strength).
- Purge waste and print time (no slicer in the loop).

## FLUX XL joints (designs 11–20)
| Constant | Value | Meaning |
|---|---|---|
| `XL_MAX` | 1000 mm | assembly size per axis |
| `XL_BASE_T` | 9 mm | tile slab (dowel hole + keyhole fit inside) |
| `DOWEL_HOLE` / `DOWEL_D` | 4.4 / 4.0 mm | teardrop hole (apex up) / printed pin |
| `DOWEL_DEPTH`, `DOWEL_LEN`, `DOWEL_Z` | 10.6, 20, 4.2 mm | hole depth per tile, pin length, axis height |
| `DOWEL_PITCH` | 100 mm | max dowel spacing along a seam |
| `BOWTIE_L / W / NECK / DEPTH` | 40 / 10 / 6 / 3 mm | key pocket (the 10 mm width is the declared bridge) |
| `KEY_T`, `KEY_CLEAR` | 2.6, 0.2 mm | key thickness, clearance per side |
| `XL_MASS_PER_SCREW` / `XL_SOLID_PER_SCREW` | 1.5 / 4 kg | estimated / solid-bound weight per screw |

| XL rule | Check |
|---|---|
| Size ≤ 1000 mm | assembly bounding box |
| Tiles butt, no gap ≤ 1.2 mm | slab footprints at 8.5 mm, closing 0.6 mm adds nothing |
| Every seam joined | shared length ≥ 26 mm → ≥ 1 dowel; ≥ 48 mm → ≥ 1 key |
| Dowel hole matches the library, pin fits | pin solid vs tiles = 0 mm³; hole deep enough; material beyond the hole end and above it |
| Bowtie pocket matches the library, key fits | key solid vs tiles = 0 mm³; pocket open, ends/sides closed, skin above |
| Rigid hanging | centre of mass between the outer screws and below them (whole glued piece) |
| Weight | estimated (shell + 12 % infill) ≤ 1.5 kg/screw; solid ≤ 4 kg/screw |

Broken samples for each XL check are in `tests/flux/test_checks.py` (gap, missing dowel hole, missing pocket,
seam without key, centre of mass above the screws).
