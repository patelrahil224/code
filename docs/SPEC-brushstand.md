# SPEC: brushstand (electric toothbrush stands with integrated charger)

## Decisions

| Field | Value | Why |
|---|---|---|
| Product | Countertop stand that holds the original charger and steadies the brush | Request |
| Designs | **01 MINIMAL** (charger + brush) and **02 ORGANIZER** (adds toothpaste, interdental and floss bays) | Request |
| Variants | each design × {Oral-B, Philips Sonicare} × {1 brush, 2 brushes} = **8 printable stands** | Request |
| Process | FDM, Bambu Lab P2S, 0.4 mm nozzle, 256 mm bed (250 mm used) | Collection default |
| Material | **PETG**: a bathroom is wet, and PETG takes moisture and cleaning agents better than PLA. Inductive chargers run warm, far below the PETG glass transition (~80 °C) | Collection default for "wet / warm" |
| Colours | One body, one colour per stand (no AMS needed). Renders: MINIMAL warm sand `#D8CAB2`, ORGANIZER sage `#9DB09A` | Easy to clean; no seams that trap water |
| Standard component | The brand's **own charger**, unmodified: Oral-B / Braun **Type 3757** and Philips Sonicare **HX6100** | The two most common basic chargers |
| CAD | OpenSCAD (plain, parametric), evaluated with Manifold through `tools/fastscad.py` | Repo standard |
| Renders | Blender 4.0 Cycles, headless | Repo standard |
| Repository / branch | this repository, folder `brushstand/`; development branch `claude/upbeat-edison-usj63o` | The session may only push this branch, so it is **not** merged into `main` (see final report) |
| Superpowers | not installed in this environment; plan/execute discipline applied by hand | — |
| Morphological box | **not used.** This is one product family, not N distinct concepts: the 8 variants are meant to share cells. The two designs differ on purpose in frame, plinth form and function | Rule "≤ 2 shared cells" does not fit a family |

## How the stand meets the charger

- The charger drops into a **through-pocket**, so it stands on the counter itself. The stand never carries the charger's weight, never covers its vents, and water drains out underneath.
- Pocket = charger footprint + **0.75 mm per side** (`FIT_CLR`). A drop-in fit, not a press fit, because the footprints are not published officially (see below).
- A **7 × 6 mm cord channel** runs under the rear rim and the spine, so the cable leaves at the back. If your charger's cable leaves at the side, rotate the charger; the pocket is symmetric.
- The brush stands on its charger as usual. A **collar** at handle mid-height (centre at 95 mm) catches it if it is knocked. The collar is open at the front: lift the brush 15 mm (clear of the Oral-B pin) and tilt it out.

## Interface dimensions (`brushstand/lib/brushstand.scad`)

