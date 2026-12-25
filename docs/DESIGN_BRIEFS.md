# Design briefs — the 20 clocks

## Method in one page

The research (`reports/Wall clock design methodology.md`) points to one
repeatable pipeline. Each clock went through all of it:

1. **Frame first (Kees Dorst, *Frame Innovation*).** Decide what the clock *is*:
   a landscape, an instrument, a repaired heirloom, an optical event. A new
   frame gives a new object. A new colour only gives a variant.
2. **One far-domain analogy, mapped explicitly.** Design-by-analogy research
   (Fu et al. 2013, Chan et al. 2011) shows that distant sources give the most
   novel results. They are only usable if you write down what plays **centre /
   hour / minute**.
3. **Zwicky morphological box.** There are seven axes: outline · dial field ·
   hour markers · hands · depth strategy · colour/material · time metaphor. Each
   clock is one path through the box. No two clocks share more than two cells.
4. **One TRIZ / SCAMPER operator to push it further.** Segmentation, Taking out,
   Asymmetry, Nesting, Another dimension, Colour change, Porosity, Other way
   round, and so on.
5. **Nelson/Harper rule.** People read the *angle* of the hands, not numerals.
   So numerals are optional, and the 12 positions can be carried by anything
   (bosses, gaps, shards, peaks).
6. **Rams / Braun discipline.** Use an achromatic or tonal field with **one
   signal colour**, and hands that always win legibility.
7. **DFM gate.** The design must pass the global rules in `docs/PLAN.md`.

### The morphological box

| Axis | Options used |
|---|---|
| Outline | circle · square · golden rectangle · nautilus · polygon · no outline (floating) · broken ring |
| Dial field | flat · relief · pierced/openwork · layered stand-off · faceted · generated texture |
| Hour markers | none · 12 bosses · gaps · shards · cut-through slots · numerals (cropped) · peaks · nodes |
| Hands | baton · needle · leaf · skeleton · sun/moon discs · brush · counterweighted |
| Depth | engraved · terraced · stand-off layers · fins/shadow · domes |
| Colour | mono + 1 signal · tonal gradient (AMS bands) · primaries · stone + gold · black on black |
| Time metaphor | growth · repair · map · sound · light/shadow · orbit · data · breath · labyrinth · dissonance |

---

## 01 · PHYLLO — "the clock as a seed head"
- **Analogy:** sunflower capitulum. *Centre* = floret origin, *hours* = the 12
  florets that grow largest, *minute* = a thin stem-like needle.
- **Form:** 400 domed bosses on Vogel's spiral (n·137.508°, r = c√n). Height
  grows with radius. Twelve bosses near the hour angles are enlarged and printed
  in the signal colour. There is no rim (TRIZ 2, *Taking out*): the field just
  ends.
- **Palette:** bone white field, saffron hour florets, graphite hands.

## 02 · KINTSUGI — "the clock as a repaired heirloom"
- **Analogy:** a broken bowl mended with gold. *Hours* = 12 shard seeds,
  *centre* = the impact point.
- **Form:** a Voronoi fracture seeded so the shards radiate from the centre.
  Each shard is a separate raised plate, slightly tilted (wabi-sabi). The gold
  seam layer shows through the cracks (TRIZ 1, *Segmentation*; 40, *Composite*).
- **Palette:** charcoal "stoneware" shards on a gold (silk PLA) underlayer.

## 03 · GUILLOCHÉ — "the clock as an engine-turned jewel"
- **Analogy:** the rose engine, a watch-dial lathe. *Hours* = petals of the
  hypotrochoid.
- **Form:** 36 nested hypotrochoid ribbons as raised line-work (0.8 mm lines),
  with a 12-lobed rosette in the middle band. Twelve slot apertures pierce the
  outer band.
- **Palette:** silk silver field, midnight-blue hands (the "blued steel"
  tradition).

## 04 · TERRAIN — "the clock as a landscape"
- **Analogy:** a topographic map. *Hours* = 12 summits around a caldera,
  *centre* = the lake.
