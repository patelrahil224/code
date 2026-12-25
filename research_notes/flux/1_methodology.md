# FLUX research 1 — design methodology for modern geometric / flowing wall art

Scope: low-relief wall panels (≤ 25 mm deep), printed face-up in multi-colour PLA.
The user asked for "modern art, less sculpture, more geometric and flow".

## Ideation methods that carry over from the clock collection
(see `research_notes/Wall clock design methodology/cross_disciplinary_methods.md`, already cited there)

| Method | How it is used for wall art |
|---|---|
| Frame innovation (Dorst) | Each panel starts as "the panel as a ___" (a riverbed, a fault line, a façade). A new frame gives a new object; a new palette only gives a variant |
| Design-by-analogy | Borrow one structure from a distant domain and map it explicitly: what plays the *field*, the *line*, the *edge*, the *depth* |
| Biomimicry | Sediment strata, wave interference, woven fibre: nature gives rules, not pictures |
| TRIZ | Segmentation (polyptychs), another dimension (depth parallax), colour change (two images on one surface), porosity (grille over field), asymmetry, nesting |
| SCAMPER | Substitute (dots for tone), Combine (two wave sources), Put to other use (fins from façades), Eliminate (no frame), Reverse (step *down* instead of up) |
| Morphological box (Zwicky) | Stored as data (`docs/morph-flux.json`); no two designs share > 2 cells, checked by script |

## Generative / mathematical techniques suited to low relief

- **Flow fields with evenly-spaced streamlines** — Jobard & Lefer (1997) seed
  new streamlines at a fixed separating distance from existing ones, in a
  single pass, so density is set by one number. Ideal for raised ridges that
  must never merge (a print rule, too).
  Sources: [Jobard & Lefer 1997, Visualization in Scientific Computing](https://www.cg.tuwien.ac.at/courses/Visualisierung1/2015W/exercises/Streamlines_Jobard&Lefer.pdf),
  [evenly_spaced_streamlines (MATLAB)](https://github.com/aristoteleo/evenly_spaced_streamlines),
  [pedropark99 Jobard-Lefer implementations](https://github.com/pedropark99/Jobard-Lefer-Algorithm),
  [T. Hobbs, "Flow Fields" essay](https://tylerxhobbs.com/words/flow-fields) — the *method* (grid of angles, distortion choice decides the curves).
- **Curl noise** — divergence-free field from a scalar potential: lines never bunch into sinks, so ridge spacing stays printable.
- **Wave interference** — sum of cosines from point sources, quantised into terraces (marching squares iso-bands). Gives moiré-like, flowing bands from two numbers.
- **Moiré** — two gratings with a small difference (frequency, centre, angle) produce large slow fringes; with a depth gap between them, parallax makes the fringes move as the viewer walks (virtual movement, the core of Op art).
  Source: Cruz-Diez's moiré and colour work, [Sotheby's: Op Art](https://sothebys.com/en/art-movements/op-art); [The Art Story: Op Art](https://www.theartstory.org/movement-op-art.htm).
- **Lenticular / two-faced relief** — a sawtooth of prisms whose left faces carry image A and right faces image B: the picture changes as you walk past. Relief makes it physical; no lens needed.
- **Halftone (AM screen)** — tone becomes dot size on a rotated grid; at wall scale each dot is an object (Swiss/pop poster tradition).
- **Parametric fins** — a field of parallel thin fins whose height is a function: the form only exists in the envelope (parametric façades, rib-cage furniture). Raking light reveals it.
- **Triaxial weave** — three strand directions at 60°, over/under alternating; gives a hexagonal symmetry with continuous "flow" of strands.
- **Eccentric nested offsets** — nested circles whose centres drift; constant-step terraces read as a tunnel / perspective.

## Movements and disciplines used to restrain the rules

Op art (virtual movement), Swiss/International style (grid, restraint, one accent), Bauhaus / mid-century modern (primary geometry, arcs, warm earth palette), Hard-edge painting (flat colour fields, crisp boundaries), Japanese *ma* (empty space), parametricism (field → form), Scandinavian minimal (tone-on-tone white).
Op art context: the 1965 MoMA exhibition *The Responsive Eye* ([The Art Story](https://www.theartstory.org/movement-op-art.htm)).

## Relief-specific design rules derived
1. Relief is read by **raking light**: height differences of 1–3 mm are enough; 25 mm is the cap.
2. **Colour by height** (one body per terrace) keeps AMS changes to a few per print; colour *within* a layer (inlays, lenticular faces) multiplies tool changes — use only where it is the concept.
3. A flat, printable **back** = wall side; every design prints face-up with the wall side on the bed.
