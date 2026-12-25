# Design briefs: MAGSTAND

Five MagSafe phone stands. Each one starts from a different answer to the question *"what is a phone stand?"*. The method (frame → analogy → rule → discipline + operator) is from the research report, [`reports/MagSafe stand design methodology.md`](../reports/MagSafe%20stand%20design%20methodology.md).

What every stand shares comes from [`magstand/lib/magstand.scad`](../magstand/lib/magstand.scad), never from a design file: the **head** that holds the MagSafe puck, the recline angle limits, and the rule that the phone must turn a full circle on the magnet without touching the stand or the desk.

Eight briefs were drafted. The five kept are the strongest and the most different from each other. The three spares are at the end, and the morphological box ([`docs/morph-magstand.json`](morph-magstand.json)) shows why the five don't overlap.

---

## 01 · ECLIPSE: the stand as a sunset

- **Frame:** the phone stand as *a celestial event*. The phone is the moon passing in front of the sun. When it's attached, a bright ring shows around it, and when it's gone the empty disc is a sun going down behind a horizon.
- **Analogy:** a total solar eclipse at the horizon. Sun → a large ring (the halo). Moon → the phone, which covers the ring's centre. Horizon → a low, heavy block that the ring sinks into. Corona → the thin bright rim the phone leaves visible.
- **Rule:** concentric circles and one chord. Ring (R 104), hub and puck share one centre, and a horizontal chord (the horizon) cuts the ring about 0.6 R below the centre. An Art Deco sunburst holds the hub: 24 long rays and 24 short rays, set 3 mm behind the ring's face. 6 o'clock is left open for the cable. The ring is big enough to show around a portrait phone like a corona.
- **Discipline:** Art Deco sunburst geometry, cut back to Japanese *ma* (empty space carries the form). **TRIZ 7, nesting:** puck in hub, hub in ring, ring in horizon.
- **Palette:** deep ink blue horizon `#1F2A44` (PETG), warm gold ring `#D9A441` (PETG). Two prints, no AMS needed.
- **Print:** the ring prints flat. It's a 2.5D extrusion, so it has no overhangs and the layers run in the plane that carries the load. The horizon block prints on its base, with the angled slot open at the top.
- **One-second read:** *"a sun setting behind the phone."*

## 02 · DERRICK: the stand as a crane lifting the phone

- **Frame:** the phone stand as *a machine at work*. The phone is a load on a hook, and the stand shows its own statics.
- **Analogy:** a tower crane. Load → the phone. Hook block → the head. Jib → the horizontal truss arm. Counter-jib with its counterweight → a box at the rear filled with steel shot or coins. Mast → the lattice tower. Slewing base → the cross-shaped footplate.
- **Rule:** statics as form-giver. Triangulated truss (Warren pattern) on every member, triangle windows with their apex up so that every opening prints without support (sides at 30° from vertical). The counterweight is sized so that the combined centre of mass sits over the mast.
- **Discipline:** Russian Constructivism, with Tatlin's and Rodchenko's honesty of members and a red, black and cream palette. **TRIZ 8, anti-weight (counterweight):** balance the cantilever instead of making the base bigger.
- **Palette:** signal red mast and jib `#C8372D`, graphite outrigger base, counterweight and hook `#2B2B2B`, cream head `#EDE6D6`. Three colours, each its own print.
- **Print:** the mast prints standing, with apex-up windows. The jib prints flat on its side as a 2.5D truss. The hook head prints face up.
- **One-second read:** *"a little crane holding up the phone."*

## 03 · SHUKHOV: the stand as a lattice tower

