# MagSafe stand design methodology: research report

This report brings together three research threads, written in December 2026. The sourced detail is in:

- [`research_notes/magstand/methodology.md`](../research_notes/magstand/methodology.md): frames, analogies, TRIZ/SCAMPER, styles, generative rules
- [`research_notes/magstand/precedents.md`](../research_notes/magstand/precedents.md): commercial stands, furniture precedents, what to avoid (IP), and the safe wording for "compatible with MagSafe"
- [`research_notes/magstand/hard-constraints.md`](../research_notes/magstand/hard-constraints.md): puck, ring, phone, ergonomics, FDM rules, each value with its source and confidence

Several primary pages were blocked from this session: apple.com, chargerlab.com, makerworld.com and grovemade.com. Those figures come from search excerpts, and the notes say so. Every value that sets a dimension is listed again in [`docs/SPEC-magstand.md`](../docs/SPEC-magstand.md) with its status.

## 1. The fixed problem

Every stand connects three things:

1. **A tilted 56 mm disc.** This is the MagSafe puck or a magnet ring. Phones self-align to within 1.55 mm of it.
2. **The phone's centre of mass**, which sits in front of that disc. A Pro Max in a case weighs about 270 g.
3. **A support polygon on the desk.**

Commercial stands buy stability with 0.9–1.3 kg of metal. A printed stand has to get it from **geometry**: a long footprint, a counterweight, or hidden ballast. The phone comes off by **sliding** (only about 1–2.5 N of friction is available), not by a straight pull. A straight pull takes 8–11 N, which lifts any light stand. So the plate leans back by 15–25°, the puck's rubber face carries the phone, and users peel the phone off from a corner.

## 2. Method used for the five designs

1. **Reframe first** (Dorst, *Frame Innovation*). A frame is kept only if it changes a *physical* decision: the load path, the footprint or the number of parts. Candidate frames from the research: balance scale, single stroke, tiny architecture, organism or bone, stack or landscape, impossible or floating object.
2. **Use a far-field analogy with an explicit mapping** (Chan, Dow and Schunn; the Biomimicry design spiral). Far analogies give more original concepts. The mapping, written as *analogy part → stand part*, keeps them buildable.
3. **Generate the form with a rule:** concentric geometry, truss statics, ruled surfaces (hyperboloid, hypar), superellipses, clothoids, lofts.
4. **Discipline it with a style** and push it with one TRIZ or SCAMPER operator: nesting, counterweight, elimination, rearrangement, dynamics.
5. **Design for the process** (Panton's lesson). Profiles that print flat are the strongest and need no supports. Colour comes from separate single-colour parts rather than AMS purges wherever possible.
6. **Vary the load path, not the styling.** The five designs use five different load paths: a socketed ring, a counterweighted lever, a lattice shell, stacked compression, and a cantilever spring.
7. **A morphological box** with 9 attributes × 8 options. No two designs share more than 2 cells, which is checked by a script.

## 3. Gap in the market

Most popular printable MagSafe stands are wedges, arms, or miniatures of Apple products. The miniatures are popular because they borrow Apple's trade dress. **Sculptural stands that also look good with no phone on them are rare.** Each design here is judged empty as well as loaded.

## 4. IP and wording (summary of precedents §4–5, not legal advice)

- Borrow **methods, never recognisable signature elements.** EU applied-art copyright is broad: *Cofemel* (2019) and *Mio/konektra* (2025).
- Avoid: Apple product miniatures and Apple imagery; the silhouettes of the Twelve South Forté and HiRise, Native Union, Nomad and Grovemade stands; PopSockets-type mechanisms; the Rietveld Zig-Zag outline; the cubic cantilever chair forms of Stam, Breuer and Mies; the Panton chair; remixes of community models.
- Listing: the product's own name plus a generic noun, with no "MagSafe", "iPhone" or "Apple" in the name. Description line: *"Holds the Apple MagSafe Charger (15 W or 25 W, sold separately). Compatible with MagSafe® on iPhone 12 and later."* Disclaimer: *"MagSafe and iPhone are trademarks of Apple Inc., registered in the U.S. and other countries. This product is not made, certified or endorsed by Apple Inc."* Never say "Made for MagSafe", and never make Qi or Qi2 claims.

## 5. Safety and use

- **Heat:** the puck plus the phone reached 39.4 °C in a 25 °C room. PLA softens under load at 54–57 °C and PETG at 62–69 °C. **The part that holds the puck is PETG.**
- **Mains power:** the charger and its USB-C power adapter are unmodified, and the stand only holds them. If a design changed the charger, that would need a qualified check. None does.
- **No small loose parts for children** except the pins and the optional steel shot. Keep those away from small children, and glue the ballast lid shut.