| | Oral-B 3757 | Sonicare HX6100 | Status |
|---|---|---|---|
| Footprint W × D | 46.7 × 59.9 mm, rounded (superellipse n = 2.6) | Ø 52 mm, round | Oral-B: third-party measurement. **Sonicare: assumed** |
| Charger height | 34 mm | 46 mm | **assumed** (only sets the collar's minimum height) |
| Brush seat height | 34 mm | 40 mm | **assumed** (render and handle check) |
| Handle Ø | ≤ 31 mm | ≤ 31 mm | typical; collar bore is 40 mm |
| Pocket | 48.2 × 61.4 mm | Ø 53.5 mm | derived |

**Before printing a stand, print `brushstand/calibration/fit-test-<brand>.stl`.** It's a 5 mm ring with the pocket outline and takes about 10 minutes. If the charger doesn't drop in, or rattles, measure the charger with calipers and edit the `charger()` line in the library. Every variant follows.

## Global rules (numbers, enforced by `brushstand/tools/check.py`)

| Rule | Value | Source / reasoning |
|---|---|---|
| Build volume | ≤ 250 mm per axis | P2S 256 mm bed, minus margin |
| Minimum wall | 1.2 mm (3 perimeters) over ≥ 3 layers; bay walls are 2.4 mm | Common FDM rule for a 0.4 mm nozzle |
| Overhang | ≤ 45° from vertical, no supports. Only bridges: the 7 mm cord channel roofs | Common FDM rule; PETG bridges 7 mm easily |
| Collar slope | rise/run = 1.05 (≈ 43.6°) | Stays inside the 45° rule |
| Charger clearance | ≥ 0.5 mm per side checked (0.75 designed) | Allows for an unknown footprint and PETG shrink |
| Handle | Ø 31 mm cylinder from the seat to +150 mm must not touch the stand | Typical handle sizes |
| Brush removal | lift 15 mm, pull forward: the path must be free | Oral-B pin is about 10 mm |
| Stability | tip angle ≥ 15° in every direction, with toothpaste (120 g), floss (40 g) and interdentals (25 g) loaded | Counter knocks; PETG at 55 % effective fill |
| First layers | 0.6 mm elephant-foot chamfer | Clean bottom edge on a textured PEI plate |

## Safety and IP (read before use or sale)

- The stand holds **mains-powered** chargers in a **wet room**. It doesn't modify the charger, cover it or enclose it. Keep using only the manufacturer's charger and plug, keep the plug outside splash zones, and check that the cord isn't pinched in the channel. Anything that changes the charger itself needs a qualified check.
- The brand names describe compatibility only ("for Oral-B 3757 chargers"). If you sell these, use no logos, no brand typefaces and none of the brands' own stand shapes. Neither design copies a manufacturer's holder.

## Sources

From web searches on 2026-12-25. These are the search tool's summaries; the pages were not opened in this session. Third-party figures must be measured before production.

- Oral-B 3757 footprint 46.7 × 59.9 mm and centre pin: MakerWorld, "Oral-B Dual Toothbrush holder – All models", <https://makerworld.com/en/models/2895376-oral-b-dual-toothbrush-holder-all-models>
- Brush on a 3757 charger is ~220 mm tall: Printables 246717, <https://www.printables.com/model/246717-toothbrush-charging-stand-for-3757-oral-b>
- HX6100 holders: Thingiverse 6234854 (holder ~54 × 41 × 22 mm), <https://www.thingiverse.com/thing:6234854>; MakerWorld 1923464, <https://makerworld.com/en/models/1923464-philips-sonicare-charging-station-for-hx6100-and-h>; a fit complaint on MakerWorld 193866, <https://makerworld.com/en/models/193866-philips-sonicare-toothbrush-holder-charging-base>. No official HX6100 dimensions were found, which is why the fit-test ring exists.
- Philips spec sheets (documents.philips.com) list other chargers, not HX6100 dimensions.

## Round 2 additions (03 FLUTE, 04 ARCADE)

| Rule | Value | Why |
|---|---|---|
| Flush charger | stand top = charger height − 2 mm (`flush_h`): 32 mm Oral-B, 44 mm Sonicare | Hides the plastic charger body; the brush still seats on the charger. **Depends on the charger height, which is assumed:** measure it |
| Pocket lead-in | 0.8 mm (was 1.2) | Crisper top edge |
| Floating foot | 2.4 mm inset, 1.6 mm high, chamfered back out at rise/run 1.2 (39.8° from vertical) | Shadow-gap luxury detail that prints without supports |
| Engraved V-lines | 3.0 mm wide, 1.1 mm deep: flanks 36.3° from vertical | Reads at arm's length, no overhang |
| Flutes | pitch 7.5 mm by arc length, radius 2.9 mm, 1.9 mm deep, flat lands ≥ 2 mm | Ionic fluting without knife edges (wall check) |
| Accent parts | separate prints, 0.15 mm press-fit clearance per side, flush | PETG and silk PLA don't fuse, so the ring is a separate part; checks: closed, no overlap with the body, seated |
| Heft | 25 % gyroid infill, 0.16 mm layers | Luxury pieces feel heavy and smooth |
| Materials | matte PETG preferred; matte, silk or stone-effect PLA is acceptable for these finishes. The stand only sees room temperature and the charger's slight warmth, so PLA holds its shape | Luxury finishes are mostly sold as PLA |

## Round 3 additions (05 to 10)

| Rule | Value | Why |
|---|---|---|
| CAD | Python (`stand.py`) with manifold3d; charger numbers read from `brushstand.scad` through `lib/probe.scad` | Twists, spirals and rod cages are far easier as meshes; one source of truth stays |
| Removal | "up": the brush lifts straight out, checked with a 400 mm clear cylinder | Closed collars and cages have no open front |
| Enclosed charger (05, 07) | 4 mm headroom above the charger, roof closing at under 45 degrees | Tolerates a taller charger than assumed |
| Second colour | overhang is also checked on body and colour part together | They print or fit as one |
| Coincident faces | welded with a 0.01 mm nudge in the combined check; meshes simplified at 0.002 mm | Export rounding is not a gap; a real gap still fails the "seated" test |