- **Form:** contour terraces from a summed-Gaussian height field with 12 peaks
  around the ring. Each terrace is a 1.2 mm step. The steps are grouped into 4
  AMS colour bands, like a hypsometric tint (TRIZ 32, *Colour change*).
- **Palette:** lake blue → sage → sand → snow.

## 05 · GROOVE — "the clock as a record of a sound"
- **Analogy:** a vinyl LP. *Centre* = the label, *hours* = transients in the
  waveform, *minute* = the tonearm.
- **Form:** a spiral groove (28 turns) whose depth is modulated by a synthetic
  waveform. The waveform spikes at each hour angle. The minute hand is shaped
  like a tonearm with a headshell.
- **Palette:** matte black disc, one cream label, copper tonearm.

## 06 · COFFER — "the clock as brutalist architecture"
- **Analogy:** a coffered concrete ceiling (Kahn, Breuer). *Hours* = 12 coffers
  with stepped pyramids, *centre* = the oculus.
- **Form:** a square slab with a 5 × 5 grid of deep coffers (stepped walls in
  three 2 mm risers). The central coffer is open for the movement hub. A
  continuous perimeter coffer ring carries 12 deeper "hour" coffers.
- **Palette:** concrete grey (matte PLA / marble PLA), signal orange minute
  hand.

## 07 · ROSE WINDOW — "the clock as a window"
- **Analogy:** a gothic rose window. The *wall* becomes the glass (*ma*,
  negative space). *Hours* = 12 lancets.
- **Form:** pierced tracery: 12 pointed-arch lancets, a ring of 12 trefoils and
  a central hexafoil hub. The wall colour shows through every opening.
- **Palette:** ivory stone tracery, black needle hands.

## 08 · NEOPLASTIC — "the clock as a composition"
- **Analogy:** De Stijl planes. *Hours* = only 4 primaries at 12/3/6/9,
  *centre* = deliberately off the visual centre (TRIZ 4, *Asymmetry*).
- **Form:** a square outline built from overlapping rectangular planes at three
  heights, with black bars as stand-off "lead lines". The shaft sits at a
  golden-section intersection, not in the middle of the square.
- **Palette:** white, black, red, yellow, blue — five AMS colours as separate
  bodies.

## 09 · VIBRATION — "the clock as an optical event"
- **Analogy:** a Soto vibration piece. *Hours* = 12 nodes where the moiré
  fringes converge.
- **Form:** a back disc of concentric rings, plus a radial-line grille floating
  6 mm in front of it on 12 posts (TRIZ 17, *Another dimension*). Walk past
  the clock and the field shimmers.
- **Palette:** black back, white grille, red seconds.

## 10 · ASTROLABE — "the clock as an instrument"
- **Analogy:** an astrolabe and orrery. *Hour hand* = a sun disc on a pierced
  arm, *minute hand* = a crescent moon, *dial* = the tympan.
- **Form:** nested stand-off rings (mater, limb with 72 graduations, pierced
  rete with star pointers). The tympan has almucantar-like arcs (TRIZ 7,
  *Nesting*).
- **Palette:** antique brass / bronze PLA, a dark-blue tympan.

## 11 · NIGHTINGALE — "the clock as a dataset"
- **Analogy:** Florence Nightingale's polar-area "rose" diagram. *Hours* = 12
  equal-angle wedges whose radius grows hour by hour, so the silhouette is the
  data.
- **Form:** 12 wedge plates with r(h) = 62 · 1.072^h mm. They step up in height
  with each hour and are separated by 1.5 mm gaps. The outline spirals like a
  nautilus.
- **Palette:** a single-hue gradient (4 AMS tints) from pale to deep teal.

## 12 · ENSŌ — "the clock as a single breath"
- **Analogy:** a Zen brush circle. *Twelve* = the gap where the brush lifted.
  There are no other markers (Rams: as little design as possible).
- **Form:** a ring of varying width and height that swells like a loaded brush
  and frays into dry-brush "bristle" tails near the gap. The hub floats on three
  thin spokes printed in the wall colour (they disappear).
