# Design briefs: MAGSTAND

Five MagSafe phone stands. Each one starts from a different answer to the question *"what is a phone stand?"*. The method (frame → analogy → rule → discipline + operator) is from the research report, [`reports/MagSafe stand design methodology.md`](../reports/MagSafe%20stand%20design%20methodology.md).

What every stand shares comes from [`magstand/lib/magstand.scad`](../magstand/lib/magstand.scad), never from a design file: the **head** that holds the MagSafe puck, the recline angle limits, and the rule that the phone must turn a full circle on the magnet without touching the stand or the desk.

Eight briefs were drafted. The five kept are the strongest and the most different from each other. The three spares are at the end, and the morphological box ([`docs/morph-magstand.json`](morph-magstand.json)) shows why the five don't overlap.

---

## 01 · ECLIPSE: the stand as a sunset

- **Frame:** the phone stand as *a celestial event*. The phone is the moon passing in front of the sun. When it's attached, a bright ring shows around it, and when it's gone the empty disc is a sun going down behind a horizon.
- **Analogy:** a total solar eclipse at the horizon. Sun → a large ring (the halo). Moon → the phone, which covers the ring's centre. Horizon → a low, heavy block that the ring sinks into. Corona → the thin bright rim the phone leaves visible.
- **Rule:** concentric circles and one chord. Ring, hub and puck share one centre. A horizontal chord (the horizon) cuts the ring at 0.62 of its radius below the centre. Three spokes at 120° hold the hub, and their angles follow the ring's thirds.
- **Discipline:** Art Deco sunburst geometry, cut back to Japanese *ma* (empty space carries the form). **TRIZ 7, nesting:** puck in hub, hub in ring, ring in horizon.
- **Palette:** deep ink blue horizon `#1F2A44` (PETG), warm gold ring `#D9A441` (PETG). Two prints, no AMS needed.
- **Print:** the ring prints flat. It's a 2.5D extrusion, so it has no overhangs and the layers run in the plane that carries the load. The horizon block prints on its base, with the angled slot open at the top.
- **One-second read:** *"a sun setting behind the phone."*

## 02 · DERRICK: the stand as a crane lifting the phone

- **Frame:** the phone stand as *a machine at work*. The phone is a load on a hook, and the stand shows its own statics.
- **Analogy:** a tower crane. Load → the phone. Hook block → the head. Jib → the horizontal truss arm. Counter-jib with its counterweight → a box at the rear filled with steel shot or coins. Mast → the lattice tower. Slewing base → the cross-shaped footplate.
- **Rule:** statics as form-giver. Triangulated truss (Warren pattern) on every member, triangle windows with their apex up so that every opening prints without support (sides at 30° from vertical). The counterweight is sized so that the combined centre of mass sits over the mast.
- **Discipline:** Russian Constructivism, with Tatlin's and Rodchenko's honesty of members and a red, black and cream palette. **TRIZ 8, anti-weight (counterweight):** balance the cantilever instead of making the base bigger.
- **Palette:** signal red mast and jib `#C8372D`, graphite hook and counterweight `#2B2B2B`, cream footplate `#EDE6D6`. Three colours, three prints.
- **Print:** the mast prints standing, with apex-up windows. The jib prints flat on its side as a 2.5D truss. The hook head prints face up.
- **One-second read:** *"a little crane holding up the phone."*

## 03 · SHUKHOV: the stand as a lattice tower

- **Frame:** the phone stand as *a structure made only of straight lines*.
- **Analogy:** Vladimir Shukhov's hyperboloid towers (Nizhny Novgorod 1896, Shabolovka 1922). Tower → the stand. Radio mast top → the head. Steel rods → printed straight struts. Ring beams → base ring and top ring.
- **Rule:** the hyperboloid of one sheet as a ruled surface. Two rings of N = 18 points, the top ring turned by θ = ±62°, each point joined by a straight strut to its partner. The +θ and −θ families cross into a diamond lattice. Every strut is straight, but together they make a curved, narrow-waisted surface.
- **Discipline:** structural expressionism (Shukhov, Candela, Nervi). The structure is the ornament and nothing else is added. **SCAMPER "eliminate":** no solid walls, only lines.
- **Palette:** one colour, graphite `#3A3D40` PETG. The pattern is the decoration. Optional: print the head in a second colour, warm white `#F1EFEA`.
- **Print:** standing upright. Strut tilt is ≤ 30° from vertical, so it needs no supports.
- **One-second read:** *"a tiny cooling tower / radio mast."*

## 04 · CAIRN: the stand as balanced stones

- **Frame:** the phone stand as *a moment of balance*. Something a person stacked, not something machined.
- **Analogy:** a cairn of flat sea stones topped by a standing stone (a menhir). Base stone → the footing that carries the weight. Middle stones → height. Standing stone → the head, with the puck set into its cut face.
- **Rule:** Lamé superellipses. Every stone is a dome over a superellipse plan |x/a|ⁿ + |y/b|ⁿ = 1, with n between 2.3 and 3.1 and a/b drawn from a seeded random generator. Each stone turns a little more than the one below (golden-angle twist, 137.5° mod 30°), and the stack drifts back so that the centre of mass stays over the base.
- **Discipline:** wabi-sabi: irregular, quiet, earthy. **SCAMPER "rearrange":** a stand that looks unstable and is not.
- **Palette:** four stones, four colours: chalk `#E8E4DA`, sandstone `#CDB59A`, slate `#6F7A80`, basalt `#2E3133`. It prints as four single-colour parts, so it needs no AMS.
- **Print:** every stone flat side down. The dome tops are self-supporting, and the standing stone prints face down, with the puck pocket open to the plate.
- **One-second read:** *"a stack of balanced stones."*

## 05 · SPRINGBOARD: the stand as one bent line

- **Frame:** the phone stand as *a gesture*: one continuous stroke that leaves the desk, turns, and offers the phone forward.
- **Analogy:** a diving board, and Mart Stam's and Marcel Breuer's cantilever chair. Board → the band. Fulcrum → the rear loop. Diver at the tip → the phone. The springy give of a cantilever chair → the slight bounce of the PETG band.
- **Rule:** a clothoid, or Euler spiral, whose curvature changes linearly along its length, as in road and rail transition curves. The band's centreline is a chain of clothoid segments, so its curvature has no jumps, and the light slides along it without a break.
- **Discipline:** Bauhaus cantilever (Stam, Breuer), with Rams' "as little design as possible". **TRIZ 15, dynamics:** a deliberately flexible member.
- **Palette:** a deep petrol band `#1E4D5C` (PETG) with a coral head `#E8765B` (PETG): two prints.
- **Print:** the band lies on its side, so its side profile is the print plane and the 46 mm band width is the print height. It has no overhangs, and the layer lines run along the band, which is the strong direction in bending. The head prints face up and slides onto the tip on a dovetail.
- **One-second read:** *"one ribbon bent into a stand / a diving board."*

---

## Spares (drafted, not kept)

- **RIBS: the stand as a hull on the slipway.** Twelve parallel ribs lofted from a flat base to the head profile. It was dropped because its silhouette is close to SPRINGBOARD's and to the clock collection's COFFER.
- **MONOLITH: the stand as a quarried stone.** A rounded block cut by one plane at the viewing angle. Strong, but it's the most common 3D-printed stand shape, so its originality scored lowest.
- **BONE: the stand as a femur.** A Voronoi trabecular lattice placed by a stress field. Dropped because it's too close to SHUKHOV, being a lattice too, and because a seeded Voronoi in OpenSCAD costs a lot to build for little extra read.
