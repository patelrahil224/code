# FLUX — research report (modern geometric & flowing wall art)

Three research threads, notes in `research_notes/flux/`:
1. [Methodology](../research_notes/flux/1_methodology.md) — frame → analogy → generative rule → discipline → TRIZ/SCAMPER push; techniques for low relief: evenly-spaced streamlines (Jobard–Lefer), curl noise, wave interference terraces, moiré with depth parallax, two-faced prism relief, AM halftone, parametric fins, triaxial weave, eccentric offsets.
2. [Precedents](../research_notes/flux/2_precedents.md) — Op art (Vasarely, Riley, Cruz-Diez, Soto, Agam), hard-edge, mid-century arcs, generative flow-field art, parametric façades. Methods borrowed, looks/IP avoided (no artist names in titles; "Agamograph" not used).
3. [Constraints](../research_notes/flux/3_constraints.md) — P2S 256³ mm, 4-colour AMS, 45° overhang, ≤ 10 mm declared bridges, 0.8/1.2 mm feature/wall minima, keyhole hardware.

## Key decisions
- **Depth ≤ 25 mm** (user: "less sculpture"). Relief read by raking light.
- **Flush keyhole mounting**; ≥ 2 keyholes on panels wider than 170 mm so they hang level and cannot rotate.
- **Colour by height** as the default AMS strategy; designs with per-layer colour mixing declare their change count.
- Where sources conflict (wall minimum 0.6–2 mm; bridges 2–18 mm) the safe end is chosen: 0.8 mm features, 1.2 mm walls, 10 mm bridges.

## Needs a physical check
- Keyhole fit with the actual screw (print `calibration/keyhole_test.scad`).
- Thin-fin stability (design FIN) and moiré grille stiffness on a first print.
- No electrical / heat / food / child-specific risks; PLA heat creep noted.