- **Palette:** sumi black ensō, a vermilion seal (hanko) square at 5 o'clock.

## 13 · GNOMON — "the clock as light and shadow"
- **Analogy:** sundial and brise-soleil fins. *Hours* = 12 tall fins whose
  shadows sweep the wall, *centre* = the noon point.
- **Form:** 60 radial fins whose height follows a cosine (tallest at the 12
  hour positions). They sit on a thin ring, so the raking light of the room
  writes moving shadows (TRIZ 15, *Dynamics*, borrowed from the sun).
- **Palette:** warm white, which shows shadows best. Brass hands.

## 14 · TURING — "the clock as a living pattern"
- **Analogy:** Gray–Scott reaction–diffusion (coral, animal markings). *Hours* =
  12 seeds that nucleate the pattern.
- **Form:** a simulated Turing pattern (seeded at 12 hour points) is contoured
  into polygons and extruded as a 1.6 mm relief. The pattern fades out inside
  the hand sweep for legibility.
- **Palette:** coral pink relief on deep-sea navy.

## 15 · TRUCHET — "the clock as a labyrinth"
- **Analogy:** Truchet tiles and the labyrinth walk. *Hours* = 12 rings where the
  paths close, *centre* = the goal.
- **Form:** quarter-arc Truchet tiles on a 10 mm grid, clipped to a circle. Arcs
  are raised ribbons. The orientation is seeded deterministically, so each print
  of a given seed is identical while the seed parameter makes every clock unique.
- **Palette:** off-white ribbons on terracotta.

## 16 · DISSONANCE — "the clock as two rhythms"
- **Analogy:** girih / Penrose tenfold order (Darb-i Imam, 1453) against the
  twelvefold order of time.
- **Form:** a Penrose P3 rhomb tiling (thick and thin rhombs in two heights). A
  12-fold index ring floats over it. Where the two symmetries nearly agree
  (12, 6) the indices are longer. The tension is the subject.
- **Palette:** lapis + turquoise rhombs, gold index ring.

## 17 · TYPECROP — "the clock as a poster"
- **Analogy:** Swiss International-style posters. Numerals are cropped by the
  edge, so the *frame* does the composition.
- **Form:** a square plate with huge numerals 12, 3, 6, 9 (bold sans), each
  running off its edge. They are inset as separate colour bodies, flush with
  the face (AMS inlay). The other hours are tiny dots.
- **Palette:** paper white, black numerals, one red "12".

## 18 · NAUTILUS — "the clock as growth by proportion"
- **Analogy:** a golden spiral and the chambered nautilus. *Centre* = the
  spiral's eye (the shaft), *hours* = the septa.
- **Form:** an outline built from golden-ratio quarter-circle chambers. Septum
  walls are curved ridges, and each chamber is recessed to a different depth.
  The shaft sits in the eye, so the hands sweep over an asymmetric silhouette.
- **Palette:** pearl white chambers, tiger-stripe bronze septa.

## 19 · HARMONOGRAPH — "the clock as a pendulum's drawing"
- **Analogy:** a decaying harmonograph trace. *Hours* = 12 nodes where the curve
  crosses itself on the outer orbit.
- **Form:** a single continuous 1.6 mm wire-line (damped Lissajous, ratio 12:11
  with slow decay) drawn as an openwork relief on a thin transparent backing
  disc. Printed in one colour, so the line seems to float on the wall.
- **Palette:** black line on clear PETG (or white backing), white hands.

## 20 · ORIGAMI — "the clock as a folded sheet"
- **Analogy:** Ron Resch / Miura folding. *Hours* = 12 radial valley folds,
  *centre* = the point where all creases meet.
- **Form:** a faceted 12-sided relief: each sector is folded into alternating
  triangular facets (mountain/valley), so the clock looks like one sheet of
  folded paper. Light turns the facets into a 24-tone gradient.
- **Palette:** single matte white or pastel, and the light does the rest.
  Graphite hands.
