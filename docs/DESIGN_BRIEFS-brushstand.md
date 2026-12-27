# Design briefs: brushstand

Two designs were requested, each in four variants. Four frames were drafted and the two that best fit the two requested functions were kept.

| Draft frame | Kept? | Why |
|---|---|---|
| The stand as a **plinth** | ✔ 01 MINIMAL | The charger becomes a displayed object; nothing else |
| The stand as a **small skyline** | ✔ 02 ORGANIZER | Height says what lives where; reads at once |
| The stand as a **quiver** (tall tube around the brush) | ✘ | Traps water around the charger, hides the brush, hard to clean |
| The stand as a **tray** (flat dish, loose items) | ✘ | Doesn't steady the brush; items fall over |

## 01 MINIMAL: the stand as a plinth

- **Frame:** the stand as a plinth. The charger stops being clutter and becomes the exhibit.
- **Analogy:** a museum plinth with a display hand. The plinth is the soft slab, the exhibit is the charger, and the conservator's gloved hand is the sloped collar, which steadies the object without gripping it.
- **Rule:** offset geometry. The outline is the convex hull of the pocket(s) grown by an 11 mm rim, so the form comes from the charger itself. The collar is the hull of the ring and the spine, cut by one plane tilted at 43.6° (the printing limit becomes the gesture).
- **Discipline:** Dieter Rams' "as little design as possible". TRIZ *taking out*: the stand has no floor under the charger and no closed ring around the brush.
- **Palette and materials:** PETG, warm sand `#D8CAB2` (or any light matte colour), one body.
- **One-second read:** "a soft pebble the charger sinks into, with a hand that steadies the brush."

## 02 ORGANIZER: the stand as a small skyline

- **Frame:** the stand as a small skyline. Three bays step up from front to back, and the height tells you what lives there.
- **Analogy:** a terraced hillside town. Low houses in front don't block the tall ones behind: floss (34 mm) in front, interdentals (48 mm) in the middle, toothpaste (76 mm) at the back. The brushes are the two towers at the edges.
- **Rule:** stepped extrusion. Each row is one slice of the same rounded block, extruded to its own height, and the bay sizes come from the objects they hold (library `BAY_*`).
- **Discipline:** Bauhaus / Swiss grid: orthogonal, equal 2.4 mm walls, one corner radius. TRIZ *segmentation*: one cup becomes three bays matched to their contents, each with a drain hole.
- **Palette and materials:** PETG, sage `#9DB09A` (or white), one body.
- **One-second read:** "a tidy block of steps: floss, interdentals, toothpaste, with the brushes beside it."

## Shared by both

The same library (`brushstand/lib/brushstand.scad`) provides the charger pocket, the cord channel, the spine and the sloped collar. So a correction to a charger measurement fixes all eight stands at once.

---

# Round 2: luxury designs (2026-12-27)

The brief was "really aesthetic, luxurious and modern", with visual references
([`REFERENCES-brushstand.md`](REFERENCES-brushstand.md)). Four frames were drafted and two kept.

| Draft frame | Kept? | Why |
|---|---|---|
| The stand as a **column base** | ✔ 03 FLUTE | Fluting plus a gold line is the strongest luxury signal in the references, and it hides the charger |
| The stand as a **small loggia** (arcade) | ✔ 04 ARCADE | Arches are the 2026 bathroom motif; niches give the organizer a reason to be tall |
| The stand as a **jewellery tray** (shallow brass-rimmed dish) | ✘ | A flat dish can't hide the charger, and its luxury depends on real metal |
| The stand as a **glass cloche** | ✘ | Needs transparent material; FDM can't deliver clear glass |

What changed against round 1, everywhere:
- **The charger disappears.** The stand rises to 2 mm below the charger's top (`flush_h`), so only the seat shows. Round 1 left the white plastic puck in full view, which was the cheapest-looking part.
- **No collar.** Luxury pieces are calm. The brush stands on its charger as the maker intended.
- **Details that read at arm's length:** flutes, an inlay, engraved lines, a floating foot. All of them print without supports.

## 03 FLUTE: the stand as a column base

- **Frame:** the stand as a column base. Each brush rises from a short fluted drum like a column from its base.
- **Analogy:** a classical colonnade. The drum is the column base, the brush is the shaft, the stylobate is the temple platform, and the gold ring is the astragal (the moulding between the parts of a column).
- **Rule:** Ionic fluting. Flutes are spaced evenly *by arc length* around the charger-shaped drum (pitch 7.5 mm, radius 2.9 mm, 1.9 mm deep), with flat lands between them so no edge is thinner than 1.2 mm.
- **Discipline:** modern classicism (restraint, one material and one metal line). SCAMPER *eliminate*: no collar, no visible charger.
- **Palette and materials:** matte charcoal body, silk gold inlay as a separate press-fit part.
- **One-second read:** "a fluted stone drum with a gold ring, and the brush just standing in it."

## 04 ARCADE: the stand as a small loggia

- **Frame:** the stand as a small loggia. A low monolith holds everything; behind it, a screen of arches makes a niche for each brush and for the toothpaste.
- **Analogy:** a Mediterranean courtyard. The block is the stone terrace, the arches are the loggia, the brushes and tube are figures in the niches, and the engraved arch line is the stone moulding.
- **Rule:** arch geometry: tall arches behind the brushes (168 mm), a lower arch behind the toothpaste (126 mm), joined by a wall up to the middle arch's springing line. A V-line 10 mm below the top splits the block into base and cap stone.
- **Discipline:** contemporary Mediterranean (soft clay colour, few lines). TRIZ *merging*: charger stations, bays and backdrop are one object.
- **Palette and materials:** terracotta clay (or warm-white stone, or travertine), matte.
- **One-second read:** "a little clay block with arches behind it, like niches for each brush."

---

# Round 3: sculptural designs (2026-12-27)

The brief: "not so basic, amazing". Research across nine fields:
[`reports/Toothbrush stand design inspiration.md`](../reports/Toothbrush%20stand%20design%20inspiration.md).
Rule for this round: **one generating rule per design**, which also does the job. All six shortlisted concepts were built.

| Design | Frame | Borrowed rule | Discipline | One-second read |
|---|---|---|---|---|
| 05 TORSION | a double-twist column | Gaudí: intersect two opposite twists of one star | one material, one gold line | "a twisting column with a gold crown" |
| 06 NAUTILUS | a shell | logarithmic spiral, 3x per turn; heights climb inward | shell growth ribs; one gold edge | "a green spiral shell with a gold edge" |
| 07 VEIL | a cage of light | hyperboloid of straight lines (Gabo, Shukhov) | only rods, ring, drum | "a gold wire cage on a charcoal drum" |
| 08 ORGAN | a pipe organ | graded pipe heights by a constant ratio | ivory and brass | "a little organ playing behind the brushes" |
| 09 SOLITAIRE | a ring setting | tension setting and emerald cut; clous de Paris | facets only | "a jewel base with claws setting the brush" |
| 10 DISSOLVE | an eroding stone | diamonds growing with height | stone outside, gold inside | "a stone block dissolving into diamonds" |

Changes against the research concepts, and why:
- **VEIL** uses printed square rods instead of hand-strung thread: nothing to assemble, and it prints without supports.
- **DISSOLVE** uses a graded diamond lattice instead of a gyroid: every gyroid has flat spots that would need supports.
- **ORGAN** has raised mouth lips instead of inlays: flush inlays on round pipes left knife edges.
