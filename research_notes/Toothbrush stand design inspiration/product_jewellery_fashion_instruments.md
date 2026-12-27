# Form languages from product design icons, jewellery and watchmaking, fashion, and musical instruments for a luxurious, modern, support-free FDM toothbrush charging stand

Brief recap used for all print notes: countertop stand 70-200 mm wide, up to ~170 mm tall. It hides an Oral-B Type 3757 (~47x60 mm) or Sonicare HX6100 (~52 mm round) inductive charger, holds 1-2 brushes, and can have bays for paste, interdental brushes and floss. Printed on a Bambu Lab printer (0.4 mm nozzle, 256 mm bed, AMS with 4 colours) with no supports: overhangs at or below 45 deg from vertical, walls at least 1.2 mm.

General print rule used below: a surface facing down needs to be within 45 deg of vertical. Vertical extrusions, shapes that widen toward the base, planar facets with their down-facing faces at or below 45 deg, and shallow reliefs (depth no more than about half the pitch) all print cleanly. Horizontal holes and down-facing domes need teardrop or diamond tops, or 45 deg chamfers.

## 1. Product design icons: what makes objects iconic, and how the methods map to the stand

### Takeaway
The icons in this set each rest on one generating method that can be reused without copying a shape: (a) one part repeated and mirrored, with a contrasting joint (Yanagi); (b) basic geometry, a sphere against a line, set off-balance on purpose (Anastassiades); (c) one fluid volume dressed in a panelled, riveted skin (Newson); (d) one continuous strip bent into a path (Arad); (e) a reduced, nature-derived structure, one material, as little mass as possible (Lovegrove); (f) graphic colour blocking of plain volumes (Sottsass/Memphis). The vertical-strip method (d) and the mirrored-part method (a) fit support-free FDM best.

