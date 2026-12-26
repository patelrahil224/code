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
