# SPEC — FLUX: ten modern geometric & flowing wall art panels

## Decisions
| Field | Value | Why |
|---|---|---|
| Request | "Create 10 modern for the wall" → clarified: *"Modern art, less sculpture more geometric and flow"* | user answer |
| Product | Low-relief wall art panels (single or multi-panel), purely decorative | user answer |
| N | 10 | user |
| Slug | `flux` | geometric + flowing |
| Process | FDM, Bambu Lab P2S, 0.4 mm nozzle, 256 × 256 × 256 mm, 1 AMS (4 slots) | skill default |
| Material | PLA (Matte / Basic). PETG for sunny walls or above radiators | decorative, indoor |
| Standard component | Ø 4 mm pan/round-head wood screw (head ≤ Ø 8.5 × 3.2 mm) in a printed keyhole slot | flush hanging, no hardware to buy |
| CAD | OpenSCAD source (`designs/flux/NN-name/art.scad`) + Python generators writing `data.scad` | plain text, parametric, headless |
| Geometry kernel | `tools/fastscad.py` (OpenSCAD → CSG → Manifold) | 2021 CGAL too slow for dense fields |
| Renders | Blender 4.0 Cycles, headless | available |
| Repository | this repo (`patelrahil224/code`), alongside the clock collection | fits: same pipeline |
| Branch | `claude/lucid-fermi-470m90` (session-mandated) instead of `design/flux`; merged locally into `main` when all checks pass | session git rules |
| Superpowers | not installed → plan/execute by hand with the same discipline | see final report |

## Global design rules (numbers live in `lib/wallart.scad`; sources in `research_notes/flux/3_constraints.md`)
| # | Rule | Value | Source |
|---|---|---|---|
| R1 | Part per axis | ≤ 250 mm (bed 256) | Bambu P2S FAQ |
| R2 | Colours per plate | ≤ 4 | AMS 2 Pro, 4 slots |
| R3 | Relief depth (wall to front) | ≤ 25 mm | user: "less sculpture" |
| R4 | Min positive feature | 0.8 mm | 2 extrusion lines, UniMelb guide |
| R5 | Free-standing fins / grille bars | ≥ 1.2 mm | UniMelb FabLab, clock collection |
| R6 | Min gap between features | 0.6 mm | 1.5 × nozzle, avoids fusing |
| R7 | Overhang | ≤ 45° from vertical; only declared bridges ≤ 10 mm | Fictiv / UniMelb; PLA bridging study |
| R8 | Print orientation | face up, wall side on the bed, no supports | — |
| R9 | Back | flat; ≥ 60 % of the footprint touches the bed/wall | flush hanging |
| R10 | Hanging | keyhole(s) from `lib/wallart.scad`; ≥ 2 keyholes on panels wider than 170 mm; centre of mass below the seated screw(s) and between them (single keyhole: within 3 mm of it) | level, no rotation |
| R11 | Mass per screw | ≤ 0.6 kg (solid-PLA upper bound) | Ø4 screw in plug, generous margin |
| R12 | Colour bodies | one STL per colour, disjoint (overlap < 0.5 mm³) | AMS part-per-colour |
| R13 | Diversity | no two designs share > 2 morphological cells | skill |

## Interface: keyhole slot (all dimensions in `lib/wallart.scad`)
```
 back (wall side, z = 0)            section through slot
   ___                                ┌──────────── skin ≥ 1.6 ─────┐
  / O \  ← entry Ø 9.5                │   head cavity 4.0 high,     │
  | | |  ← slot 4.8 wide, 8 travel    │   Ø 9.5 wide along slot     │
  |_|_|     (screw seats at top)      └─ lip 2.0 ─┘ slot ─└─ lip ───┘
```
Hang: drive the screw until the underside of its head is 2.4 mm off the wall (a 2.4 mm shim, e.g. the printed gauge), enter the round hole, slide the panel **down** 8 mm. The screw seats at `y_entry + KH_TRAVEL`.
Minimum thickness at a keyhole: 2.0 + 4.0 + 1.6 = **7.6 mm**.