### Cited Findings
- **Sori Yanagi, Butterfly stool (1954):** two identical pieces of moulded plywood, joined by a metal cross bar and fitting. Each piece forms half the seat and one leg. — [V&A](https://collections.vam.ac.uk/item/O1370748/butterfly-stool-stool-yanagi-sori/)
- The NGV describes two moulded rosewood plywood pieces joined by a brass bar under the seat. — [NGV](https://www.ngv.vic.gov.au/explore/collection/work/145467)
- Yanagi developed it with the Sendai Research Institute, which built aeroplane fuselages from moulded plywood. — [V&A](https://collections.vam.ac.uk/item/O1370748/butterfly-stool-stool-yanagi-sori/)
- It won gold at the 1957 Milan Triennale. — [Vitra](https://www.vitra.com/en-ca/product/details/miniatures-collection-butterfly-stool)
- **Michael Anastassiades:** his work combines elementary shapes, mainly linear elements and spheres, in a search for balance. — [Culture Trip](https://theculturetrip.com/europe/cyprus/articles/michael-anastassiades-designing-geometric-simplicity); [Azure](https://www.azuremagazine.com/article/designer-michael-anastassiades/)
- His IC Lights for Flos balance opal glass spheres on slanting batons, creating visual tension that challenges ideas of stability. He names light, balance, movement, space and timelessness as core qualities. — [Designboom interview](https://www.designboom.com/design/michael-anastassiades-interview-maison-objet-paris-designer-of-the-year-2020-01-22-2020/); [Tatler Asia](https://www.tatlerasia.com/homes/architecture-design/cypriot-designer-michael-anastassiades-philosophy-in-life-and-design)
- He is credited with bringing brass and spheres back into contemporary design. — [Tatler Asia](https://www.tatlerasia.com/homes/architecture-design/cypriot-designer-michael-anastassiades-philosophy-in-life-and-design)
- **Marc Newson, Lockheed Lounge (designed 1986):** a fibreglass-reinforced polyester core with blind-riveted sheet aluminium. — [Phillips](https://www.phillips.com/detail/marc-newson/87514)
- Newson's own site says the 1988 edition of 10 used thin, hand-fitted, riveted pure aluminium panels, up to six months per piece. — [marc-newson.com](https://marc-newson.com/lockheed-lounge/)
- The shape loosely follows the chaise in David's portrait of Madame Récamier. The name refers to Lockheed and the look of an aircraft fuselage. — [Dezeen](https://www.dezeen.com/2014/12/12/a-zdvent-calendar-lockheed-lounge-marc-newson/)
- Conflict: Dezeen says "welded". Phillips and Newson's site say riveted, which is more specific.
- **Ron Arad, Bookworm (1993):** first made in tempered/sprung steel. Kartell has produced it in extruded PVC since 1994. Users bend the strip into a curl or a straighter line to suit the wall. — [Irish Times](https://www.irishtimes.com/life-and-style/homes-and-property/fine-art-antiques/design-moment-bookworm-1993-1.3591040); [V&A](https://collections.vam.ac.uk/item/O145097)
- **Ross Lovegrove, "organic essentialism":** each object is reduced to its essential elements. Nature is efficient "not a straight-line way". — [Domus](https://domusweb.it/en/design/2008/01/03/organic-essentialism.html)
- His Supernatural chair is a single piece of glass-fibre-reinforced polypropylene, under 2.5 kg. He agrees that such forms cost more to produce. — [Stylepark interview](https://www.stylepark.com/en/news/my-stuff-is-fat-free-thats-how-humans-how-life-should-be)
- **Ettore Sottsass, Carlton (1981, first Memphis collection):** wood with plastic laminate. It combines a room divider, bookcase and chest of drawers. — [The Met](https://www.metmuseum.org/art/collection/search/486989)
- It is described as epitomising brightly coloured laminates, graphic forms and non-functional elements. — [Dezeen](https://www.dezeen.com/2015/08/03/ettore-sottsass-memphis-group-carlton-storage-unit-tahiti-lamp-postmodernism/amp/)
- **Braun / Oral-B:** Dieter Rams was Braun's Head of Design from 1961 to 1995. Braun began using the Oral-B brand for electric toothbrushes after both joined the Gillette group (1984). Oral-B has been part of P&G since 2006. — [Wikipedia: Braun](https://en.wikipedia.com/wiki/Braun_AG); [Wikipedia: Oral-B](https://www.wikipedia.org/wiki/Oral-B)
- The iF Design Award entry for the Braun Plak Control D 5 plus (1994) credits "Braun Produktgestaltung" (the in-house design department), not Rams personally. — [iF Design](https://ifdesign.com/en/winner-ranking/project/braun-plak-control-d-5-plus/19924)

### Inferences: concrete stand concepts (methods, not copies)
1. **"Twin Wing", from Yanagi's identical-halves method.** One STL is printed twice and mirrored by rotating it 180 deg about the vertical axis. Each half is a single sweeping C-curve shell: it rises from the base, cups one brush, and its foot curls under to form half of the charger pocket. The halves are joined by a contrasting "bar": a 5-6 mm brass rod pressed through, or a gold-silk PLA spline printed separately.
   - Two-brush version: each wing holds one brush. Single-brush version: the wings close around one brush.
   - *Print:* print each half upright, so the curve rises at no more than ~40 deg from vertical and the inside of the C opens upward. Shell 1.6-2.0 mm. Rod hole is horizontal, so give it a teardrop top. Identical parts halve the design work and look deliberate.
2. **"Sphere and Baton", from Anastassiades' balance method.** A low stone-coloured disc or hemisphere hides the charger. Rising from it is a thin baton, 8-12 mm, leaning 12-18 deg off vertical. A gold sphere of 25-35 mm sits on the baton as a counterweight or finial. The brush stands upright next to the leaning baton, so the visual tension comes from upright brush against leaning line.
   - *Print:* the hemisphere prints dome-up with no problem. A full sphere needs its lower half replaced by a 45 deg cone ("onion/ogive bottom") or a flat seat. Alternatively print the sphere as two hemispheres, each dome-up, glued at the equator. A baton leaning under 20 deg is trivial. Strength: print the baton in PETG or with 4 walls.
3. **"Riveted Pod", from Newson's skin-over-volume method.** A single fluid pod with no corners, a blobject that holds the charger and the brush well. Its surface is split into a few large, soft panels by 0.4 mm V-grooves, with a row of tiny raised hemispherical "rivets" (1.5-2 mm) along each seam.
   - *Print:* the pod must widen toward the base, or its down-facing curvature must stay at or below 45 deg. Make the top of the pod the brush collar. Rivet dots on near-vertical walls print fine. Print in silver/titanium silk PLA so the panels read as metal.
4. **"Ribbon", from Arad's single bent strip.** One constant-thickness ribbon (2.0-2.4 mm), wound in plan. An outer loop wraps the charger. The ribbon then spirals inward into a brush ring, peels off into a paste bay and ends in a small floss hook. The ribbon's top edge rises along its length: low at the paste bay, tall at the brush.
   - *Print:* every wall is a vertical extrusion of a 2D curve, so there are zero overhangs. This is the most FDM-native idea in this report. A ramped top edge reads as sculpture.
5. **"Essential Branch", from Lovegrove's reduced, nature-derived structure.** A minimum-material lattice of 3-5 tapering branches grows from the charger ring and splits to cradle the brush. Fillets are generous, with no straight lines.
   - *Print:* branches must lean no more than 40 deg from vertical and must widen toward the base. Lovegrove-type forms are easy to model with tools such as nTop or Blender geometry nodes with a 45 deg constraint.
6. **Colour-block accent, from Sottsass's laminate colour blocking.** Plain primitives (cylinder, slab, cone) each get one flat AMS colour, for example terracotta base, off-white column, black cap, a sliver of yellow.
   - *Print:* colour that changes between layers (in Z) is cheap. Several colours within one layer cost purge material and time, so design colour bands as horizontal strata. This is the loudest option and less "luxe" than 1-5. Use only one accent colour if the aim is luxury.
- **What makes them iconic, overall:** a single dominant gesture (one curve, one strip, one sphere on one line), a visible and honest joint or support, and one material contrast (wood against brass, metal skin against a soft volume, matte against gloss).

### Gaps
- Not researched this session: Jasper Morrison (Super Normal), Zaha Hadid Design objects, Karim Rashid, Muller Van Severen, and Alessi beyond Memphis. Search budget went to the items above. The designer's own site (michaelanastassiades.com) was blocked by the session's network allowlist, so his own philosophy page was not read.
- No reliable source was found showing how Braun/Oral-B toothbrush and charger design language changed over time, or whether Rams worked on the D5. Only the in-house credit is confirmed.
- **IP caution (reasoning, not legal advice):** do not reproduce recognisable silhouettes such as the Butterfly stool profile, Lockheed Lounge proportions with full rivet cladding, the Bookworm extrusion, or Braun/Oral-B product shapes. Take the method (identical halves, strip-in-plan, panelled skin), not the outline.

## 2. High-end bathroom and tabletop object design: what details signal luxury

### Takeaway
The best-documented luxury retail interiors here (Aesop by Snøhetta) signal luxury through: one dominant, matte, mineral material that wraps everything (plaster, clay, gypsum, concrete); a repeated vaulted or arched geometry; and a small amount of warm metal (brass) or wood. For the stand this means: matte mineral or stone-fill filament, tone-on-tone, one geometric motif repeated, and one small metal accent.

### Cited Findings
- **Aesop Oslo, Prinsens gate (Snøhetta, 2014):** ten intersecting domes of different proportions span the ceiling, finished in matte gypsum plaster. — [Dezeen](https://www.dezeen.com/2014/12/16/snohetta-aesop-prinsensgate-oslo-norway-100th-store/); [Snøhetta](https://www.snohetta.com/projects/aesop-oslo)
- Another Snøhetta Oslo Aesop used faceted oak panelling. — [Dezeen](https://www.dezeen.com/2016/07/01/snohetta-aesop-store-interior-design-oslo-faceted-oak-panelling/amp/)
- **Aesop Düsseldorf:** Douglas fir shelving curves around the interior like an amphitheatre. — [Wallpaper](https://wallpaper.com/lifestyle/aesop-and-snohetta-collaborate-on-new-store-in-dusseldorf-germany)
- **Aesop London, Duke of York Square (Snøhetta):** pink-pigmented clay plaster covers walls, ceiling and arches. A central column branches into twelve clay-clad arches. — [Dezeen](https://www.dezeen.com/?p=1150615)
- **Aesop Sydney (Snøhetta):** a "robust material palette of stone, brass metal and concrete". — [ArchDaily overview](https://www.archdaily.com/775470/9-aesop-stores-that-revitalize-architectural-simplicity?ad_medium=gallery); [Wallpaper visual history](https://www.wallpaper.com/gallery/lifestyle/a-visual-history-of-aesops-best-designer-stores)

### Inferences: concrete stand concepts
1. **"Intersecting Vaults".** A solid block (e.g. 150 x 80 x 110 mm) is carved from below by several intersecting shallow vaults of different spans, Boolean-subtracted from its underside and sides. The top is a single crisp plane with the brush hole or holes.
   - *Print:* subtract only pointed (gothic) arches, or arches whose spring points are at or below 45 deg. A round vault becomes a 45 deg-tangent pointed vault. This is a richer next step from the user's earlier "arched clay screen", with the arches made volumetric.
2. **"Branching Column".** A central column that hides the brush splits at the top into 4-6 arch ribs. The ribs land on a ring that encloses the charger, like a tree or capital.
   - *Print:* the ribs must lean no more than 45 deg (pointed arch). Print in matte terracotta or "clay" PLA.
3. **Luxury detail checklist:** matte over glossy for the body; one metal accent (gold-silk PLA ring or a real brass rod/insert); a 0.6-1.0 mm chamfer or reveal shadow-gap where the parts meet; a tone-on-tone two-colour palette; weighted base (steel washers or shot in a sealed cavity) so it feels heavy; felt or cork pad underneath. Most of these are reasoning and should be validated against product references.

### Gaps
- Not researched this session: Vipp, Menu/Audo, Ferm Living, Tom Dixon, Georg Jensen product details. No sources were collected for them, so no claims are made about them.
- No Kengo Kuma Aesop interior was found. The search returned none.

## 3. Jewellery and watchmaking: guilloché, hobnail, Côtes de Genève, facets, bezels, tension settings

### Takeaway
Watch and jewellery finishing offers repeatable surface patterns (hobnail pyramids, parallel stripes) and setting logic (a stone held by compression between two arms). Pyramidal hobnail relief is close to ideal for FDM: if pyramid height is no more than half the pitch, every face is at or below 45 deg. A "tension setting" gives the most striking structural idea: the brush appears gripped between two converging arms.

### Cited Findings
- **Guilloché** is an umbrella term for decorative engraved surface patterns. Traditional types include clous de Paris, satiné circulaire and sauté piqué. — [Ethos Watches guide](https://www.ethoswatches.com/the-watch-guide/guilloche-pattern)
- **Clous de Paris (hobnail):** intersecting engraved lines that form tiny pyramids. It is described as the most common guilloché. — [Berrys watch glossary](https://berrysjewellers.co.uk/pages/watch-glossary); [Ethos](https://www.ethoswatches.com/the-watch-guide/guilloche-pattern)
- Conflict: some sources describe raised pyramids, others hollowed lines that leave pyramids.
- **Côtes de Genève (Geneva stripes):** parallel straight striping, mostly on movement parts, made with a rotating peg by hand or machine. — [Cortina Watch](https://www.cortinawatch.com/en/?p=34668); [Luxuo](https://www.luxuo.com/style/watches/finishing-point-everything-you-need-to-know-about-watch-crafting.html)
- Conflict: Berrys describes "undulating lines, like waves". Treat that as the outlier.
- **Tension setting:** the band is spring-loaded to press the stone at its girdle, with grooves forming a shelf. Physically it is compression, not tension. — [Wikipedia: Tension ring](https://en.wikipedia.org/wiki/Tension_ring); [Blue Nile](https://www.bluenile.com/blog/diamonds-jewelry/tension-set-diamond-ring)
- The ring is made to fit one stone. Retailers disagree on long-term security. — [Diamonds.pro](https://www.diamonds.pro/education/tension-settings); [Whiteflash](https://www.whiteflash.com/blog/tension-engagement-rings/)

### Inferences: concrete stand concepts
1. **"Tension Set".** Two thick arms (or one split C-band, seen from the side) rise from a low charger plinth and lean inward at 25-40 deg. They stop 2-4 mm short of the brush handle at about 60-80 mm height, leaving a visible gap. A small inner "groove shelf" lip (a 45 deg chamfered notch) cradles the handle if it tips. The brush reads like a gem held between the arms. A gold-silk inner face makes the "setting" glint.
   - *Print:* arms leaning inward are overhangs, so keep the inner faces at or below 45 deg and use 4+ walls. Do not rely on PLA spring force for real clamping: PLA creeps. If clamping is wanted, use PETG or TPU pads.
2. **"Hobnail Drum / Hobnail Slab".** The whole outer body (or only a band) gets a clous de Paris relief.
   - Geometry: pitch 3-5 mm, raised pyramid height of at most pitch/2. Example: 4 mm pitch and 1.2 mm height gives faces about 31 deg from vertical, which prints cleanly on a vertical wall. Rotate the grid 45 deg so the facets are diamonds, which makes the layer stepping harder to see.
   - Hollow (intaglio) version: the upper face of each recess is the overhang, and the same at-most-pitch/2 rule applies.
   - Matte stone PLA gives a velvet sparkle. Silk PLA gives a guilloché-like flicker.
3. **"Geneva Stripes" in FDM.** Parallel sawtooth bands (10-14 mm wide, each a 15-25 deg single chamfer, alternating direction) wrap the body horizontally or diagonally. Light catches alternate bands the way Côtes de Genève does. This works best in silk PLA.
   - *Print:* horizontal sawtooth bands must keep their down-facing chamfer at or below 45 deg. Vertical bands have no overhangs at all.
4. **"Cut Stone".** The body is a large faceted gem form, e.g. an elongated step/emerald cut seen in plan. The crown (top) facets slope up to a flat "table" with the brush hole or holes. Below the girdle there is a short pavilion that tapers inward at no more than 45 deg (prints fine), resting on a slightly recessed foot.
   - Plan the facet counts so the down-facing pavilion facets are 30-45 deg from vertical.
5. **"Bezel Collar".** A raised rim of 3-5 mm around each brush hole or the charger top, edged with fine vertical knurling or coin-edge reeding, in AMS gold.
   - *Print:* vertical knurls do not overhang. Use the generic coin-edge or knurl. Do not copy a specific brand's fluted bezel.
6. **Pavé dots:** a field of 1.5-2 mm raised hemispherical dots on a top or front plane, printed in a second colour, can suggest pavé. It is optional and risks reading "bling".

### Gaps
- Brand motifs (Cartier, Bulgari) were not researched as sources. **IP caution (reasoning):** avoid recognisable trade-dress devices such as panther heads, snake-scale coils, a specific fluted-bezel profile, or a branded "tapisserie" dial grid. Keep to generic, centuries-old guilloché methods (hobnail, stripes, sunburst).
- Real faceting angle tables for gem cuts were not looked up.

## 4. Fashion and textiles: pleats, origami tessellations, quilting, 3D-printed couture, frozen drape

### Takeaway
Fashion offers rule-based ways to make surfaces: pleating (vertical, constant-section, so FDM-perfect); algorithmic folding of a flat sheet into a 3D form (Miyake 132 5. with Jun Mitani); rigid-origami tessellations (Miura-ori, Yoshimura) made of planar facets; and the digital "texture inside the file" approach of Iris van Herpen. Vertical pleats and Yoshimura-on-a-cylinder fit a round Sonicare charger especially well.

### Cited Findings
- **Issey Miyake 132 5. (2010):** the Reality Lab team adapted computer-scientist Jun Mitani's (University of Tsukuba) algorithms for folding flat material into 3D forms. — [Dezeen](https://www.dezeen.com/2010/10/05/132-5-by-issey-miyake/amp/); [Design Observer](https://designobserver.com/132-5-issey-miyake/)
- There are 10 base folded forms, which become garments when the top of the folded square is pulled up. — [Dezeen](https://www.dezeen.com/2010/10/05/132-5-by-issey-miyake/amp/); [Cooper Hewitt](https://collection.cooperhewitt.org/objects/51497535)
- The name means: 1 piece of cloth, 3 dimensions, 2 dimensions when folded, 5 for the moment of wearing. The garments use recycled PET polyester. — [Tokyo Weekender](https://www.tokyoweekender.com/2010/12/issey-miyake-unfolds-a-new-line/); [Design Observer](https://designobserver.com/132-5-issey-miyake/)
- **Miura-ori:** crease lines alternate mountain and valley, with parallelogram panels. It folds rigidly: panels stay flat and all motion is at the creases. It is the standard example of a rigidly foldable pattern. — [Wikipedia: Miura fold](https://wikipedia.com/wiki/Miura-ori); [Princeton origami engineering primer](https://paulino.princeton.edu/journal_papers/2024/NRMP_Primer_OrigEng_2024.pdf)
- **Yoshimura pattern:** Wikipedia says it cannot fold rigidly. An NSF-hosted paper lists it among rigid patterns. This conflict is unresolved. — [Wikipedia: Miura fold](https://wikipedia.com/wiki/Miura-ori); [NSF PAR paper](https://par.nsf.gov/servlets/purl/10590946)
- **Iris van Herpen, Voltage (January 2013):** a skirt and cape made with Neri Oxman (MIT Mediated Matter) and Stratasys, with a texture like clusters of seashells. The colouring was controlled within the digital file. A separate dress was made with Julia Koerner and Materialise. — [Dezeen](https://www.dezeen.com/2013/01/22/voltage-3d-printed-clothes-by-iris-van-herpen-with-neri-oxman-and-julia-koerne/); [MIT Media Lab Anthozoa](https://www.media.mit.edu/projects/anthozoa/overview/)
- **Crystallization (2010)** was her first 3D-printed range, made with Daniel Widrig and Materialise. — [Fast Company](https://www.fastcompany.com/1671688/iris-van-herpens-3-d-printed-laser-sintered-couture)

### Inferences: concrete stand concepts
1. **"Pleat Column".** An oval or round body (around the 52 mm Sonicare puck, or the 47x60 Oral-B) wrapped in 24-48 vertical knife or accordion pleats. Pleat depth is modulated along the height: deep at the base, fading to smooth at the brush collar. Optionally add a slow twist of 15-30 deg over the full height.
   - *Print:* vertical pleats do not overhang. With a twist, check the local lean stays at or below 45 deg. 1.6 mm walls. In matte white or sand this reads as frozen fabric.
2. **"Pulled-Up Square", using the 132 5. method (fold a flat sheet algorithmically into 3D).** Start from a flat square or hexagonal crease pattern lying on the counter. "Pull" its centre up into a faceted crown that hides the charger and opens at the top into the brush hole. The base outline stays a crisp polygon (the "unfolded sheet").
   - *Print:* the faceted crown widens toward the base, so it prints naturally. Down-facing (valley) facets near the top must be checked at 45 deg or less. Generate with Rhino + Crane / Kangaroo origami or Blender. Avoid copying any specific Miyake garment geometry.
3. **"Yoshimura Drum".** A cylinder or truncated cone with diamond-buckling (Yoshimura) facets. It suits the round Sonicare charger and a single brush.
   - *Print:* choose the diamond aspect so every down-facing triangle is 25-40 deg from vertical. Taller-than-wide diamonds help. This is a big step up from the earlier "fluted drum" and still prints without supports.
4. **"Miura Wall".** A slab organizer whose front face is a Miura-ori tessellation, with parallelogram facets in a zigzag. The front pockets for paste, floss and interdentals sit inside the larger "valley" cells.
   - *Print:* zigzag pleats seen in plan, extruded vertically with a slight per-row shift, keep every facet at or below 45 deg.
5. **"Quilted Plinth".** Soft pillowed cells (convex, 10-15 mm, about 2 mm proud) with small "stitch" dimples at the corners on the base band. This is the leather-goods feeling of luxury.
   - *Print:* low-curvature pillows on vertical walls are fine. **IP caution (reasoning):** avoid a diamond quilt combined with chain or monogram cues, which are associated with fashion houses. Use a square or hexagonal grid.
6. **"Frozen Drape".** One continuous "cloth" surface draped over the charger and brush holder, with folds falling to a hem that flares out at the counter.
   - *Print:* a hem that widens toward the base is self-supporting. Avoid undercut fold lips. Use a sculpting tool (Blender cloth sim, then remesh) with a 45 deg overhang check.
7. **"Shell Cluster / Lamellae", using the Van Herpen / Oxman texture-in-the-file method.** Radial fins or ruffled lamellae around the base, generated parametrically. The AMS assigns colour by height: for example, a deep colour at the base fading through 3 tones to white at the top.
   - *Print:* the fins must be vertical or lean outward downward. Thin fins should be at least 1.2 mm.

### Gaps
- Smocking and quilting construction sources were not collected this session.
- **IP caution:** do not imitate Miyake's pleated-garment or tote patterns, or Bao Bao's triangular-tile layout. I believe Miyake has enforced design rights on these, but I did not confirm it with a source this session, so verify before any commercial use.
- Robert Lang's tessellation references were not fetched.

## 5. Musical instruments: organ pipes, piano keys, violin scroll and f-holes, harp strings, brass bells, rosettes

### Takeaway
Instruments offer proportion systems (organ pipes graded by a length/pitch ratio) and iconic cut-outs or flares. The graded-height "organ" cluster of vertical tubes is the most FDM-native idea in the whole study: every tube is a vertical extrusion, and the tubes can double as holders for brushes, paste, floss and interdental brushes.

### Cited Findings
- **Organ pipes:** pitch follows length. A pipe half as long sounds an octave higher. A stopped pipe sounds an octave lower than an open pipe of the same length. — [Wikipedia: Organ pipe](https://www.Wikipedia.com/wiki/Organ_pipe)
- "Scale" is the ratio of pipe diameter to speaking length, and it is the main factor in flue-pipe tone. — [BYU Organ Tutor](https://organ.byu.edu/organtutor/organ_registration/tone_families/families_intro/page3.htm)
- A classic rule made diameter vary with roughly the 5/6 power of length, which is too loud in the bass. Scaling rules are still being refined. — [Wikipedia: Organ pipe](https://www.Wikipedia.com/wiki/Organ_pipe); [Acta Acustica 2025](https://acta-acustica.edpsciences.org/articles/aacus/pdf/2025/01/aacus240117.pdf)

### Inferences: concrete stand concepts
1. **"Organ".** A row or arc of 4-7 vertical tubes on a shared plinth that hides the charger. Heights are graded by a constant ratio. For example, each tube is about 0.84 of the one before (the length ratio of a minor third), from the tallest (brush, about 150-170 mm) through paste, interdentals and floss down to about 60 mm. Diameters follow a gentler scale, the way organ diameters do.
   - Each tube gets a cut organ "mouth": a flattened chevron window with a pointed upper lip.
   - *Print:* tubes are perfect vertical extrusions. The mouth's top edge must be a 45 deg chevron or pointed arch, never flat. Use a gold mouth "lip" band through AMS. Stone, matte white or black tubes with brass mouths would look high-end.
2. **"Bell".** The body is an inverted brass bell: an exponential flare, wide at the counter and narrowing to a slim neck that becomes the brush collar.
   - *Print:* flaring toward the base is self-supporting. If the flare opens upward as a cup (e.g. a paste cup), clip the curve where its tangent reaches 45 deg. Real bell rims exceed 45 deg. Gold silk inside, matte outside.
3. **"Rosette".** On the top face of a low disc or slab, concentric inlay rings around the brush hole, like a guitar soundhole rosette, in 2-3 AMS colours. Make them 0.4-0.6 mm deep inlays, or keep them flush.
   - *Print:* there is no geometry risk, but rings within the same layer cost purge material and time, so limit them to the top 1-2 mm.
4. **"Scroll / f-cut", with brief geometry only, unsourced.** A spiral volute as the finial of a paste or floss bay, extruded in plan so it prints without overhang. Or an S-shaped pierced slot through a vertical wall, with its round terminals changed to teardrops for printability.
5. **"Keys".** A low organizer front of alternating flush and raised bars in two colours (2+3 grouping rhythm), with the raised "black keys" as dividers between bays. Vertical bars print trivially. The facts about key rhythm were not sourced this session.
6. **"Harp".** A tall frame with a field of thin vertical ribs (at least 1.6 mm) as a screen behind the brush. The ribs vary in length along a curved top rail. Vertical ribs print well. The curved rail must stay at or below 45 deg, or be a pointed arch.

### Gaps
- Not sourced this session: organ façade layout conventions, violin f-hole and scroll geometry, piano key grouping specifics, harp and brass flare equations, rosette construction. The concepts above use only general geometry.

## 6. Which surface languages are best suited to support-free FDM (ranking)

### Takeaway
Ranked by ease of printing without supports and by visual payoff: (1) vertical extrusions in plan (ribbon/Bookworm-type strip, organ tubes, pleats, harp ribs, Miura zigzag) have zero overhang and the highest reliability. (2) Planar facet systems with checked angles (Yoshimura drum, gem-cut body, pulled-up square, hobnail relief with height at most pitch/2) are very good and look the most "luxury". (3) Shapes that widen toward the base (bell, drape hem, pod, branching column) are good. (4) Sphere-on-line, intersecting vaults and tension arms are good with specific fixes: ogive bottoms, pointed arches, 4+ walls. (5) In-layer multicolour (rosette rings, pavé, Memphis blocks) is possible but costs purge time and material, so put colour changes in Z where possible.

### Cited Findings
- The overhang limits come from the user's brief. For relief geometry, the pyramid face angle comes from atan(height/(pitch/2)). That is geometry, not a cited source.
- The hobnail pyramid structure (pattern of intersecting lines forming pyramids) — [Berrys](https://berrysjewellers.co.uk/pages/watch-glossary)
- Miura-ori panels are planar and fold rigidly, which makes them a natural fit for facet-based modelling — [Wikipedia: Miura fold](https://wikipedia.com/wiki/Miura-ori)

### Inferences
- **Most striking non-basic shortlist (a suggested blend across domains):**
  - **A. "Organ in Stone"**: a graded tube cluster, matte stone body, brass-coloured chevron mouths, a hidden charger plinth.
  - **B. "Tension-Set Gem"**: a faceted emerald-cut plinth with two converging arms "setting" the brush, a hobnail band on the plinth and a gold-silk inner face.
  - **C. "Yoshimura Pleat Drum"**: diamond-buckled cylinder for the Sonicare, with pleat depth fading into a smooth bezel collar.
  - **D. "Ribbon"**: a single rising strip wound in plan around the charger, brush, paste and floss.
  - **E. "Twin Wing"**: identical mirrored halves joined by a brass rod.
- Combine at most two languages per piece: one structural (tubes, ribbon, facets) and one surface or detail (hobnail, gold mouth, bezel). Restraint reads as luxury.
- **Practical luxury checklist for all concepts:**
  - matte body with one metallic accent
  - weight added inside a sealed cavity
  - a 0.5-1 mm chamfer on every top edge, which hides the first-layer and top-layer look
  - seam placed at the back
  - 0.12-0.16 mm layer height on curved or faceted shells to reduce visible stepping
  - an elephant-foot chamfer at the base
  - drainage: slots in the floor of each bay, plus a lip of at least 3 mm above the charger so water cannot pool on the charger

### Gaps
- No print trials were done. The facet and relief angles above are calculated, not tested on a printer.
- No source was found for the visual effect of silk vs matte PLA on guilloché-like reliefs. This is untested.
