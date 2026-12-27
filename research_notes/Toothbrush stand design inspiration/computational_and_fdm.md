# Generative / Computational Design and FDM-Specific Aesthetics for a Luxurious 3D-Printed Toothbrush Charging Stand

Scope note: research was limited by network access. `n-e-r-v-o-u-s.com` (Nervous System blog) and `iquilezles.org` (Inigo Quilez SDF articles) could not be fetched in this session because the hosts are outside the allowed network domains, so findings about them come from search-result snippets only. Implementation recipes (formulas, OpenSCAD/Python approaches, overhang maths) are the researcher's own engineering reasoning. They are listed under "Inferences", not presented as cited facts.

Hard constraints used throughout: Bambu Lab P2S, 0.4 mm nozzle, 256 mm bed, AMS (4 colours), no supports, overhang at most 45 deg from vertical, walls at least 1.2 mm (3 perimeters of about 0.42 mm). Charger pockets: Oral-B 3757 about 47x60 mm, Sonicare HX6100 about 52 mm round. Bathroom use means wet, toothpaste residue, and frequent wiping.

## Q1. Triply periodic minimal surfaces (gyroid, Schwarz P/D, lidinoid): self-supporting? How are they used in premium objects? Wall thickness and print behaviour

### Takeaway
TPMS sheets are the most "computational-luxury" texture available, with a strong art pedigree (Bathsheba Grossman's metal Gyroid). On FDM they are only *locally* self-supporting. Every TPMS has points where the surface is horizontal, so at decorative scale (cells of 15-40 mm) those zones sag unless the lattice is stretched vertically or the cell is kept small. Use a TPMS as a sheet (|f| < t) clipped inside a calm outer envelope, not as the whole object.

### Cited Findings
- Bathsheba Grossman's *Gyroid* is a 10x10x10 cm algorithmically generated sculpture, 3D printed in steel/bronze composite by ExOne/ProMetal and hand-finished. The gyroid was discovered by NASA physicist Alan Schoen in 1968 and divides space into two congruent regions — [SIGGRAPH History Archive](https://history.siggraph.org/artwork/bathsheba-grossman-mathematical-sculptures); [Digital Engineering 24/7](https://www.digitalengineering247.com/article/the-marriage-of-math-and-art-in-3d-printing); dated 2005 by [Bridges gallery](https://gallery.bridgesmathart.org/exhibitions/2019-icerm-illustrating-mathematics/bathsheba-grossman) vs 2008 for the collection record at SIGGRAPH (sources conflict on the date).
- Grossman's "Gyroid, Schwarz surfaces and Snub 24-Cell are purely algorithmic" — [SIGGRAPH History Archive](https://history.siggraph.org/?p=17505).
- A secondhand student report says Grossman's FAQ asks people not to reverse-engineer her designs. Treat her work as inspiration only and do not copy it — [MIT fab class page](https://fab.cba.mit.edu/classes/863.22/EECS/people/Yang/week03) (unverified against her own site).
- In FFF, TPMS wall thickness is constrained by the nozzle, so slicers vary the cell size (lambda) to set density — [engrXiv preprint on TPMS in FFF](https://engrxiv.org/preprint/download/5827/version/7684/9703/8118).
- In a ceramic-filament gyroid study, prescribed wall thicknesses were *not achieved* in print, and cell size mattered more than wall thickness for strength — [Springer, Progress in Additive Manufacturing](https://link.springer.com/article/10.1007/s40964-025-01457-y) (search-snippet level).
- Metal-AM TPMS studies define a critical overhang angle of at least 25 deg and recommend short overhangs. Teardrop-shaped features can remove internal supports where overhangs exceed 45 deg. These are metal-process figures, not polymer FDM — [Springer IJAMT](https://link.springer.com/article/10.1007/s00170-025-15575-y).
- Self-supporting overhangs exist "up to some maximum angle" because successive layers bond to each other. Path-planning research shows standard 3-axis FDM can print horizontal cantilevers without support (a specialist G-code strategy, not a slicer default) — [3Dnatives, support-free research](https://www.3dnatives.com/en/support-free-3d-printing-research-15062026/).

### Inferences
- **Why TPMS is not fully self-supporting.** The gyroid sheet f(x,y,z) = sin x cos y + sin y cos z + sin z cos x = 0 has points where its normal is vertical, so the surface is locally horizontal there. Around them the overhang reaches 90 deg. Gyroid *infill* prints fine because cells are about 5-10 mm and the horizontal patches are tiny bridges. At decorative cells of 20-40 mm those patches become several mm wide and droop. Schwarz P is worse: it has a horizontal "dome" over every vertical opening. Schwarz D and the gyroid are the most forgiving. Lidinoid is more intricate (busier) and shares the same issue.
- **Fixes that keep it support-free:**
  1. **Vertical stretch.** Evaluate f(x, y, z/k) with k = 1.6-2.5. This steepens all slopes by roughly a factor of k, shrinks the horizontal patches and turns openings into tall gothic slots. It also reads as more elegant and "architectural" than an isotropic gyroid.
  2. **Small cells.** Use cell sizes of 8-14 mm with sheet thickness at least 1.2 mm (|f| < t, choosing t so the sheet is about 1.2-1.6 mm). Check by slicing.
  3. **Rotate the lattice** about Z only (keeps the stretch) and **clip with a smooth envelope** so no TPMS edge starts in mid-air.
  4. Run an **overhang check** in Python: compute face normals of the marching-cubes mesh and flag faces whose normal z-component is below -cos(45 deg) = -0.707 (downward-facing steeper than 45 deg). Iterate k and the cell size until the flagged area is negligible (under about 2-3 mm wide patches, which bridge fine).
- **Implementation (Python).** Sample f on a numpy grid at 0.3-0.5 mm resolution over the stand's bounding box. Take `skimage.measure.marching_cubes(np.abs(f) - t, 0)` to get a thick sheet. Intersect with the envelope SDF (take max(sheet_sdf, envelope_sdf) *before* meshing, so the result stays watertight). Convert to `trimesh`, then boolean-union with the solid charger pocket and brush sockets via `manifold3d`. Doing the clipping in SDF space avoids fragile mesh booleans on millions of triangles. Decimate to about 300-800k triangles for slicing speed.
- **Luxury reading.** A gyroid fills only a *band* or *window* of an otherwise smooth, monolithic body (for example the lower 40 mm "plinth" band, or a vertical spine). The calm surface around it frames it like a jewel setting. Print it in a single matte colour (white, bone, charcoal) so the form, not the colour, carries the effect.
- **Bathroom hygiene risk.** Open TPMS cells trap toothpaste and water. Keep TPMS on non-splash zones (the back spine and the outer sides of the plinth). Never use it where brush heads drip. Alternatively, back it with a closed inner wall so it is a relief rather than a through-lattice; that is easier to wipe and still reads as a lattice from 1 m away.

**Form ideas**
1. *"Gyroid Monolith"*: a 70x70x120 mm soft-cornered block whose central third is a vertically stretched (k = 2) gyroid sheet. The top is solid (brush socket plus charger pocket below) and the base is solid (rubber-foot grooves). It looks like a carved alabaster block with a dissolving waist.
2. *"Schwarz-D Spine"*: a two-brush stand whose rear backplate (about 150x40x160 mm) is a stretched Schwarz-D relief backed by a solid 1.6 mm wall. Two smooth cups sit in front. Print it in silk-white for a pearlescent lattice.
3. *"Dissolve gradient"*: a solid smooth body at the bottom morphs into gyroid at the top by varying t(z) (thick to thin) or blending f with the envelope SDF (`mix(envelope, gyroid, smoothstep(z0, z1, z))`). This reads like porcelain evaporating. Use it only on the back half.

### Gaps
- No polymer-FDM study gave a validated overhang/sag table for gyroid sheets at 15-40 mm cell size. The stretch and cell-size guidance above is engineering inference, so test-print a 40 mm coupon.
- Nervous System's own technical blog posts could not be fetched (host blocked).

## Q2. Other generative techniques: how they work, code implementation, printability, form ideas

### Takeaway
The techniques that read as **calm luxury** are those producing one continuous, slowly varying surface: twisted/morphing lofts, ruled hyperboloids, superformula sections, terraced contours, and low-amplitude displacement (reaction-diffusion or phyllotaxis relief). Those producing **many holes or branches** (Voronoi, space colonization, L-systems) quickly look "maker-busy" and trap dirt. Use them sparingly, as a single framed panel.

### Cited Findings
- **Space colonization / Hyphae.** Nervous System's Hyphae lamps are grown with a simulation based on leaf-vein formation (the Runions et al. 2005 space-colonization algorithm), extended by the studio to grow across 3D surfaces. They are SLS-printed in nylon with LED light and sell for about $300 (older listings $500) — [Nervous System blog, Hyphae tag](https://n-e-r-v-o-u-s.com/blog/?tag=hyphae); [Hyphae Lamps post](https://n-e-r-v-o-u-s.com/blog/?p=1701); [SHFT listing](https://shft.com/product/hyphae-lamp); [Arturbane](https://www.arturbane.com/collections/nervous-system).
- **Reaction-diffusion at two scales.** Nervous System's "Seed" uses reaction-diffusion at different scales: the larger pattern sets the lamp's overall topography and the smaller pattern sets surface thickness — [Nervous System blog](https://n-e-r-v-o-u-s.com/blog/?cat=1) (search snippet).
- **Customer-driven generative products.** Nervous System releases work online as interactive applets (e.g., Cell Cycle, Kinematics) that customers use to craft personalized products — [About Nervous System](https://n-e-r-v-o-u-s.com/about_us.php); [Nervous System blog](https://n-e-r-v-o-u-s.com/blog/?cat=25).
- **Superformula (Gielis, 2003).** It generalises the superellipse: r(phi) = (|cos(m phi/4)/a|^n2 + |sin(m phi/4)/b|^n3)^(-1/n1). A 3D surface comes from multiplying two superformulas r1 (longitude) and r2 (latitude); m sets the rotational symmetry (lobes) and n1-n3 the shape — [Wikipedia: Superformula](https://en.wikipedia.org/wiki/Superformula); [Gielis SIGGRAPH 2004 poster](https://history.siggraph.org/wp-content/uploads/2023/01/2004-Poster-004-Gielis_Superformula-solutions-for-3D-Graphic-Arts-and-CAD_CAM.pdf).
- A study tuning superformula parameters for automatic evolution of 3D-printable objects found parameter ranges {0-20}, {0-60}, {0-120} gave the most promising results — [UMS eprint record](https://libmast.utm.my/Record/ums.eprints-20526).
- **Biomimetic density variation.** Lilian van Daal's Biomimicry Soft Seat (2014) uses varied material distribution in a single printed material, inspired by plant cells: lower density gives flexible zones and more material gives stiffness. It was SLS-printed in polyamide — [Dezeen](https://www.dezeen.com/2014/08/05/biomimicry-3d-printed-soft-seat-chair-by-lilian-van-daal/). Her later Radiolaria chair is inspired by unicellular micro-organisms — [Design Milk](https://design-milk.com/3d-printed-chair-mimics-microscopic-organisms/).

### Inferences (technique-by-technique, with implementation, printability and form ideas)

**A. Twisted and morphing extrusions (lofts with twist).** *Highest value for effort.*
- How: sweep a 2D section up Z while rotating it (twist), scaling it, and/or interpolating between two shapes (e.g., rounded square to circle, or 6-lobe to 12-lobe).
- Code: in OpenSCAD use `linear_extrude(height=h, twist=deg, scale=s, slices=200) profile();`. For a shape morph, build the loft in Python: sample N points per section with an equal point count on both shapes, interpolate per layer, rotate, stack, and triangulate the side walls (trimesh), then cap. Alternatively use the `skin()` loft in BOSL2 for OpenSCAD.
- Printability: the lateral shift of any edge per mm of height is r·dtheta/dz. Keep **r·dtheta/dz ≤ 1** (45 deg). Example: r = 40 mm and 180 deg twist over 150 mm gives 40·pi/150 = 0.84, about 40 deg, OK. The limit for 150 mm at r = 40 is about 215 deg. Scale changes add an inward or outward lean. Leaning *inward* going up is always safe.
- Calm-luxury reading: a **fluted section with 24-40 shallow lobes twisted 60-120 deg** looks like a twisted marble column or a Murano glass vase. It is far richer than the earlier straight fluted drum, without being busy.
- Form ideas: (1) *"Torsion Column"*: a single-brush column, 60 mm round, 150 mm tall. A 32-flute section twists 90 deg and morphs from fluted at the base to smooth round at the top, where the brush socket sits. The charger sits in the base. (2) *"Twin Helix"*: a two-brush stand made of two twisted columns, counter-rotating (+90 / -90 deg), joined at a shared plinth, mirrored like a DNA pair. (3) *"Square-to-Circle Morph"*: a footprint that is a soft rounded square (fits the 47x60 Oral-B charger) morphing to a perfect circle at the top, with a 45 deg twist. It reads as quiet and architectural.

**B. Ruled surfaces / hyperboloids ("string-art" look).**
- How: connect point i on a bottom circle to point i+k on a top circle with straight rods. The envelope is a hyperboloid of one sheet. Two families (+k and -k) cross into a lattice, like the Shukhov tower.
- Code: in OpenSCAD use `hull()` of two small spheres or cylinders per rod in a `for` loop, then union. Or use Python with manifold3d cylinders. Use 24-48 rods, each 2.0-2.4 mm thick (at least 1.2 mm wall rule; thinner rods wobble).
- Printability: rod tilt from vertical is atan(chord/H), where chord = 2R·sin(pi·k/N). Keep chord ≤ H for ≤ 45 deg. Rod crossings are self-supporting. Rods must start on a solid ring (base) and end on a solid ring (top collar).
- Luxury reading: very strong, recognisably "architectural", and calm when using a single family (one direction only, a twisted cage) in matte black or champagne-gold silk. A crossed double family is busier.
- Form ideas: (1) *"Shukhov Cage"*: a solid oval base hides the charger, and a 140 mm rod-cage hyperboloid rises to a solid top ring that holds the brush. The brush stands visibly inside the cage. (2) *"Hourglass Duo"*: two-brush, with a waisted single-family hyperboloid skin wrapping a solid inner core. (3) A ruled **twisted band** as a decorative collar between plinth and brush cup.

**C. Superformula / supershape sections.**
- How: use the 2D superformula as the cross-section (m = 4-8 lobes, n1 large for soft lobes) and optionally vary the parameters with height.
- Code: Python, polar sampling of r(phi), then a loft (as in A). OpenSCAD can do it with `polygon([for (a=[0:1:359]) r(a)*[cos(a),sin(a)]])` plus `linear_extrude`.
- Printability: the same as A. Avoid n1 < 1 (spiky stars produce sharp concave cusps that trap dirt).
- Form ideas: (1) a soft 5-lobe "petal" plinth (m = 5, n1 = n2 = n3 about 2-4) that morphs to a circle at the brush socket. (2) A 3-lobe section for a 2-brush plus toothpaste organiser, with one lobe per item, so the footprint itself expresses the function.

**D. Contour / topographic stacking (terraces).**
- How: generate a smooth height field or landform (noise or the sum of Gaussians), slice it at 2-4 mm intervals, and stack the contour slabs, like a topographic model or the Arcology/"stepwell" look.
- Code: Python with `skimage.measure.find_contours` on the heightfield at levels z_i, then offset and extrude each into a slab with shapely + trimesh, or OpenSCAD `linear_extrude` of imported polygons.
- Printability: each terrace must step **inward** going up (a ziggurat), otherwise it is an unsupported ledge. Terraces of 2-4 mm height give strong horizontal light/shadow lines that harmonise with FDM layer lines.
- Form ideas: (1) *"Strata"*: a stand shaped as a smooth hill, terraced in 3 mm steps, with brush sockets "drilled" into the summit. With an AMS 4-colour gradient on the terraces (e.g., sand to bone white) it reads as sedimentary stone. (2) Terraced pools: the toothpaste/floss bays as stepped "rice-terrace" basins (with drainage slopes).

**E. Reaction-diffusion (Gray-Scott) and other displacement-mapped surfaces.**
- How: simulate Gray-Scott on a 2D grid with dA = D_A ∇²A − AB² + f(1−A) and dB = D_B ∇²B + AB² − (f+k)B. Typical parameters D_A = 1.0, D_B = 0.5, f ≈ 0.035-0.055, k ≈ 0.06-0.065 give labyrinth/coral or spot patterns. Use the field as a height map.
- Code: numpy with a convolution Laplacian, a few thousand iterations. Wrap the grid periodically around the cylinder circumference (seamless). Displace each vertex of a finely subdivided body along its normal by the field × amplitude (trimesh), or bake it into an SDF before marching cubes.
- Printability: keep the relief amplitude at 0.6-1.5 mm with blurred/smoothstep edges so the relief slope stays ≤ 45 deg. Very shallow relief is always printable on vertical walls.
- Luxury reading: at low amplitude on a matte white body it looks like **coral, brain-coral porcelain, or etched stone**, and is very premium. High amplitude or through-holes look busy and trap dirt.
- Form ideas: (1) a smooth oval stand whose lower 50 mm carries a 1 mm labyrinth relief fading out upward (amplitude modulated by smoothstep(z)). (2) Two-scale R-D in the Nervous System "Seed" spirit: a large-scale pattern modulates the silhouette (gentle bulges) and a small-scale one is a fine texture.

**F. Phyllotaxis (Vogel spiral).**
- How: point n is at angle n·137.508 deg and radius c·√n on a disc, or mapped onto a dome or cylinder.
- Code: OpenSCAD `for` loop placing dimples or bumps (difference small spheres), or Python with points then a union of manifold3d spheres, or a displacement field.
- Printability: dimples (concave) on vertical walls are fine. Bumps on top surfaces are fine. Avoid through-holes on upper horizontal surfaces (bridging).
- Form ideas: (1) a sunflower dimple field on the top face around the brush socket, like a pine-cone or golf-ball luxe. (2) A domed cap whose phyllotactic scales grow in size towards the base, like a pine cone or artichoke. (3) A phyllotactic pattern of 0.6 mm-deep facets as a "hammered metal" finish in silk gold.

**G. Voronoi / Delaunay shells and lattices.**
- How: compute the Voronoi diagram of random (or Lloyd-relaxed) seeds on the surface and thicken the edges (lattice) or carve the cells (perforated shell).
- Code: `scipy.spatial.Voronoi` in 2D (UV-unwrapped cylinder), then shapely offset, then wrap/extrude. Or in 3D, ridges become cylinders unioned in manifold3d.
- Printability: cell openings need **pointed tops**. Stretch the seed distribution vertically (scale z by 2) or post-shape each opening into a gothic arch/teardrop. Ridges must be no more than 45 deg from vertical. Lloyd relaxation makes it calmer.
- Assessment: Voronoi is the archetypal "maker" pattern and least likely to read as luxurious. Use it only as **shallow relief** (0.8 mm grooves, closed back) with relaxed, vertically elongated cells, which looks like crackle-glaze or dried earth.

**H. Space colonization / L-systems / differential growth.**
- How: space colonization grows branches toward attractor points (the Runions algorithm, as used by Hyphae). An L-system uses grammar-based recursive branching. Differential growth uses a polyline or mesh whose edges grow and repel to make ruffled, coral- or lettuce-like edges.
- Code: Python (numpy + scipy cKDTree), output as tubes (manifold3d cylinders plus spheres at the joints).
- Printability: branches must grow **upward** at ≤ 45 deg from vertical. Constrain the growth direction (add a vertical bias vector and clamp the angle). Tubes must be at least 2 mm in diameter. Differential-growth ruffles are fine as *horizontal edge outlines* extruded vertically (a 2D growth curve as the plan shape of a vertical wall).
- Form ideas: (1) *"Root Cradle"*: upward-branching veins (space colonization constrained to the surface) as 0.8 mm relief on a smooth body, which reads as leaf-vein embossing rather than free branches. (2) A 2D differential-growth curve as the *plan outline* of a low tray (the toothpaste/floss bay), extruded 30 mm tall, which looks like a ruffled coral rim but is perfectly printable.

**I. Truchet / quasi-crystal (Penrose) tilings as relief.**
- How: tile a UV-mapped cylinder with Truchet arcs (random rotations give a flowing maze) or Penrose rhombs (via de Bruijn's pentagrid method), then emboss or deboss.
- Code: Python, generating 2D polylines then shapely buffer and wrap. OpenSCAD can handle Truchet easily.
- Printability: relief only, ≤ 1 mm deep, any pattern is fine on vertical walls.
- Luxury reading: Penrose rhombs as 0.4 mm-deep facets with *alternating matte/glossy* (ironing-like) planes look like inlay or marquetry, which is calm and intellectual. Truchet arcs read more playful.

**J. Weaving / basket patterns.**
- How: model sinusoidal over/under ribbons (warp straight, weft = r + A·sin) around a cylinder.
- Code: Python lofted ribbon sweeps, or a displacement field D(theta, z) = A·sign-modulated sin.
- Printability: on a vertical cylinder the over/under bulges of ≤ 1.5 mm are fine. Real open weaves need ribbons at ≤ 45 deg (e.g., a diagonal "rattan/cane" lattice at 45 deg is perfect for FDM).
- Form ideas: a diagonal **cane-weave** (Vienna-straw) band on a two-brush stand, which reads as Scandinavian/mid-century luxury and aligns naturally with the 45 deg rule.

**K. Minimal surfaces via soap-film form-finding.**
- How: fix boundary curves (e.g., the charger-pocket rim and the brush-socket ring) and minimise area (mean-curvature flow / Laplacian smoothing with fixed boundary vertices).
- Code: Python with a trimesh mesh between the boundaries and iterated cotangent-Laplacian smoothing (igl or a numpy implementation) with pinned boundaries, then thicken (offset to 1.6-2 mm).
- Printability: soap films between vertically separated rings are catenoid-like and mostly steep. Check the neck, where a catenoid with a wide ring-spacing ratio can go flat.
- Form ideas: a catenoid "waist" linking the charger plinth to the brush collar, a single smooth tension surface that looks like stretched silk or liquid metal (silk-silver filament).

### Gaps
- Prices and catalogue details for Nervous System reaction-diffusion and Floraform products could not be retrieved (host blocked; search returned only Hyphae).
- No source was found quantifying which generative patterns consumers perceive as "luxurious" vs "busy". The calm-vs-busy ranking above is the researcher's design judgement.

## Q3. FDM-specific aesthetics (vase mode, non-planar, fuzzy skin, layer lines, corrugation, FullControl, AMS, special filaments, print-in-place)

### Takeaway
The most distinctive FDM-native luxury effects achievable on a stock Bambu P2S are (1) dense corrugated/pleated thin walls, (2) intentional layer-line or "G-code art" textures generated directly as toolpaths (FullControl), (3) AMS colour-banding gradients, and (4) silk/marble filaments on smooth twisted forms. Non-planar printing and custom G-code *are* possible on Bambu printers but are not officially supported. They need SD-card or Bambu Connect workflows and careful start/end G-code, so they are flagged as "special".

### Cited Findings
- **FullControl GCode Designer** (Andrew Gleadall, Loughborough University) lets the designer define the print path directly instead of modelling and slicing, enabling "unconstrained" nonplanar print paths. It is not limited to particular structures or hardware. It is open-source (GPL v3), exists in an Excel and a Python version (`pip install fullcontrol`), and FullControl.xyz generates G-code for standard designs on demand. Citation: Gleadall, A. (2021) *Additive Manufacturing* 46, 102109 — [Loughborough repository](https://repository.lboro.ac.uk/articles/journal_contribution/FullControl_GCode_Designer_Open-source_software_for_unconstrained_design_in_additive_manufacturing/15097083); [GitHub](https://github.com/AndyGlx/FullControl-GCode-Designer); [PyPI](https://pypi.org/project/fullcontrol/); [All3DP explainer](https://all3dp.com/2/fullcontrol-gcode-designer-simply-explained/); [Hackaday](https://hackaday.com/2022/10/30/playing-with-the-power-of-full-g-code-control).
- **FullControl on Bambu printers.** Users report success by putting FullControl G-code on an SD card, choosing FullControl's "BambuLabX1" printer setting, and loading filament separately (the G-code does no filament loading). Another user reported prints starting above the bed. Users advise copying start/end G-code from a Bambu Studio export — [Bambu Lab forum](https://forum.bambulab.com/t/anyone-have-success-working-with-fullcontrol-gcode/5726). Anecdotal.
- **Bambu Connect.** After Bambu's firmware/authorisation change, third-party slicers and even hand-written G-code ("AKA Fullcontrol") can be sent via Bambu Connect: generate G-code, then open it in Bambu Connect — [Tom's Hardware](https://www.tomshardware.com/uk/3d-printing/bambu-lab-removes-third-party-app-support-for-p-and-a-series-3d-printers); [Bambu Lab wiki: third-party integration](https://wiki.bambulab.com/en/software/third-party-integration).
- **Non-planar on Bambu.** Standalone tools exist. PancakeSlicer (self-hostable) handles non-planar top layers and lists the P1S as suitable. The Blender add-on sn_non-planar generates G-code for Bambu models including the P1S. A Bambu forum user doubted the print head geometry suits non-planar work. No native OrcaSlicer/Bambu Studio non-planar feature was confirmed — [Tom's Hardware on PancakeSlicer](https://www.tomshardware.com/uk/3d-printing/3d-printing-developer-creates-self-hostable-non-planar-printing-slicer-pancakeslicer-makes-non-planar-3d-printing-accessible-potentially-leading-to-rapid-community-development); [Hackaday, non-planar top surfaces](https://hackaday.com/2026-11-15/printing-smooth-upper-surfaces-with-a-non-planar-slicer/); [sn_non-planar docs](https://superhivemarket.com/products/nonplanar3dprintingsebanumata/docs); [Bambu forum: non-planar](https://forum.bambulab.com/t/non-planar-printing/93890).
- **Fuzzy skin in Bambu Studio** is a Craft/Other parameter that adds random jitter to the outer contour (options for outer walls only, contours plus holes, or all walls). "Point distance" sets jitter spacing. Bambu Studio 2.2.0 added a **Fuzzy Skin painting tool** to apply it only to painted regions — [Bambu wiki: fuzzy skin](https://wiki.bambulab.com/en/software/bambu-studio/parameter/fuzzy-skin); [Bambu Studio 2.2.0 release note](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-2-0). A community manual suggests 0.45-0.6 mm point distance for a 0.4 mm nozzle — [unofficial Bambu Studio manual](https://bambu-studio-manual.pages.dev/docs/prepare/prepare-fuzzy-skin.html).
- **Corrugation for stiffness in vase mode.** Vase mode prints a single wall, and a corrugated profile gives it stiffness, like corrugated roofing — [McNeel forum thread](https://discourse.mcneel.com/t/help-with-designing-a-lamp-in-vase-mode/194304/36). Parametric vase-mode lamps are a large genre on MakerWorld, e.g., a pleated egg pendant with a 1.0 mm wall for a "premium, rigid feel" — [MakerWorld example](https://makerworld.com/en/models/150277).
- **Dirk Vander Kooij (NL)** reprogrammed an industrial robot to print furniture from one continuous thread of recycled plastic (from old refrigerators). The "Endless" chair (2010/2011) deliberately leaves the thick extrusion visible and was acquired by MoMA (Endless Flow Rocking Chair) and the Stedelijk. Early coverage priced it around $1000 — [MoMA](https://www.moma.org/collection/works/160528); [Domus](https://www.domusweb.it/en/news/2010/11/22/endless-chair-by-dirk-van-der-kooij.html); [Dezeen tag](https://www.dezeen.com/tag/dirk-vander-kooij); [Singularity Hub](https://singularityhub.com/2012/04/23/3d-printing-robot-produces-chairs-and-tables-from-recycled-waste).

### Inferences
- **Vase mode / spiralized walls.** These are perfect for a decorative *outer sleeve* (seamless, no Z-seam, silky). A charging stand needs internal partitions and a pocket, so use a **two-part design**: a vase-mode pleated/twisted sleeve (0.6-0.8 mm wall with a 0.4 mm nozzle via a wider extrusion width, or "double-wall" vase) that slides over a normally printed functional core (charger pocket, brush sockets, drain). Note that this conflicts with the 1.2 mm wall rule. The sleeve is non-structural, and corrugation provides the stiffness. Flag this as a deliberate exception, or design the core as the structure.
- **Ribbed / pleated thin walls** (Vander Kooij lineage) at 1.5-2.5 mm rib pitch and 1.5-3 mm depth give a fabric-like, light-catching surface that hides layer lines completely. Combined with a slow twist (technique A), it is the single most "designer FDM" look achievable with no special tooling.
- **G-code art / FullControl.** Toolpaths can make textures impossible in CAD: wavy "nonplanar ripple" perimeters (z oscillating ±0.2 mm within a layer), deliberate over-extrusion beads, "lattice of droplets", and woven-looking zig-zag single walls. For the stand: print the decorative sleeve directly with FullControl Python (e.g., a helical path with sinusoidal radius modulation that phase-shifts each layer, giving a moiré or "knitted" texture). **Flag: special G-code workflow** (SD card / Bambu Connect, manual start/end G-code, no AMS colour changes unless coded). Medium risk on a P2S. Test a small coupon first.
- **Non-planar printing on a P2S.** Possible only via third-party tools (PancakeSlicer, Blender add-on, FullControl). The P2S was not explicitly named in any source found. Head and fan-shroud clearance limits non-planar layers to gentle slopes (roughly ≤ 10-15 deg is typical for stock heads; this figure is not sourced). Best use: a non-planar *top surface* on the stand's crown (no stair-stepping on the domed top). **Flag: special firmware/G-code workflow.**
- **Fuzzy skin as a luxury tool.** Fuzzy skin applied *selectively* (painting tool) to a band or the lower plinth, next to smooth silk areas, gives a "sandblasted stone vs polished" contrast. Full-body fuzzy skin reads cheap and traps grime. It is harder to wipe in a bathroom, so keep it off splash zones.
- **Intentional layer lines.** Raise the layer height to 0.28-0.32 mm on vertical faces only (variable layer height in Bambu Studio) to get deliberate "throwing lines", like wheel-thrown ceramics. On terraced or contour designs (D), layer lines and terraces reinforce each other.
- **AMS colour.** (i) Horizontal colour banding or gradients by layer range (e.g., charcoal to graphite to bone in 3-4 steps) works best on terraced or twisted forms. (ii) Two-tone separation (a matte stone body with a silk-gold *collar* or charger ring) is the classic luxury cue. (iii) Purge waste per colour change is significant, so keep colour changes few (by layer range, not per layer). The amount was not quantified in sources.
- **Special filaments.** Silk PLA (dual-colour silk such as gold/copper) is very effective on smooth twisted or hyperboloid forms. Marble/stone-effect PLA reads luxurious on monolithic blocks or terraces. Matte PLA hides layer lines. Transparent or translucent PETG suits a lit lattice (e.g., a small LED behind a gyroid window), but the charger gives no light, so that would need a separate LED. PETG has better water and heat tolerance than PLA, which is relevant for a bathroom and the warm inductive charger. These properties are general knowledge and not sourced here.
- **Print-in-place / interlocking.** Useful for a flip-up hygiene cap over a brush head (print-in-place hinge, 0.3-0.4 mm clearance) and for a removable drip tray. Interlocking dovetail parts allow a two-colour body without AMS purge (print each part in its own colour, then press-fit). A "mixed media" look (e.g., a silk-gold ring inlaid into a matte stone body) reads more premium than AMS multi-colour on one part.

### Gaps
- P2S-specific behaviour (non-planar clearance, Bambu Connect behaviour on P2S firmware) was not documented in any source found.
- AMS purge volumes and costs per colour change were not sourced.
- No reliable source was found on Studio Lilian van Daal's FDM or layer-line work. Her cited work is SLS polyamide.

## Q4. Which techniques give striking yet calm/luxurious results, and who sells generative objects at premium prices?

### Takeaway
Premium generative design (Nervous System, Grossman, Vander Kooij) shares three traits: **one material and one colour, one dominant algorithmic idea, and a legible process**. For the stand, the strongest candidates are a twisted fluted morph (A+C), a ruled hyperboloid cage (B), a vertically stretched TPMS band inside a monolith (Q1), and terraced strata with an AMS gradient (D). Use reaction-diffusion or phyllotaxis as low relief for texture.

### Cited Findings
- Nervous System Hyphae lamps (space colonization) are SLS nylon and sell for about $300-500 — [Nervous System blog](https://n-e-r-v-o-u-s.com/blog/?p=1701); [SHFT](https://shft.com/product/hyphae-lamp); [Arturbane](https://www.arturbane.com/collections/nervous-system).
- Bathsheba Grossman's algorithmic minimal-surface sculptures (Gyroid, Schwarz surfaces) are metal-printed and hand-finished — [SIGGRAPH archive](https://history.siggraph.org/artwork/bathsheba-grossman-mathematical-sculptures).
- Dirk Vander Kooij's Endless chair is in the MoMA collection and was priced around $1000 early on. Its appeal lies in making the extrusion process visible — [MoMA](https://www.moma.org/collection/works/160528); [Singularity Hub](https://singularityhub.com/2012/04/23/3d-printing-robot-produces-chairs-and-tables-from-recycled-waste); [It's Nice That](https://www.itsnicethat.com/articles/dirk-vander-kooij-endless).

### Inferences
- **Calm-luxury rules for the stand:**
  1. One generative gesture per object (e.g., only a twist, or only a TPMS band), on a smooth, heavy-looking monolithic envelope.
  2. Pattern scale should be either **large** (under 12 lobes or cells across the object) or **micro** (texture under 2 mm). Avoid the middle (5-10 mm holes everywhere), which reads "maker".
  3. Use a matte, single-colour body plus one precious accent (a silk-gold ring at the charger interface or the brush socket).
  4. Use closed, wipeable surfaces where water lands, and keep openwork on dry, vertical zones.
  5. Hide the functional parts (charger cable exit at the rear, rubber feet), so the object reads as sculpture.
- **Ranking for this product** (luxury vs printability vs hygiene):
  1. Twisted fluted morph (A+C): excellent, low risk.
  2. Pleated/corrugated sleeve plus core (FDM-native): excellent, low risk.
  3. Ruled hyperboloid cage (B): striking, medium risk because thin rods are fragile.
  4. Terraced strata with AMS gradient (D): calm and unique, with some purge waste.
  5. Stretched-gyroid band in a monolith (Q1): most "wow", needs a test coupon, hygiene care.
  6. Reaction-diffusion/phyllotaxis relief (E/F): good secondary texture.
  7. Voronoi / L-system / branching: lowest luxury fit.

### Gaps
- No primary source compared buyer perception of generative patterns. The ranking is design judgement.

## Q5. Practical constraints: gyroid overhangs, minimum features, slicing time, cleaning and drainage

### Takeaway
On a 0.4 mm nozzle, plan features at least 1.2 mm wall, ribs or rods at least 2 mm, relief at least 0.4 mm deep, and bridges under about 10 mm. Keep TPMS and lattices away from wet zones, slope every horizontal surface toward drain holes, and decimate generative meshes before slicing.

### Cited Findings
- FFF TPMS wall thickness is nozzle-limited, so cell size is the main design lever — [engrXiv TPMS FFF preprint](https://engrxiv.org/preprint/download/5827/version/7684/9703/8118).
- Very thin sheets at small cell sizes and high porosity fall below printable resolution and give incomplete or fragile structures (metal AM study) — [Springer IJAMT](https://link.springer.com/article/10.1007/s00170-025-15575-y).
- Fuzzy-skin point distance affects vibration and density. Smaller distance gives denser fuzz — [unofficial Bambu Studio manual](https://bambu-studio-manual.pages.dev/docs/prepare/prepare-fuzzy-skin.html); [Bambu forum, point distance](https://forum.bambulab.com/t/fuzzy-skin-point-distance/238206).

### Inferences
- **Overhang verification in code.** For every generated mesh, compute `n_z` of the face normals and flag downward faces with n_z < -0.707 whose patch width exceeds about 3 mm. Also run Bambu Studio's overhang highlighting before printing.
- **Minimum features (0.4 mm nozzle):** walls at least 1.2 mm; free-standing rods or ribs at least 2.0 mm (2.4 mm preferred) for stiffness and cleanliness; relief at least 0.4 mm deep to read visually and at most 1.5 mm to stay wipeable; holes or slots at least 3 mm (or they clog with toothpaste); text or engraving at least 0.6 mm stroke.
- **Slicing and print time.** Marching-cubes TPMS or displacement meshes can reach millions of triangles. Decimate to under 1M (trimesh `simplify_quadric_decimation`) and keep geometry under 0.05 mm error. Fine textures greatly increase perimeter path count, so expect longer prints. No figure was sourced.
- **Bathroom design rules:**
  1. Brush sockets need open bottoms or slots, plus a 3-5 deg sloped floor to a drain hole so the brush tip does not sit in water.
  2. The charger pocket should be sealed from the brush sockets, which only sit *on top* of the charger. Add a 1 mm drip lip around the charger top.
  3. Toothpaste bay (cap-down) needs a cone or sloped floor and a drain slot.
  4. Avoid concave cusps under 2 mm radius, use fillets of at least 2 mm in internal corners, and keep through-lattices out of splash zones.
  5. Use PETG or PLA with a clear coat. PETG is better near the warm charger and water (general knowledge, unsourced).
  6. Add felt or silicone feet recesses.

### Gaps
- No sourced figures for slicing time vs triangle count, or for PLA/PETG hydrolysis and warmth tolerance in bathroom/charger use.
- No source found on dirt accumulation in printed lattices. The hygiene rules are engineering judgement.
