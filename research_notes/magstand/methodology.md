# Design methodology for a MagSafe phone stand collection

Scope: methods for generating five clearly different, modern, gallery-grade desk/nightstand stands. Each holds an iPhone by MagSafe and is FDM-printed (PETG/PLA, up to 4 colours via AMS). This note covers ideation methods, movements and styles, and generative techniques, each with its FDM implications. For the history and wording of TRIZ, SCAMPER, Zwicky boxes and biomimicry, see the earlier note `research_notes/Wall clock design methodology/cross_disciplinary_methods.md`. That note is not repeated here; this one only applies those methods to stands.

Research limits this session: www.apple.com and grovemade.com could not be fetched (the hosts are not allowed in this session's network). Points about those sites come from search-result summaries. Statements marked *(general knowledge)* could not be cited this session.

---

## 0. The fixed problem: what every stand must solve

| Constraint | Value / finding | Source |
|---|---|---|
| MagSafe ring in the phone | about 54–56 mm OD × 46 mm ID. Aftermarket N52 rings are sold at 54 × 46 × 2.5 mm and 56 × 46 × 1.5 mm, with a 15 × 6 × 2.5 mm alignment ("clocking") magnet below the ring | [Total Element 54×46](https://totalelement.com/products/54-x-46-x-2-5mm-magsafe-neodymium-rare-earth-magnet-phone-attachment-ring-assembly-with-alignment-magnet-5-pack), [Total Element 56×46](https://totalelement.com/products/56-x-46-x-1-5mm-magsafe-neodymium-rare-earth-magnet-phone-attachment-ring-assembly-4-pack) |
| Gap between magnet and phone | 0.5–0.8 mm of printed skin works; 0.8–0.9 mm matches Apple's reference design (vendor figure) | [Medium: What size is MagSafe magnet](https://medium.com/@duanh148/what-size-is-magsafe-magnet-7b14f5d6c450) |
| Charger puck | the original 15 W puck is about 56 mm Ø × 5.5 mm. The newer 25 W puck is smaller in radius and thinner, so a 15 W pocket will not fit it. Offer two pocket variants, or design a magnet-ring-only "non-charging" version | [Printables 996909](https://www.printables.com/model/996909-15w-magsafe-phone-and-watch-stand), [Printables 741573](https://www.printables.com/model/741573-wireless-magnetic-charger-stand-magsafe-and-equiva) |
| Holding force | about 0.9–1.1 kgf straight pull on a bare phone (vendor estimate). Shear (sliding) resistance is the real failure mode, and thick cases or gaps reduce it | [Smartish](https://smartish.com/blogs/news/how-strong-is-magsafe-on-iphone-18-pro-real-world-pull-tests-and-mount-guide), [Ulanzi](https://www.ulanzi.com/en-gb/blogs/knowledges/magsafe-strong-enough-bicycle-handlebars), [MagBak](https://magbak.com/de/blogs/magbak-blog/n52-magnets-explained-why-magnet-grade-actually-matters) |
| Viewing angle | about 55° from horizontal is the common desk/StandBy angle on popular printable docks. Forté tilts up to 70–75° | [MakerWorld 971481](https://www.makerworld.com/en/models/971481), [MacRumors Forté](https://www.macrumors.com/2021/04/27/twelve-south-forte-magsafe-charger/) |
| Stability | commercial stands get stability from mass (Nomad Stand One Max about 900 g; Grovemade about 1.3 kg with a steel base). A plastic print must get it from **footprint and centre-of-mass geometry**, or from a hidden ballast | [9to5Mac Nomad](https://9to5mac.com/2023/12/12/nomad-stand-one-max-magsafe-iphone-apple-watch-charger/), [9to5Mac Grovemade](https://9to5mac.com/2021/01/11/tested-grovemade-magsafe-stand-beautiful-but-boy-is-it-expensive/) |
| Phone mass | about 170–230 g (Pro Max about 227 g) *(general knowledge)*. A foldable or large phone adds leverage and has tipped upright stands | [GadgetReview](https://www.gadgetreview.com/unfolded-and-unstable-why-your-new-iphone-duo-is-a-tipping-hazard-on-every-magsafe-stand) |

**Design consequence:** every concept is a negotiation between three points: the **magnet disc** (a fixed 56 mm circle tilted about 55–75°), the **phone's centre of mass** (in front of the disc), and the **support polygon** on the table. The five variants should differ in *how* they connect those three points (shell, line, plane, lattice, counterweight), not only in surface styling.

---

## 1. Frame innovation (Kees Dorst)

### Cited
- Dorst's *Frame Innovation* (MIT Press 2015) gives nine steps: **Archaeology, Paradox, Context, Field, Themes, Frames, Futures, Transformation, Integration**. Frames are written as "if the problem situation is approached as if it is…, then…". — [UTS: Dorst TIM Review 2018](https://opus.lib.uts.edu.au/bitstream/10453/131133/1/Dorst_TIMReview_August2018.pdf); [Dorst & Kokotovich IASDR 2015](https://opus.lib.uts.edu.au/bitstream/10453/41436/1/IASDR2015%20Dorst%20%26%20Kokotovich%20Final%20Paper%20186%20.pdf); [MIT Press via Penguin](https://www.penguin.com.au/books/frame-innovation-9780262550963)

### Applied to a stand
- **Archaeology:** the existing frame is "a stand is a wedge or arm that props a phone up". The category is visually saturated with angled slabs and arms on heavy bases.
- **Paradox:** *a heavy, stable object must be made from a light plastic*, and *the phone must look held while nothing appears to hold it*.
- **Themes** (the deeper human side): the bedside ritual of putting the day down, the "altar" of the desk, waiting and resting, display versus utility.
- **Candidate frames** (each a possible variant):
  1. *Stand as a balance scale / mobile*: stability by counterweight, not mass.
  2. *Stand as a single drawn line*: the stand is one gesture (cantilever ribbon), like a calligraphic stroke.
  3. *Stand as a plinth for a portrait*: the phone is the artwork, the stand is a frame or easel.
  4. *Stand as architecture*: a tiny shell or vault (hypar, catenary), the phone as the façade.
  5. *Stand as a growing organism*: lattice or Voronoi bone, material only where stress is.
  6. *Stand as a stack / landscape*: terraces or nested rings (matryoshka) where the phone docks.
  7. *Stand as an "impossible" object*: tensegrity, a phone floating on threads.
- **Futures/Transformation check:** a frame is worth keeping only if it changes a *physical* decision: footprint, load path, or part count.

## 2. Design-by-analogy and biomimicry

### Cited
- Far-field analogies are linked to more original concepts, but they are harder to retrieve and to map. The WordTree method helps designers search outside their domain. — [Chan, Dow & Schunn 2011 (JMD)](https://edrl.engr.wisc.edu/wp-content/uploads/sites/142/2022/02/2011-jmd-distancecommonness.pdf); [Fu et al. 2013](https://www.lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf); [MIT DSpace: functional analogy search](https://dspace.mit.edu/entities/publication/0d9967db-2224-4c1c-b7cc-6129182b7c95)
- Historic proof: Breuer reasoned that tube bent for **bicycle handlebars** could be bent for furniture (Wassily B3). — [MoMA](https://www.moma.org/collection/works/2851); [Domus](https://domusweb.it/en/design/gallery/2024/07/18/breuers-armchair-inspired-by-his-bicycles-handlebars.html)
- The Biomimicry Design Spiral has six steps: **Define, Biologize, Discover, Abstract, Emulate, Evaluate**. — [Biomimicry Toolbox](https://toolbox.biomimicry.org/methods/); [Design Spiral PDF](https://toolbox.biomimicry.org/wp-content/uploads/2017/10/Design.Spiral-Diagram_10.17.pdf)

### Applied
- **Biologize the function:** "hold a flat object at an angle, against gravity, on a small footprint". Natural models: the **leaf on a petiole** (a cantilevered plate on a twisted stem), the **heron or flamingo** (a body balanced over one point, counterweight), **tree buttress roots** (a wide footprint from a slim trunk), **bone trabeculae** (lattice along stress lines), **seed pods / shells** (doubly curved thin shells).
- **Far-field technical analogies:** cello endpin and bridge, music stand, camera tripod head, the drafting lamp's balanced arm, the sundial gnomon, a sail on a mast, an architectural cantilever canopy, a Japanese *tokonoma* niche.
- **Heuristic:** for each variant write the explicit mapping (analogy part → stand part). Example: leaf blade → phone, petiole twist → ribbon twist, root flare → base fillet.

## 3. TRIZ principles that fit a stand

| # | Principle | Stand move | FDM note |
|---|---|---|---|
| 1 | Segmentation | Stand from 2–3 flat-packed plates slotted together (prints flat, ships flat) | Flat parts print strongest. Design slot tolerances of about 0.15–0.25 mm |
| 2 | Taking out | Remove the base: the phone leans on a single foot plus the table (a two-point lean) | Fewer parts; check tipping |
| 4 | Asymmetry | Off-centre column or leg so the stand reads as a gesture, not a wedge | Counter the asymmetric CoM with footprint |
| 7 | Nesting (matryoshka) | Concentric rings or shells nest, and the inner one carries the magnet | Separate colours per ring with no purge waste |
| 8 | Anti-weight / counterweight | A rear lobe or hidden ballast pocket (steel balls, coins, sand) balances the phone | Ballast cavity sealed by a pause-at-height insert |
| 13 | The other way round | Hang the phone *from* an arch instead of propping it from below | Bending load moves into tension |
| 14 | Curvature | Replace planar legs with a continuous curved ribbon or S-curve | Watch overhang above 45° on the inner curve |
| 15 | Dynamics | Rotating disc for portrait/landscape; a rocking base that self-levels | Print-in-place pivot needs about 0.3–0.4 mm clearance |
| 17 | Another dimension | Turn a 2D profile into a twisted extrusion; use the vertical *z* as the colour axis | Colour by height is cheap on AMS |
| 31 | Porous materials | Exposed gyroid or Voronoi body | Self-supporting at small cell sizes |
| 32 | Colour changes | Colour marks function (magnet zone vs body) | Inlays from separate bodies |
| 40 | Composite | Printed body plus a steel/brass ballast insert, a cork foot or a felt pad | Adds perceived quality and weight |

(Principle numbering and names: [TRIZ40](https://triz40.com/aff_Principles_TRIZ.php); [METU](https://ocw.metu.edu.tr/file.php/62/home/lecture/triz/40_inventive_principles.htm).)

## 4. SCAMPER, quick pass

- **Substitute** mass with geometry (counterweight, wide footprint). **Combine** a stand with a catch-all tray, a pen cup, a bud vase or a watch hook. **Adapt** a music stand, a picture easel or a lectern. **Modify/Magnify** one element: an oversized disc halo behind the phone. **Put to other use**: it doubles as a bookend or card holder when empty. **Eliminate** the base or the back. **Reverse**: the phone faces down into a cradle (a "do not disturb" pose), or hangs.
- Source of the checklist: [IxDF SCAMPER](https://ixdf.org/literature/topics/SCAMPER); [Penn State](https://creativity.psu.edu/project/scamper)

## 5. Zwicky morphological box for stands

Pick one cell per row. Five well-spread rows give five distinct stands. (Method: [MindTools](https://www.mindtools.com/aryydrc/attribute-listing-and-morphological-analysis/); [ZHAW](https://zhaw.ch/en/engineering/institutes-centres/ine/smart-city-guide-main-page/idea-generation-tool/morphological-box).)

| Axis | Options |
|---|---|
| A. Load path | compression wedge · cantilever ribbon · arch/vault · tension (tensegrity/hang) · counterweight lever · lattice |
| B. Topology | solid monolith · single line/ribbon · planes slotted together · shell · open frame · stack/nest |
| C. Magnet mount | puck pocket (15 W / 25 W) · ring magnets in a sealed disc · disc as a separate "halo" part · disc on a pivot |
| D. Base strategy | wide footprint · ballast pocket · rocker · three-point tripod · no base (lean) |
| E. Orientation | portrait only · landscape (StandBy) · rotating · two-pose (flip the stand) |
| F. Colour strategy (≤4) | mono matte · colour by height · two-body inlay · each part its own colour |
| G. Metaphor / frame | balance · stroke · plinth/portrait · architecture · organism · landscape · impossible |

Rule of distinctness: **no two variants may share both A and B.**

---

## 6. Movements and styles: the *method* each offers

| Movement | Method (not look) | Stand translation | FDM implication |
|---|---|---|---|
| **Bauhaus** | form follows process and material; standardised elements | A bent-"tube" continuous line, like the cantilever chair, rendered as a round-section printed sweep | A tube sweep prints well lying on its side; split it at the apex for strength along the layers |
| **Dieter Rams / Braun** | "as little design as possible"; honest, unobtrusive, thorough to the last detail ([IxDF](https://ixdf.org/literature/article/dieter-rams-10-timeless-commandments-for-good-design), [Wikipedia](https://en.wikipedia.org/wiki/Dieter_Rams)) | One block and one cut; a single accent colour marks the one active zone (the magnet) | Use flat faces, minimal seams and one accent inlay |
| **Japanese minimalism / *ma*** | the empty interval is designed ([Wikipedia: Ma](https://en.wikipedia.org/wiki/Ma_(negative_space)), [Japan House LA](https://japanhousela.com/articles/a-perspective-on-the-japanese-concept-of-ma)) | A deliberate gap between the phone and the body (the phone "floats" on a thin neck); a low, horizontal base like a *tokonoma* step | Thin necks need generous fillets and printing so the layers run along the neck |
| **Fukasawa: "without thought"** | design for the unconscious gesture ([Wikipedia](https://en.wikipedia.org/wiki/Naoto_Fukasawa)) | A dish or hollow that you *drop* the phone into at night; the magnet snaps and the shape guides | Concave pockets print face up; check top-surface quality (ironing) |
| **Morrison / Super Normal** | the ordinary, perfected through use ([Domus](https://domusweb.it/en/design/2006/07/10/naoto--jasper--super-normal.html), [jaspermorrison.com](https://jaspermorrison.com/publications/essays/super-normal)) | An archetype (bookend, block, lectern) refined, not invented | Small chamfers and fillets carry the quality |
| **Memphis revival** | colour and geometric collision as a reaction to minimalism ([Dezeen](https://www.dezeen.com/2014/04/13/the-return-of-memphis/), [Wallpaper](https://wallpaper.com/design/memphis-revival-the-1980s-design-movement-gains-fresh-momentum-with-new-shows-and-fashion-collections)) | Stacked primitives (cylinder, cone, slab), each its own colour, with the magnet disc as a "sun" | Separate primitives, one colour each; no purge; glue or peg |
| **Brutalism** | raw mass, the board-mark/texture of the process shown | A monolithic block with exposed layer texture or a ribbed "board-formed" surface | Layer lines become the finish; print in matte or stone PLA |
| **Scandinavian** | warmth, soft radii, natural tones | Soft pebble forms, wood-fill PLA, a cork foot | Wood-fill needs a 0.6 mm nozzle; avoid fine detail |
| **Contemporary "objet"** | the object as sculpture first; function is discovered | A form that reads as an art piece when empty (an important test for a nightstand) | Gallery finish: hide seams, matte, no visible supports |
| **Cantilever chairs (Stam/Breuer/Panton)** | one continuous member, stability from geometry, elastic spring | A ribbon S/C-curve: base → upright → overhang to the disc | Cantilevers in PETG creep slowly under constant load *(general knowledge)*. Keep the moment arm short and the section deep |
| **Tensegrity** | separate compression from tension; "floating" ([Ansys](https://www.ansys.com/blog/design-floating-structures-tensegrity), [Hackaday](https://hackaday.com/2020/03/25/table-held-up-by-strings-teaches-physics)) | A phone cradle floating over the base on 3–4 cords or chains | Tensioning is the hard part; use screw-eye or chain adjusters ([MakerWorld 391000](https://makerworld.com/en/models/391000)). Assembly reduces sellability for a beginner |

---

## 7. Generative and mathematical techniques

| Technique | How it generates a stand | FDM implications |
|---|---|---|
| **Ruled surface / hyperbolic paraboloid (hypar)** | Candela built near-4 cm concrete shells from straight lines ([Wikipedia: Candela](https://en.wikipedia.org/wiki/F%C3%A9lix_Candela), [STRUCTURE mag](https://www.structuremag.org/wp-content/uploads/2014/09/D-GA-Felix-Candela1.pdf)). A saddle between a flat base edge and the tilted disc line gives a twisted, stiff thin shell | Double curvature is stiff at a thin wall (2–3 mm). Print upright so layers cross the bending; check the overhang near the saddle edges |
| **Sweep / loft** | Loft from a wide base section to the magnet disc section: one continuous "growth" | Avoid twist faster than the layers can follow (overhang above 45°). Variable-section lofts look premium |
| **Catenary / funicular** | Gaudí's hanging-chain models give compression-only arches when inverted ([Dezeen 2026](https://www.dezeen.com/2026/06/16/colonia-guell-hanging-models-gaudi-centenary/), [Wikipedia: Funicular curve](https://en.wikipedia.org/wiki/Funicular_curve)). An inverted catenary arch spanning the base, with the disc at the crown | An arch printed standing is self-supporting up to about 45° near the springing. Its crown is the weakest layer zone, so thicken it |
| **Cantilever** | One arm from a massive base carries the disc; the visual drama is the overhang | Layer orientation must run *along* the arm; PETG > PLA for creep. A hidden ballast pocket helps |
| **Counterweight balance** | A lever with a pivot or contact point: the phone on one side, a weighted lobe on the other (mobile, scale, heron) | Ballast pocket via pause-at-height (steel shot or coins). The centre of mass must stay over the footprint with and without the phone |
| **Gyroid / TPMS lattice** | Body as an exposed lattice that thickens toward the base (graded density) | Self-supporting at moderate cell sizes; large cells (about 20 mm) lose self-support ([MIT Fab](https://fab.cba.mit.edu/classes/863.22/EECS/people/Yang/week03), [All3DP](https://all3dp.com/1/gyroid-lattices-in-3d-printing-the-ultimate-guide/)). Needs implicit modelling; slicing time is long |
| **Voronoi** | Cells seeded by stress (dense near the neck), struts as bone | Strut overhangs: keep them under about 45° from vertical, or tilt the cells; bridges under about 10 mm ([Hubs](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/), [Onshape](https://www.onshape.com/en/resource-center/tech-tips/top-5-design-tips-for-3d-printing)) |
| **Extrusion of a single line / ribbon** | One 2D calligraphic path extruded to a constant width: the "drawn in one stroke" stand | Print the profile flat on the bed: perfect, no supports, strongest along the path. Colour by height gives stripes along the width |
| **Möbius / twisted band** | A band with a half-twist; the phone sits on the flat zone of the twist | A true Möbius needs supports or splitting into two halves. Use a "half-Möbius" (90° twist) that stays printable |
| **Stack / terraces / contour lines** | Horizontal slices of a terrain (topographic); the disc docks into one terrace | Each slice is a colour band (AMS colour by height); trivially printable |
| **Phyllotaxis / radial pattern on the halo** | Surface texture on the disc halo (sunflower spiral) | Top surface relief only; cheap |

FDM general rules: overhangs about 45° without support; bridges about 10 mm; parts are anisotropic and weakest across layers. — [Hubs](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/); [Ultimaker](https://ultimaker.com/?p=4519); [MIT HTMAA deck](https://fab.cba.mit.edu/classes/863.25/people/SaleemAldajani/week3/groupassignment/slides/sdajani_htmaa_week3_groupassignment.pdf)

---

## 8. Recommended pipeline (inference)

1. **Archaeology → paradox → frames** (section 1): pick 5 frames from different families.
2. For each frame, pick **one far analogy** and write the mapping (section 2).
3. Locate each in the **Zwicky box** and enforce "no shared A+B".
4. Choose a **generative rule** (section 7) that derives the form from the fixed 56 mm disc + tilt + CoM.
5. Apply **one movement discipline** (section 6) as an editing filter, not as a look.
6. **Physics gate:** tipping check with the heaviest phone in portrait and landscape; magnet skin 0.6–0.9 mm; puck variants for 15 W/25 W or a magnet-only version.
7. **Print gate:** no supports, ≤45° overhangs, layers aligned with bending, ≤4 colours with a sensible strategy (by height, separate parts, or inlay).
8. **Gallery gate:** does it read as an object when empty? Is it recognisable in silhouette at thumbnail size?

## Gaps
- No standardised MagSafe shear/tilt test data was found. Run a simple slide-off test at 55°, 65° and 75° with a cased phone.
- Apple's Accessory Design Guidelines (reported detachment-force targets) could not be opened this session ([MacRumors summary](https://www.macrumors.com/2020/11/02/apple-magsafe-design-guidelines-accessory-makers/)).
- PETG creep data for cantilevered arms was not found; treat this as a test item.
