# FLUX — visual review loop

Renders: same camera family (front, 9° left, 7° below, 70 mm lens), same raking key light from the upper
left, true filament colours (Blender "Standard" transform after round 1, because AgX lifted and desaturated
them), an 86 × 86 mm light switch as the scale cue. Scores 1–5 on: **C**oncept reads at once, **S**ilhouette,
**D**rama, c**O**lour, **F**raming, **N**eighbour difference. Rule: fix every design below 4; replace a
concept that still fails after 2 rounds; at most 4 rounds.

## Blind read (round 1)
A subagent saw only the renders (no briefs) and was asked what each one is:

| # | Blind read | Intended one-second read | Match |
|---|---|---|---|
| 01 | topographic river map with orange streams | flowing lines, like wind or water | yes |
| 02 | **a ceiling air vent / speaker grille** | it shimmers and moves | **no**: fixed in rounds 2–3 |
| 03 | two water-drop ripples colliding | ripples in water | yes |
| 04 | three-panel sunrise, retro rainbow ("nursery") | the sun rising in three pictures | yes (style note) |
| 05 | orange dot sun over water, raised pegs | a sunset made of dots | yes |
| 06 | woven basket lattice ("loose strip ends") | woven basket / fabric | yes: ends fixed |
| 07 | desert hills / sand layers on two panels ("generic, flat") | rock layers broken by a crack | partly: deepened |
| 08 | nested coral arches, a doorway or niche | an arch tunnel into the wall | yes |
| 09 | eye-like diamond-circle behind slats ("jagged, glitch") | circle from the left, diamond from the right | partly: fixed |
| 10 | **air-conditioning vent / radiator grille** | a wave hidden in lines | **no**: redesigned |

## Scores
| # | Round 1 (C S D O F N → avg) | Change | Final |
|---|---|---|---|
| 01 STREAM | 4 3 4 4 4 5 → 4.0 | — | 4.0 |
| 02 MOIRÉ | 4 4 3 3 4 4 → 3.7 (blind: vent) | R2 black walls (worse: black disc). R3 ivory walls 3.5 mm, both ring centres off-centre so rings run out of the disc | 4.0 |
| 03 RIPPLE | 5 4 5 4 4 4 → 4.3 | — | 4.3 |
| 04 SUNRISE | 4 3 3 4 3 4 → 3.5 | R2 168 → 200 mm panels, golden-ratio bands, deeper palette. R3 terraces 1.8 → 3 mm | 4.0 |
| 05 HALFTONE | 5 4 4 5 4 5 → 4.5 | (pre-review: linear dot size, darker water, 6.5 mm screen) | 4.5 |
| 06 WEAVE | 5 4 4 4 4 5 → 4.3 | R2 keep only strand pieces woven into both other families; deeper ochre/rust | 4.3 |
| 07 STRATA | 4 3 3 4 3 3 → 3.3 | R2 panels 200 → 230 × 150 mm, steps 2.2 → 3 mm, darker palette, fault throw 14 → 18 mm | 4.0 |
| 08 PORTAL | 5 5 5 5 4 5 → 4.8 | — | 4.8 |
| 09 TWOFACE | 3 4 4 4 3 5 → 3.8 | R2 prisms 6 → 4 mm pitch, each picture quantised per prism half (no slivers, finer steps); render from left AND right | 4.5 |
| 10 FIN | 2 3 2 2 4 4 → 2.8 (blind: vent) | R2 redesigned: the dune field now bends every fin in plan (lens) as well as setting its height; forest/sand instead of black/white | 4.0 |

Rounds used: 3 of 4. No concept needed replacing with a spare (FIN was redesigned within its brief in round 2 and passed).

## Remaining weaknesses (honest)
- **SUNRISE** keeps a decorative, "retro rainbow" character the blind reader called nursery-like: it is the
  most conventional piece of the ten, by brief (mid-century).
- **MOIRÉ**'s effect is strongest in person (parallax); a still render shows the beat bands but not their motion.
- **STRATA** is calm rather than dramatic; it relies on raking light.

## Second edition (January 2027)
The scores above belong to the first edition. This pass redrew SUNRISE, STRATA and PORTAL, deepened the palettes of
the others (MOIRÉ: new wall only) and gave every piece a new main shot, a close-up and a room view
(`tools/studio.py`, "Khronos PBR Neutral" transform, so filament colours stay true). The details are in
[DESIGN_BRIEFS-flux.md](DESIGN_BRIEFS-flux.md). It was judged by eye on the new photos; the blind read was not repeated.
