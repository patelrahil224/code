# Standard Quartz Wall-Clock Movements and Bambu Lab 3D-Printing DFM: Engineering Reference for Parametric (OpenSCAD) Clock Bodies

Research note on method: web search only. Direct page fetches to us.store.bambulab.com, klockit.com and clockshop.com.au were blocked by this session's network policy, so all figures below come from search-result extracts of those pages and of Amazon, MakerWorld, Walmart, Wish, Norkro, Perrin, Clockworks, Esslinger, Bearwood and DFM guide pages. Amazon/marketplace listings are seller claims and often contradict themselves. Where sources conflict, a range and a recommended safe CAD value are given in the Inferences.

## Q1. Bambu Lab Clock Components Kit 011 (MH011): what are its dimensions and contents?

### Takeaway
Bambu's kit is one AA-powered quartz movement with a hex nut, a rubber flat washer, a metal flat washer and three metal hands (battery not included). Bambu publishes almost no mechanical dimensions. Community measurements put the hand bores at about 5.1–5.15 mm (hour), 3.2 mm (minute) and 1.0 mm (second). Its spindle is reportedly longer than common Amazon 12888 units, and its hand bores differ, so hands are not interchangeable between the two.

### Cited Findings
- Kit contents: "Electronic Clock Mechanism (Battery excluded) x 1", "Metal Clock Hands (Optional to assemble) x 3", one rubber flat washer and one metal flat washer ("for use with other clock designs"), plus a hex socket nut. — [Bambu Lab store NZ](https://store.bambulab.com/en-nz/products/clock-components-kit-011); [Bambu Lab store AU](https://au.store.bambulab.com/products/clock-components-kit-011); [Bambu Lab US store](https://us.store.bambulab.com/products/clock-components-kit-011)
- Power: "AA Battery * 1". Packaging 100×70×40 mm, 60 g, black. Batteries are not included. — [Bambu Lab store NZ](https://store.bambulab.com/en-nz/products/clock-components-kit-011); [Bambu Lab US store](https://us.store.bambulab.com/products/clock-components-kit-011?id=631452899559944194)
- 3D-printed parts are not included. — [Bambu Lab store AU](https://au.store.bambulab.com/products/clock-components-kit-011)
- Community measurement of Kit 011 hand bores: second hand about 1.0 mm, minute hand about 3.2 mm, hour hand about 5.15 mm. Kit hands are about 95 mm (second and minute) and 70 mm (hour) in that designer's "large" set. — [MakerWorld: Clock Hands for 170 and 245 mm faces (cP3D)](https://makerworld.com/en/models/852173-clock-hands-for-170-and-245-mm-clock-faces)
- A second designer measured the Kit 011 hour and minute bores at about 5.1 mm and 3.2 mm. They note "the spindle length is longer on the 011 kit vs the Amazon unit", so third-party movements are not interchangeable with Kit 011 hands. — [MakerWorld: Custom Hands for Golden Spiral Clock](https://makerworld.com/en/models/558267-custom-hands-for-golden-spiral-clock?from=search)
- Third-party "MH011-style" movements have different axle dimensions, so many MakerWorld hands are loose or do not fit them. One model page gives about 34 mm from the rear bump of the movement to the front tip of the rotating shaft. — [MakerWorld search summary: wall clock 2905606](https://makerworld.com/en/models/2905606-wall-clock); [MakerWorld: Offset clock Kit 011](https://makerworld.com/de/models/1084642-offset-clock-kit-011)
- One Kit-011 design (Citrus clock) states that its assembled dial is 5 mm thick at the shaft and that the kit thread needs to be at least 6 mm long. — [Thangs: Citrus clock](https://thangs.com/designer/gazzaladra/3d-model/Citrus%20clock-1133672)
- Kit-011 printed hands are typically a press fit. Designers advise tuning elephant-foot and X-Y hole compensation if they don't fit, and warn that "variations in the dimensions of the clock mechanism may occur". — [MakerWorld: Clock Hands (cP3D)](https://makerworld.com/en/models/852173-clock-hands-for-170-and-245-mm-clock-faces); [MakerWorld: Scandi clock Kit 011](https://makerworld.com/en/models/407199-clock-scandi-style-v1-bambu-components-kit-011)
- A separate MakerWorld model built for a generic movement (not Bambu) specifies a 13 mm shaft and a 56 × 56 × 16 mm body. — [MakerWorld search summary](https://makerworld.com/models/1858483)

### Inferences
- Treat Kit 011 as a separate "movement profile" in CAD: `hour_bore=5.15`, `minute_bore=3.2` (flats likely, see Q2), `second_bore=1.0`, plus a longer spindle than an Amazon 17 mm unit.
- The 34 mm rear-to-shaft-tip figure is consistent with a body about 16 mm deep plus a shaft of about 18 mm. That is an estimate, not a confirmed spec.
- Kit 011 ships with a rubber and a metal washer, so a 3–5 mm hub thickness is the zone in which community designs work. Use 3.0 mm at the hub as the default, which leaves thread for washer and nut. 5 mm is the proven upper bound from the Citrus clock.

### Gaps
- No official Bambu figures were found for the movement body outline (W×H×D), shaft total length, thread length, thread diameter, maximum dial thickness, hanger geometry or anti-rotation pin. The store pages could not be fetched directly. Recommend measuring a physical kit with calipers and overriding the defaults.
- A component list on one listing mentions an "AAA Battery Spring Contact Plate" and N20 motors, which conflicts with the AA spec. It is probably a listing error or a different product.

## Q2. Common Amazon quartz sweep movements (12888-type, 56×56×16 mm): what are their shaft, thread, dial, bore and hardware specs?

### Takeaway
The de facto Amazon "silent sweep" movement is the Youngtown/Takane-style 12888. It has a body of about 56×56×16 mm and a threaded bushing of about 7.7–8 mm diameter (5/16" class), and is sold with total shaft lengths from about 13.5 to 28 mm. Thread length scales with shaft length, and the usable dial thickness is roughly thread length minus 2–4 mm. Hand bores are about 5.0–5.5 mm for the hour hand (round), about 3.15–3.55 mm for the minute hand (oblong with two flats on "I-shaft" types) and about 1 mm for the second-hand pin.

### Cited Findings
**Body and thread diameter**
- A 12888st listing gives a 56×56×16 mm body, a hex nut and a 7.7 mm thread diameter, with a 22 mm shaft and 15 mm thread. — [Wish: Youngtown 12888st 22 mm](https://www.wish.com/product/22mm-shaft-quiet-sweep-quartz-clock-movement-parts-youngtown-12888st-diy-wall-timepiece-mechanism-horologe-repair-accessories-5ab76a6f67d25c5f94e5ac4e)
- Other listings give an "8 mm" thread. A TruMotion unit specifies an "M8 (8mm diameter) threaded spindle" with a nut, metal washer and rubber washer. — [Amazon B0H9XCR2SN](https://www.amazon.com/Movement-Mechanism%EF%BC%8CMultiple-compatible-complete-accessories/dp/B0H9XCR2SN); [Rapid Online: TruMotion](https://www.rapidonline.com/trumotion-quartz-clock-movement-85-1430)
- US suppliers give the threaded post as 5/16" (7.94 mm). — [Clockworks high-torque](https://www.clockworks.com/clock-movement/high-torque-quartz-clock-movements.html); [Esslinger](https://blog.esslinger.com/compare-clock-movements/); [Klockit Q-80](https://www.klockit.com/quartex-q-80-quartz-clock-movement.html)
- Rockler's mini movement body is 2-3/16" × 2-3/16" (55.6 mm), consistent with the 56 mm figure. — [Rockler](https://www.rockler.com/mini-quartz-movements-choose-face-thickness)

**Shaft length, thread length and panel thickness, by listing**
| Total shaft | Thread length | Rated panel/dial thickness | Source |
|---|---|---|---|
| 13.5 mm (0.53") | 6 mm (0.24") | — | [Amazon B00U8YBGOW](https://www.amazon.com/Youngtown-12888-Movement-Repair-Replacement/dp/B00U8YBGOW) |
| 13 mm | — | 2–3 mm | [Plastiquealaloupe listing](https://plastiquealaloupe.fondationtaraocean.org/products/quartz-clock-movement-replacement-silent-quartz-clock-moveme/213693634/) |
| 14 mm (9/16") | — | 1–3 mm | [Amazon B0H6JJC6H9](https://www.amazon.com/Silent-Mechanism-Replacement-Movement-Standard/dp/B0H6JJC6H9) |
| 14.5 mm | 7 mm | — | [Amazon B0F4XTPTVY](https://www.amazon.com/Movement-Replacement-Battery-Operated-Suitable/dp/B0F4XTPTVY) |
| 16 mm | — | 4–6 mm | [Walmart 2017069578](https://www.walmart.com/ip/2017069578) |
| 17 mm (11/16") | 9–9.5 mm (3/8") | — | [Amazon MovFlax B0GR4VGVD1](https://us.amazon.com/MovFlax-Movement-Non-Ticking-Battery-Operated/dp/B0GR4VGVD1); [Michaels](https://www.michaels.com/product/youngtown-12888-quartz-clock-movement-sweep-silent-17mm-shaft-95mm-thread-diy-replacement-451659667504939008) |
| 18.4 mm | — | up to about 4 mm | [Amazon B0GRVC3VHN](https://www.amazon.com/12888SMO-Movement-Mechanism-Thickness-Replacement/dp/B0GRVC3VHN) |
| 19 mm (3/4") | 11 mm (7/16") | — | [Amazon B08RD4R952](https://www.amazon.com/Youngtown-Silent-Movement-Mechanism-Length/dp/B08RD4R952) |
| 20 mm (51/64") | 12 mm | 4–8 mm | [Amazon B07XQCX89C](https://www.amazon.com/Youngtown-Movement-Mechanism-Silent-Replacement/dp/B07XQCX89C) |
| 20 mm | — | 7–8 mm | [Walmart 6899105987](https://www.walmart.com/ip/6899105987) |
| 22 mm | 15 mm | — | [Wish 12888st](https://www.wish.com/product/22mm-shaft-quiet-sweep-quartz-clock-movement-parts-youngtown-12888st-diy-wall-timepiece-mechanism-horologe-repair-accessories-5ab76a6f67d25c5f94e5ac4e) |
| 23 mm | 15 mm | — | [Amazon B0GR4WJHNW](https://www.amazon.com/Quartz-Silent-Mechanism-replacement-Length/dp/B0GR4WJHNW) |
| 28 mm | 15.4 mm | — | [Amazon B0HJQXM155](https://www.amazon.com/Movement-Replacement-Included-Thickness-Operated/dp/B0HJQXM155) |
| M8, 9.5 mm thread | 9.5 mm | about 8 mm max (maker's statement) | [Rapid Online TruMotion](https://www.rapidonline.com/trumotion-quartz-clock-movement-85-1430) |
| High torque | 11.7 mm | 4–8 mm | [Amazon Hicarer B07S595L31](https://www.amazon.com/Torque-Quartz-Movement-Replacement-Mechanism/dp/B07S595L31) |

- Rule of thumb from a seller: the panel should be at least 1 mm thinner than the thread, and 1.5–2 mm thinner is best. — [Coolbe](https://www.coolbe.co.nl/en/products/63774c6d5c9e440197b4d6e8)
- Klockit defines "maximum dial thickness" as the thickness of the material the shaft passes through. Its listed maxima already allow an extra 1/8" (3.2 mm) for mounting hardware (washer + nut), and it advises allowing 1/8" for a cap nut or sweep second hand. Overall shaft length is measured from the shaft tip to the movement case. — [Klockit movements](https://www.klockit.com/movements); [Klockit Q-80 catalog PDF](https://www.klockit.com/media/documents/Klockit-Catalog(Q-80).pdf)
- Klockit Q-80 pairings of max dial thickness to total hand-shaft length: 1/16"→7/16"; 1/8"→9/16"; 3/16"→5/8"; 1/4"→11/16"; 3/8"→7/8"; 7/16"→7/8"; 11/16"→1-1/8". In metric: 1.6→11.1; 3.2→14.3; 4.8→15.9; 6.4→17.5; 9.5→22.2; 11.1→22.2; 17.5→28.6 mm. — [Klockit Q-80 catalog](https://www.klockit.com/media/documents/Klockit-Catalog(Q-80).pdf); [Amazon Quartex Q-80 3/16"](https://www.amazon.com/Quartex-Quartz-Movement-Maximum-Thickness/dp/B005LH69YS); [Amazon Q-80 1/4"](https://www.amazon.com/Quartex-Quartz-Movement-Maximum-Thickness/dp/B005LH6DSU); [Amazon Q-80 3/8"](https://www.amazon.com/Quartex-Quartz-Movement-Maximum-Thickness/dp/B005LH6J84); [Amazon Q-80 11/16"](https://www.amazon.com/Quartex-Quartz-Movement-Maximum-Thickness/dp/B005LI5J0C)
- Quartex listing note: hardware adds 1.6 mm (1/16"), so total threaded bushing is 4.8 mm for a 3/16" model. — [Amazon Quartex Q-80](https://www.amazon.com/Quartex-Quartz-Movement-Maximum-Thickness/dp/B005LH69YS)

**Hand bores**
- One hand supplier gives a minute bore of 3.55 mm (0.140") and an hour bore of 5.0 mm (0.197"). Another movement lists the hour bore at 5.0 mm (13/64") and the minute bore at 3.15 mm (1/8"). A collet/press-fit sweep movement lists 3.5 mm minute and 5.5 mm hour. — [Clockparts hands](https://www.clockparts.com/clock-hands/); [Timesavers spade hands](https://timesavers.com/i-24050921-black-spade-quartz-push-on-hands-1-7-8-minute-hand.html); [Clockshop AU](https://clockshop.com.au/press-fit-sweep-clock-movement-assorted-shaft-leng)
- On American "I-shaft" movements, the minute-hand hole is "oblong with two flat sides" and the hour-hand hole is round. The German I-shaft has the same minute hole, but its hour hole is 0.004" (0.1 mm) smaller. — [Clockparts FAQ / hands](https://www.clockparts.com/clock-hands/); [Clockparts Q&A](https://www.clockparts.com/?p=45902)
- Suppliers warn that hand shaft diameters vary significantly between movements, so original hands may not fit replacements. — [Walmart 586248137](https://www.walmart.com/ip/586248137)

**Hardware and hanger**
- Typical kit: hex nut, metal washer, rubber washer. Some movements have a built-in hanger rated to 4 lb (1.8 kg) (Quartex push-on). — [Rapid Online TruMotion](https://www.rapidonline.com/trumotion-quartz-clock-movement-85-1430); [Klockit Quartex push-on](https://www.klockit.com/quartexr-push-on-quartz-clock-movement-threaded.html); [eBay 12888 with hook](https://www.ebay.com/itm/137632259652)

### Inferences
- **Recommended CAD defaults for an Amazon 12888 profile:**
  - Body pocket: 56 × 56 nominal, so model the pocket at 57.0 × 57.0 mm (+0.5 mm/side) with depth ≥ 17 mm or an open back. The pocket can be shallower if the movement protrudes behind the clock; a ≥ 16 mm standoff from the wall is needed either way.
  - Shaft clearance hole in the dial: thread is 7.7–8.0 mm, so use 8.6 mm (8.4 mm minimum).
  - Hub thickness, meaning the dial material clamped between movement and washer/nut: use 3.0 mm as the default and expose it as a parameter. This works for the 17 mm / 9.5 mm-thread shaft (thread − 3 mm hardware ≈ 6 mm max) and for Kit 011. Thicker artistic dials should be counter-bored from the back down to 3 mm around the shaft in a boss of about 60 mm diameter, so the visible face can be any thickness.
  - Front clearance: hands stack about 6–9 mm above the nut face, typical for 17–20 mm shafts. Do not put relief features taller than about 2 mm within the hand-sweep radius unless the hand stack is raised.
- **Recommended hand-bore defaults for printed hands:** hour 5.15 mm nominal (5.0–5.5 range); minute 3.2 mm with two flats about 2.5–2.7 mm apart (3.15–3.55 range). The flat spacing is not sourced, so measure it. Second hand: buy metal, or a 1.0 mm pin bore. Printed bores should be parametric and printed with a calibration test, since bore sizes vary ±0.3 mm across brands.
- Thread diameter conflicts between 7.7 mm (Wish), M8 (TruMotion) and 5/16" = 7.94 mm (US suppliers). All fit an 8.4–8.6 mm hole and a standard M8-sized hex nut (13 mm across flats for M8), but the actual nut supplied is a fine clock thread, not ISO M8. Recess any nut pocket to 14 mm across flats only if hiding the nut.

### Gaps
- No source found for anti-rotation (locating) pin presence, diameter or offset on 12888-type movements. The commonly seen small peg near the shaft is unverified. Recommendation: do not rely on a pin. Use the rubber washer and nut torque, and optionally add a parametric through-hole or slot (about 2 mm diameter) that can be enabled after measuring.
- The exact thread pitch (often quoted as 5/16"-32 or a 0.75 mm fine pitch) was not confirmed.
- The flat-to-flat dimension of the minute bore and the second-hand pin diameter on Amazon movements were not sourced (1.0 mm comes from Kit 011 only).
- Nut size across flats and thickness were not sourced.

## Q3. What hand lengths, weights and dial diameters suit standard and high-torque movements?

### Takeaway
Standard mini movements are sold with minute hands of about 2" (51 mm). Suppliers indicate they handle up to about 5" (127 mm) minute hands. Beyond that, use a high-torque movement, rated by various suppliers for 12" (305 mm) up to 17.5–18" (445–457 mm) minute hands. Bambu Kit 011 hands are about 95 mm (minute) and 70 mm (hour). No supplier publishes a torque figure (N·cm) or a maximum hand mass.

### Cited Findings
- Hobby Lobby's mini movements (1/4" and 3/8" dial) list a 2" minute hand. — [Hobby Lobby 3/8"](https://hobbylobby.com/Crafts-Hobbies/Wood-Crafting/Clock-Making/3-8"-Mini-Quartz-Clock-Movement/p/26203); [Hobby Lobby 1/4"](https://hobbylobby.com/Crafts-Hobbies/Wood-Crafting/Clock-Making/1-4"-Mini-Quartz-Clock-Movement/p/26202)
- Bearwood: standard mini movements are for hands under about 5" (measured by the minute hand). — [Bearwood](https://bearwood.com/test-quartz-clock-movements.html)
- TruMotion M8 standard movement is supplied with a 51 mm minute hand. — [Rapid Online](https://www.rapidonline.com/trumotion-quartz-clock-movement-85-1430)
- High-torque ratings: Perrin 3/8" high-torque mini drives minute hands up to 304.8 mm (12"). Clock Parts high-torque movements go up to an 18" minute hand. Klockit/Esslinger/Norkro high-torque models are rated up to 17.5". Klockit's high-torque model covers 8" to 17.5" hands. — [Perrin](https://perrinwatchparts.com/products/high-torque-step-seconds-mini-movement-3-8); [Clockparts FAQ](https://www.clockparts.com/faq); [Esslinger](https://blog.esslinger.com/compare-clock-movements/); [Norkro](https://norkro.com/products/long-hand-shaft-high-torque-mini-quartz-clock-movement); [Klockit high torque](https://www.klockit.com/high-torque-quartz-clock-movement-3-16-maximum-dial-thickness-bundle.html)
- Norkro does not recommend a second hand with hands over 8" on high-torque movements. — [Norkro](https://norkro.com/products/long-hand-shaft-high-torque-mini-quartz-clock-movement)
- Amazon high-torque kits advertise 12" spade hands (Hicarer, 10–450 mm range claim), 13.78" (350 mm; TIKROUND) and 17.75" minute hands (WYZBEN). — [Amazon Hicarer](https://www.amazon.com/Torque-Quartz-Movement-Replacement-Mechanism/dp/B07S595L31); [Amazon TIKROUND](https://www.amazon.com/Youngtown-Torque-Quartz-Movement-Replacement/dp/B07L8TW4T7); [Amazon WYZBEN](https://www.amazon.com/WYZBEN-Large-Hands-Torque-Movement/dp/B09JTZ21XG)
- Klockit: minute hands can be trimmed by up to 1/4", measured from the centre of the mounting hole to the tip. — [Klockit Q-80 catalog](https://www.klockit.com/media/documents/Klockit-Catalog(Q-80).pdf)
- Bambu Kit 011 hands are about 95 mm (minute/second) and 70 mm (hour). MakerWorld hand sets target 170 mm and 245 mm dials. — [MakerWorld cP3D hands](https://makerworld.com/en/models/852173-clock-hands-for-170-and-245-mm-clock-faces)

### Inferences
- **Safe design envelope for standard sweep movements (Amazon 12888 / Kit 011):** printed minute hand ≤ 110–120 mm from the bore centre, and as light as possible (target ≤ 3 g in PLA: 0.8–1.2 mm thick, hollowed or skeletonized, with a counterweight tail). Printed hour hand ≤ 0.7 × the minute length. Use the supplied metal second hand, or omit it on bespoke designs, because a heavy printed second hand is the most common stall cause on sweep movements. This is an inference from the 5" (127 mm) Bearwood guidance and the 95 mm Bambu hands; no published mass limit exists.
- **Dial diameter:** with ~95–120 mm minute hands, the readable "hand-tip radius" is about 100–125 mm, so dial or chapter-ring diameters of 200–260 mm suit stock hands. That matches the 170/245 mm MakerWorld dials and the 256 mm bed. Larger wall pieces (300–600 mm) remain possible as sculptural bodies or segmented rings, but the hands must stay short (the marks sit inward) or a high-torque movement must be used.
- If a design calls for minute hands > 130 mm, specify a high-torque movement (same 5/16" thread family). The CAD should expose `movement_profile = "12888" | "bambu011" | "hightorque"`.

### Gaps
- No published torque (N·cm) or maximum hand mass for any standard or high-torque movement was found. Hand-mass limits above are engineering estimates.
- Whether the Bambu Kit 011 movement is high-torque was not determined.

## Q4. What constraints do Bambu Lab printers impose (build volume, AMS colours, tolerances, walls, overhangs, bridging, segmentation, hangers, heat)?

### Takeaway
Design for a 256 × 256 mm single-piece footprint (X1C/P1S/P1P/A1) with about 5 mm margin. Use 180 mm for A1 mini, and H2D gives 325 × 320 mm single-nozzle. Larger dials must be split into keyed segments. Use 0.1–0.2 mm clearance for tight/press fits on Bambu machines (0.2–0.3 mm for loose/sliding), walls ≥ 1.2 mm structural (0.8 mm absolute minimum), overhangs ≤ 45°, and bridges ≤ about 10 mm as a design target.

### Cited Findings
**Build volumes**
- A1 mini: 180 × 180 × 180 mm. — [Bambu Lab A1 mini tech specs](https://bambulab.com/hu/a1-mini/tech-specs); [B&H](https://www.bhphotovideo.com/c/product/1940046-REG/bambu_lab_pf002_m_sa005_us_a1_mini_combo_3d.html)
- A1: 256 × 256 × 256 mm. — [All3DP A1 vs A1 mini](https://all3dp.com/2/bambu-lab-a1-vs-a1-mini-differences/); [Polymaker wiki](https://wiki.polymaker.com/the-basics/3d-printers/popular-printers/bambu-lab)
- P1S and X1 Carbon: 256 × 256 × 256 mm. — [Bambu Lab P1 page](https://bambulab.com/en-gb/p1); [All3DP P1S vs X1C](https://all3dp.com/2/bambu-lab-p1s-vs-x1-carbon-differences/)
- H2D: 325 × 320 × 325 mm single-nozzle; 300 × 320 × 325 mm when both nozzles are used; 350 × 320 × 325 mm combined total (one source gives 320 mm height). — [3D Printing Industry](https://3dprintingindustry.com/news/bambu-labs-new-h2d-3d-printer-technical-specifications-and-pricing-237763/); [Bambureviews H2D](https://bambureviews.com/posts/bambu-lab-h2d-dimensions-and-specs/)
- AMS 2 Pro is a four-spool unit. H2D with AMS units is quoted at up to 16 colours (one source says 25 counting extra external/HT spools). — [B&H H2D combo](https://www.bhphotovideo.com/c/product/1946341-REG/bambu_lab_pf003_d_sa007_us_h2d_ams_combo_us.html); [Tom's Hardware H2D review](https://www.tomshardware.com/3d-printing/bambu-lab-h2d-review)

**Tolerances**
- On a Bambu H2D Pro, a university fab lab gives 0–0.05 mm for press-fit parts. Ultimaker printers need about 0.2 mm, which indicates Bambu machines need less clearance. — [UAL CCI fab lab wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance)
- A Bambu A1 mini guide suggests a tight-but-removable hole offset of about +0.10–0.15 mm. Interference is a negative offset of about 0.025–0.05 mm. — [MakerWorld Tolerance & Fit Test](https://makerworld.com/en/models/2820462-tolerance-fit-test)
- 0.2–0.3 mm design clearance is sufficient for secure PLA/PETG fits. +0.10–0.20 mm suits a retained removable fit. All sources recommend printing a fit test first. — [Sovol tolerances guide](https://www.sovol3d.com/blogs/news/fdm-3d-printing-tolerances-clearances-how-to-design-parts-that-fit); [Snapmaker tolerances](https://blog.snapmaker.com/blog/3d-printing-tolerances/); [Make: press-fit tips](https://makezine.com/article/digital-fabrication/3d-printing-workshop/tips-3d-printing-press-fit-parts/)

**Walls, overhangs, bridging**
- 0.8 mm (two perimeters at 0.4 mm nozzle) is the absolute minimum, for non-structural features. 1.2 mm (three perimeters) is recommended for structural walls. Use 1.2–2 mm+ for walls that take load or screws. — [Layer X FDM design rules](https://layerx3d.in/blog/fdm-design-rules-wall-thickness-overhangs-bridging-tolerances); [Forerunner3D](https://forerunner3d.com/fdm-part-design-guide/)
- Overhangs up to about 45° from vertical print without support. One table gives about 55° for PLA, 50° for PETG and 45° for ABS. — [Printpal design guide](https://printpal.io/docs/3d-printing-design-guide); [Apexion wall thickness guide](https://apexionstudio.com/en/wall-thickness)
- Bridging: treat about 10 mm as a design target. PLA can reach about 30 mm, so print a bridge test before relying on longer spans. — [Layer X](https://layerx3d.in/blog/fdm-design-rules-wall-thickness-overhangs-bridging-tolerances); [Apexion](https://apexionstudio.com/en/wall-thickness)

### Inferences
- **Footprint parameters:** `bed_xy = 256` (default), `bed_xy_mini = 180`, `bed_h2d = [325,320]`. A single-piece round dial should be ≤ 250 mm diameter on 256 mm beds, leaving room for brim and purge/prime clearance. Prefer ≤ 240 mm on the A1 with AMS lite, a cautious choice since the prime/wipe areas reduce usable space. Larger bodies need splitting into 2–4 keyed segments (dovetail or pin-and-socket keys, 0.15 mm clearance, glued). Alternatively, use a frame-and-insert architecture: a central hub/dial ≤ 250 mm plus separately printed ring segments or radial elements that plug into it.
- **Flat multicolour dials:** print face-down on a textured or smooth PEI plate. Put colour inlays (markers, numerals, graphics) in the first 2–3 layers (0.2–0.6 mm) as separate bodies or a separate STL/3MF part per colour, so AMS swaps occur only in those few layers. This gives crisp, flush, multi-colour faces with minimal purge waste. Alternatively, use filament-change-at-layer (manual pause) for 2-colour designs on printers without AMS. These are standard Bambu Studio workflow practices but are not cited above.
- **Fit defaults for Bambu machines:** press-fit pins/keys 0.10 mm clearance per side; sliding/removable fits 0.20 mm; hand bores printed at nominal with an X-Y hole-compensation test. Expose `fit_clearance` as a global parameter.
- **Walls:** structural shells/rims ≥ 1.6–2.0 mm (4–5 perimeters); decorative fins ≥ 0.8 mm (1.2 preferred). The hub boss around the movement should be ≥ 3 mm thick, which is also the clamp thickness, with ≥ 2 mm walls around the pocket.
- **Overhangs:** keep sculptural relief at ≤ 45° from vertical, as cut by the print orientation (face-down). Use chamfers rather than fillets on downward-facing edges. Bridges over the movement pocket are not needed if the pocket opens to the back.
- **Keyhole hanger (not sourced; engineering suggestion):** for a #8 / 4 mm wood screw, use a head clearance circle of 9–10 mm diameter and a slot 4.5–5 mm wide × 10–12 mm long upward. Pocket depth should be ≥ 6 mm behind the back face, with a 2 mm undercut ledge (≥ 2 mm material) for the head to bear on. Orient the slot so the ledge prints as a ≤ 45° chamfered roof, or as a short ≤ 10 mm bridge. Place the keyhole at (or 5–10 mm above) the centre of mass, typically just above the movement pocket. Alternatively, rely on the movement's built-in hanger for light (< 1.8 kg) bodies. Note that 12888 movements often include a hook, and the Quartex push-on hanger is rated to 4 lb.
- **Heat:** PLA softens around 55–60 °C, so recommend PETG or ASA for clocks near sunny windows, which relates to heat creep and warpage of large thin dials. This is general material knowledge, not sourced in this research.

### Gaps
- No sourced specs were found for keyhole hanger geometry or for PLA heat sag in wall-clock use.
- AMS lite colour count (4 per unit) and maximum AMS chaining (up to 4 AMS = 16 colours on X1/P1) were not confirmed by the sources retrieved here.
- The P1P build volume (believed to be 256³) was not explicitly confirmed in the results.
- Bambu's official wiki pages on tolerances and printer specs could not be fetched due to network restrictions (bambulab.com store subdomains, klockit.com and clockshop.com.au were blocked).
