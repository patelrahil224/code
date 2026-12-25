# SPEC — FLUX XL: ten large tiled wall pieces (up to 1 m)

## Decisions
| Field | Value | Why |
|---|---|---|
| Request | "go a bit bigger … connect the plates … look like a single piece … 10 new designs up to 1 meter square, rectangle or other shape, same methodology" | user |
| Product | Large low-relief wall pieces assembled from printed tiles, read as one object | user |
| N | 10 (designs 11–20 of the FLUX collection) | user |
| Size | ≤ 1000 mm in any direction (`XL_MAX`) | user: "up to 1 meter" |
| Tiles | ≤ 250 mm per axis (P2S bed), printed face up, no supports | printer |
| Joining | butt joints, sharp front edges; teardrop edge dowels (printed Ø4 × 20 pins) + back bowtie keys, glued | research 4 |
| Hanging | the glued piece hangs as one on 2–4 keyholes along the top (same keyhole as FLUX) | research 4 |
| Depth | ≤ 25 mm (unchanged, "less sculpture") | collection rule |
| Base thickness | 9 mm (`XL_BASE_T`): room for the Ø4.4 teardrop dowel hole and the keyhole | lib |
| Material / process / tools | as FLUX (PLA, P2S + AMS, OpenSCAD + Python + Manifold, Blender) | unchanged |
| Branch | `claude/lucid-fermi-470m90` (session rule) | unchanged |

## Additional rules (numbers in `lib/wallart.scad`, XL section)
| # | Rule | Value |
|---|---|---|
| X1 | Assembly size | ≤ 1000 mm per axis |
| X2 | Tiles butt with no gap and no overlap | closing at 0.1 mm adds nothing; overlap < 0.5 mm³ |
| X3 | Every seam ≥ 24 mm long carries dowels (pitch ≤ 100 mm); every seam ≥ 44 mm carries a bowtie key | layout tool |
| X4 | Dowel hole matches the library and the pin fits | probes + 0 mm³ pin collision, material ≥ 1.5 mm beyond each hole end |
| X5 | Bowtie pocket matches the library and the key fits | probes + 0 mm³ key collision |
| X6 | Hardware footprints (hole/pocket + 1.5 mm wall) stay inside the two tiles they join, ≥ 1.5 mm from the outline and ≥ 1 mm from each other | layout tool |
| X7 | Hanging | rigid assembly: centre of mass between the outer keyholes and below them |
| X8 | Mass per screw | ≤ 1.5 kg estimated (shell + 12 % infill) and ≤ 4 kg solid-PLA bound |
| X9 | Seams | in a groove / along the design's own edges where the design allows; seam-crossing share reported per design |

## Joint geometry
```
 front ─────────────────────┬────────────────────── (hairline seam, sharp edges)
        tile A              │             tile B
        ◯ teardrop dowel hole Ø4.4 (apex up), 10.6 deep each side, z = 4.2
 back  ══[ bowtie pocket 40 × 10 (neck 6) × 3 deep ]══   key 2.6 thick, 0.2 clearance
```