- **Frame:** the phone stand as *a structure made only of straight lines*.
- **Analogy:** Vladimir Shukhov's hyperboloid towers (Nizhny Novgorod 1896, Shabolovka 1922). Tower → the stand. Radio mast top → the head. Steel rods → printed straight struts. Ring beams → base ring and top ring.
- **Rule:** the hyperboloid of one sheet as a ruled surface. Two rings of N = 16 points (R 46 at the base, R 32 at the top), the top ring turned by θ = ±120°, each point joined to its partner by a straight strut. The +θ and −θ families cross into a diamond lattice with a waist of r ≈ 19 mm. Every strut is straight, yet together they make a curved surface. The head rides on a diamond plate above the top ring, like a dish on a radio tower, at video-call height (puck centre 170 mm).
- **Discipline:** structural expressionism (Shukhov, Candela, Nervi). The structure is the ornament and nothing else is added. **SCAMPER "eliminate":** no solid walls, only lines.
- **Palette:** cobalt `#2C4F9E` tower (one colour; the pattern is the decoration), warm white head `#F1EFEA`.
- **Print:** upright. The struts lean at most 34° from vertical, the top ring has a 45° V underside, and the plate's diamond edges slope at 51°, so no supports are needed.
- **One-second read:** *"a tiny cooling tower / radio mast."*

## 04 · CAIRN: the stand as balanced stones

- **Frame:** the phone stand as *a moment of balance*. Something a person stacked, not something machined.
- **Analogy:** a cairn of flat sea stones topped by a standing stone (a menhir). Base stone → the footing that carries the weight. Middle stones → height. Standing stone → the head, with the puck set into its cut face.
- **Rule:** Lamé superellipses. Every stone is a dome over a superellipse plan |x/a|ⁿ + |y/b|ⁿ = 1, with n between 2.3 and 2.8, cut flat at 72 % of its height to make a landing. Each stone is turned and offset against the one below (−8°, +24°, −19°), so the stack leans like a hand-built cairn while its centre of mass stays well inside the base stone. The standing stone is a superellipsoid dome with one flat cut face, turned 9° in its own plane.
- **Discipline:** wabi-sabi: irregular, quiet, earthy. **SCAMPER "rearrange":** a stand that looks unstable and is not.
- **Palette:** basalt `#2E3133`, rust `#A95C3B`, bone `#E9E2D0`, and a slate `#56697A` standing stone with a bone head. Single-colour parts, so no AMS is needed.
- **Print:** every stone flat side down, with self-supporting domes. The standing stone prints cut face down, and the head (standard, printed face up) is pinned onto it.
- **One-second read:** *"a stack of balanced stones."*

## 05 · SPRINGBOARD: the stand as one bent line, drawn twice

- **Frame:** the phone stand as *a gesture*: one continuous stroke that leaves the desk, turns, and offers the phone forward.
- **Analogy:** a diving board, and Mart Stam's and Marcel Breuer's cantilever chair. Board → the band. Fulcrum → the rear loop. Diver at the tip → the phone. The springy give of a cantilever chair → the slight bounce of the PETG band.
- **Rule:** a clothoid, or Euler spiral, whose curvature changes linearly along its length, as in road and rail transition curves. The band's centreline is a chain of clothoid segments, so its curvature has no jumps, and the light slides along it without a break.
- **Discipline:** Bauhaus cantilever (Stam, Breuer), with Rams' "as little design as possible". **TRIZ 15, dynamics:** a deliberately flexible member.
- **Palette:** two deep petrol ribbons `#1E4D5C`, plus a coral head and toe bar `#E8765B`.
- **Round-1 change:** one 72 mm band read as an off-the-shelf C-stand. Two 22 mm ribbons, sitting under the head's pins and tied by the coral toe bar, keep the gesture and lose the bulk, and the cable falls through the gap.
- **Print:** each ribbon lies on its side, so its side profile is the print plane and its 22 mm width is the print height. It has no overhangs, and the layer lines run along the ribbon, which is the strong direction in bending. The head prints face up and is pinned across both arms.
- **One-second read:** *"two ribbons bent into a springboard."*

---

## Spares (drafted, not kept)

- **RIBS: the stand as a hull on the slipway.** Twelve parallel ribs lofted from a flat base to the head profile. It was dropped because its silhouette is close to SPRINGBOARD's and to the clock collection's COFFER.
- **MONOLITH: the stand as a quarried stone.** A rounded block cut by one plane at the viewing angle. Strong, but it's the most common 3D-printed stand shape, so its originality scored lowest.
- **BONE: the stand as a femur.** A Voronoi trabecular lattice placed by a stress field. Dropped because it's too close to SHUKHOV, being a lattice too, and because a seeded Voronoi in OpenSCAD costs a lot to build for little extra read.
