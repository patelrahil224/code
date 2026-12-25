# FLUX XL research 4 — large format (up to 1 m): joining, hanging, new rules, precedents

## Joining tiles so they read as one piece
- Pins + matching holes align parts and add strength; glue optional on top; pin/hole joints need accurate
  small diameters and enough wall around them; shrinkage can throw off pins, so test-print a fit piece
  ([Digikey Maker.io: splitting and joining large prints](https://www.digikey.com/en/maker/blogs/2024/how-to-split-and-join-large-3d-prints);
  [Hubs forum](https://hubs.com/talk/t/big-builds-small-build-envelope-how-do-you-do-it/807)).
- A commercial modular wall-tile system joins tiles with **bowtie connectors from the back** so nothing shows from the
  front, and ships a calibration part for the connector fit ([MakerWorld: Tessera modular wall tiles](https://makerworld.com/en/models/3058696-tessera-modular-parametric-wall-tiles)).
- Large reliefs are glued with CA; test glue on scrap (activator can cloud silk PLA)
  ([MakerWorld: Hexa Waves](https://makerworld.com/models/2438215); [CGTrader modular relief](https://www.cgtrader.com/3d-print-models/house/decor/the-great-wave-off-kanagawa-wall-art-relief)).

**Chosen system (lib/wallart.scad, XL section):**
1. Tiles ≤ 250 mm, printed face up, butted with sharp front edges (elephant foot is on the hidden back).
2. **Edge dowels**: horizontal **teardrop** holes Ø4.4 (apex up, so the hole prints without support at the 45° rule)
   at mid-thickness, 10.6 mm deep into each tile; printed Ø4.0 × 20 mm pins, glued → alignment and a flush face.
3. **Bowtie keys** in 3 mm back pockets across every seam (pocket ≤ 10 mm wide = declared bridge), glued → tension.
4. Seams placed in grooves / along the design's own edges where possible; one design cuts tiles along its cell gaps (jigsaw).

## Hanging weight
6 mm plugs: ratings range from 4 kg (plasterboard) to 60 kg (masonry) per product
([Screwfix Corefix](https://www.screwfix.com/p/corefix-one-medium-duty-universal-wall-plugs-6mm-x-36mm-8-pack/193tw);
[B&Q Diall](https://www.diy.ie/departments/diall-nylon-steel-universal-plug-pack-of-10/1584969_BQ.prd);
[Fischer](https://www.diy.com/departments/fischer-nylon-solid-wall-plug-pack-of-30/1639037_BQ.prd);
[Plasplugs 4 mm screw + 6.5 mm plug: 60 kg / 20 kg plasterboard](https://www.diy.com/departments/plasplugs-all-in-one-pz-grey-multi-purpose-screw-wall-plug-dia-6-5-mm-l-34-5mm-pack-of-10/5010047002405_BQ.prd)).
**Chosen:** ≤ 1.5 kg estimated printed mass per screw (shell + 12 % infill model), ≥ 2.6× below the weakest
plasterboard rating found (4 kg); and even if printed fully solid, ≤ 4 kg per screw (= that weakest rating). Use the plasterboard rating of your plug.

## New generative rules
- **Schroeder diffusers**: QRD wells s_n = n² mod N (N prime), depth h_n = s_n·λ₀/(2N); primitive-root
  diffusers s_n = gⁿ mod p; 2D by combining two sequences; highest diffused frequency ≈ c / (2·well width)
  ([Wikipedia: Diffusion (acoustics)](https://en.wikipedia.org/wiki/Diffusion_(acoustics));
  [CCRMA QRD notes](https://ccrma.stanford.edu/%7Ekglee/pubs/2dmesh_QRD_rev1/node2.html); [arXiv 2111.01900](https://arxiv.org/pdf/2111.01900)).
  With ≤ 25 mm depth the piece diffuses only high frequencies (deepest well ≈ λ/4 → ≥ 3.4 kHz): stated honestly.
- **Hankin "polygons in contact"**: rays from tile-edge midpoints at a contact angle θ turn a tiling into an Islamic star
  pattern; an octagon-square grid gives 8-fold stars ([Kaplan 2005](https://cs.uwaterloo.ca/~csk/publications/Papers/kaplan_2005.pdf);
  [Bridges 2008](https://archive.bridgesmathart.org/2008/bridges2008-21.html); [Wikipedia: Girih](https://en.wikipedia.org/wiki/Girih)).
  Traditional geometric patterns: public domain.
- **Chladni figures**: nodal lines cos(nπx/L)cos(mπy/L) − cos(mπx/L)cos(nπy/L) = 0
  ([Paul Bourke](https://paulbourke.net/geometry/chladni/); [LibreTexts](https://phys.libretexts.org/Bookshelves/Waves_and_Acoustics/The_Physics_of_Waves_(Goergi)/11%3A_Two_and_Three_Dimensions/11.03%3A_Chladni_Plates)).
- Diffusion-limited aggregation (frost/coral growth), Voronoi cells, shape interpolation (superellipse exponent),
  shading-from-normals (each facet's slope sets its brightness under a fixed light), logarithmic spiral waves,
  daylight-length data (astronomical formula), spline ribbons.

## Precedents (methods, not looks)
- **Erwin Hauer**: walls from a single repeated module read as one continuous surface — the core idea for tiling
  ([SIGGRAPH archive](https://history.siggraph.org/?p=17328); [Knoll](https://www.knoll.com/designer/Erwin-Hauer)).
- **Ben Nicholson's white reliefs (1930s)**: white exaggerates light and shadow; subtle relief carries the image
  ([Tate](https://www.tate.org.uk/art/artworks/nicholson-1935-white-relief-t00049)). Avoid: his circle-and-rectangle compositions.
- Avoid: Joy Division / "Unknown Pleasures" stacked waveforms; Hokusai waves; Frank Stella protractor arcs; any brand.
