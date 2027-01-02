# FLUX XL — visual review loop (designs 11–20)

Same camera family, light and true-colour transform as FLUX, plus a **seam close-up** for every design
(`detail.png`, same light, 200–220 mm field centred on a seam crossing): the question "does it read as one piece?"
is judged on that image, not assumed. Scores 1–5: **C**oncept read, **S**ilhouette, **D**rama, c**O**lour,
**F**raming, **N**eighbour difference; plus **J**oint (seam visibility in the close-up). Fix below 4; ≤ 4 rounds.

## Round 0 (found while building, before the review)
- **DAYLIGHT**: month-start bars were 2 mm taller; their shadow lines looked exactly like tile joints → month marks moved to
  6 mm notches at the outline, all bars one height.

## Scores
| # | Round 1 (C S D O F N J → avg) | Change | Final |
|---|---|---|---|
| 11 DIFFUSER | 5 4 4 4 4 5 5 → 4.4 | — (seams in the grooves) | 4.4 |
| 12 GIRIH | 5 5 5 5 4 5 4 → 4.7 | — (hairline through the pattern) | 4.7 |
| 13 FACET | 3 4 3 4 4 4 5 → 3.3* | R1 8 mm facets, calm sky ("pixelated", craters formed a face); R3 crisper craters, 34° slopes ("smudges") | 4.0 |
| 14 RIBBON | 4 5 4 5 4 5 4 → 4.4 | — | 4.4 |
| 15 DAYLIGHT | 4 3 3 4 4 5 5 → 4.0 | R1 bars 22 mm/h (shape fills the panel); R3 noon groove removed (blind read: "a split") | 4.2 |
| 16 CHLADNI | 3 4 3 4 4 4 4 → 3.7 | R1 (7, 3) → (12, 7), grooves 3.2 mm; R3 symmetric form (13, 9) (diagonal read as a scratch) | 4.4 |
| 17 FROST | 3 4 4 4 4 4 4 → 3.9 | R1 wider growth (read as parallel trees); R3 two asymmetric roots (mirrored fans) | 4.3 |
| 18 METAMORPH | 5 4 4 4 4 5 5 → 4.4 | R3 dithered colour transitions (blind read: "three panels") | 4.5 |
| 19 CELLS | 5 5 4 5 4 5 5 → 4.7 | — (jigsaw: seams in the grout) | 4.7 |
| 20 VORTEX | 3 4 4 4 4 4 4 → 3.9 | R1 pitch 13°, longer disc, 90 stars (read as a logo); R3 deeper palette (candy) | 4.3 |

\* FACET's average is pulled down by the concept score: a moon that reads as a pixelated face is a failed concept, so it was fixed first.

## Blind read (round 2)
A subagent saw only the renders and seam close-ups (no briefs) and was asked what each is and whether it reads as one piece:

| # | Blind read | One piece? | Action (round 3) |
|---|---|---|---|
| 11 | grey checkerboard of blocks ("plaid / QR code") | faint joints, the grid hides them | kept: the number pattern is the concept |
| 12 | Moroccan star tilework | one piece (hairlines up close) | kept |
| 13 | pale pixelated sphere/moon; "smudgy patches look like flaws" | one piece | craters crisper and larger, slopes 28° → 34° |
| 14 | four interwoven ribbons ("a bit logo-like") | one piece | kept |
| 15 | striped spindle; **"obvious joints: a dark line splits it"** | **no** | the noon groove (meant to hide the seam) read as a split → removed; the seam is now a hairline across bars |
| 16 | gold wave pattern; "the hard diagonal looks like a scratch" | one piece | symmetric (sum) Chladni form (13, 9): no forced diagonal |
| 17 | white coral / frosted trees; "two mirrored fans look computer-made" | one piece | two asymmetric roots |
| 18 | shapes morphing; "abrupt colour bands cut it into three panels" | one piece | colour transitions dithered |
| 19 | pebble mosaic; "stray odd-colour cells look random" | one piece (cell gaps hide the joints) | colour noise 0.07 → 0.03 |
| 20 | spiral galaxy; "cartoonish candy colours" | one piece | deeper palette (midnight, deep violet, dusty plum, pale gold) |

Rounds used: 3 of 4 (round 1 changes, round 2 blind read, round 3 changes + final renders). No concept was replaced with a spare.

## Remaining weaknesses (honest)
- **FACET** shows Fresnel-like step lines at the moon's limb: each facet copies the sphere's slope but its height resets
  (a dome of those slopes would be ~170 mm deep, the cap is 25 mm). It reads as part of the piece, not as a defect.
- **GIRIH, CHLADNI, FROST, RIBBON, VORTEX** have straight seams crossing the pattern: hairlines in the close-ups; real
  visibility depends on print quality (elephant foot, warping) and on using one spool per colour.
- **DAYLIGHT** is quiet by nature (a data piece); its horizontal seam now crosses every bar at noon as a hairline.
- **Sub-millimetre notches** where a colour edge crosses a seam at a shallow angle (visible in the VORTEX and CHLADNI close-ups):
  the strip on one side is thinner than a nozzle line, so it is left out rather than printed as a ragged line.
- **DIFFUSER** reads as "busy / QR-like" to a fresh eye: the quadratic-residue sequence is the concept; kept.

## Second edition (January 2027)
The scores above belong to the first edition. This pass redrew FACET, DAYLIGHT, CHLADNI and VORTEX, recoloured the other
six and added a room view for each. The details are in [DESIGN_BRIEFS-flux-xl.md](DESIGN_BRIEFS-flux-xl.md). It was
judged by eye on the new photos; the blind read was not repeated.
