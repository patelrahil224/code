# SPEC: MAGSTAND (five MagSafe phone stands)

## Decisions

| Field | Value | Why |
|---|---|---|
| Product | A desk and nightstand phone stand that holds an iPhone by MagSafe | Request |
| Designs (N) | **5**: ECLIPSE, DERRICK, SHUKHOV, CAIRN, SPRINGBOARD | Request; 8 briefs drafted, 5 kept ([briefs](DESIGN_BRIEFS-magstand.md)) |
| Process | FDM, Bambu Lab P2S, 0.4 mm nozzle, 256 mm bed (≤ 240 mm used per axis), AMS with 4 colours available | Collection default |
| Material | **PETG** for every part. It carries a lever load and holds a puck that runs at about 40 °C, and PLA's 54–57 °C HDT leaves too little margin | Collection default (warm and loaded) plus research |
| Colours | 1–4 colours per design, each colour a **separate part**, so no AMS purge is needed. Two stones in CAIRN could share an AMS plate | Research: print logic |
| Standard component | **Apple MagSafe Charger**, original 15 W (Ø 55.9 × 5.5 mm) **or** 25 W (Ø 55.4 × 4.5 mm). One pocket fits both. For a non-charging stand, a printed **magnet insert** with an N52 ring (54.1 × 46 × 2.55 mm) fits the same pocket | Research §2.1, §2.3 |
| Main CAD | OpenSCAD 2021 source, evaluated with Manifold through the repo's `tools/fastscad.py` | Repo standard |
| Generators / renders | Python (numpy) inside the build tools. Blender 4.0 Cycles, headless | Repo standard |
| Repository | This repository, folder `magstand/`, SLUG `magstand` | Repo already holds collections |
| Branch | `claude/ecstatic-ptolemy-srne7d`. This session may push only that branch, so the merge into `main` waits for the user | Session rule wins over the skill's `design/magstand` + local merge |
| Superpowers | **Not installed.** The plan/execute discipline is applied by hand ([plan](PLAN-magstand.md)) | — |

## Interface: the head (all numbers live in `magstand/lib/magstand.scad`)

Each design places the same **head** at its own position and recline. Head-local frame: the face is at z = 0 and points to +z (toward the phone), +y is "up" in the phone plane, and 6 o'clock is −y.

| Item | Value | Status |
|---|---|---|
| Puck, original 15 W | Ø 55.9, t 5.5 (range 5.3–5.7) | search excerpts and forum, **measure** |
| Puck, 25 W (2024/25) | Ø 55.4, t 4.5 | ChargerLAB teardown (excerpt) |
| Pocket | **Ø 56.2**, **3.5 deep**, with 6 crush ribs to Ø 55.3 so both pucks are gripped | derived; print the fit test first |
| Puck proud of the face | 1.0 mm (25 W) to 2.0 mm (15 W) | derived. The phone touches the puck, not plastic |
| Boss | Ø 60 face disc (1.9 mm rim around the pocket), 3.7 mm high, standing out from the flange | so the flange is ≥ 4.6 mm behind the phone's back |
| Flange | Ø 76, 6 mm thick; head total 9.7 mm | — |
| Cable exit | Radial at **6 o'clock**: 8.5 mm notch for the strain relief through the boss and flange, open to the face so the cable lays in from the front | the exit position is from product photos; strain-relief size **unconfirmed** |
| Push-out hole | Ø 14 through the floor | — |
| Joint to the structure | 2 pins Ø 6 at (±31, 0), 5 mm into the head and 8 mm into the structure. Pins print upright, or use 6 × 16 mm steel dowels. Glue (epoxy or CA) for permanence | derived |
| Magnet insert (no charger) | Ø 55.4 × 4.5 disc: 0.6 mm skin, then a recess for a 54.1 × 46 × 2.55 N52 ring glued in from the back | research §2.3 |

## Global design rules (all enforced by `magstand/tools/check.py`)

| Rule | Value | Source |
|---|---|---|
| Build volume | each printed part ≤ 240 mm per axis in its print pose, lying flat on z = 0 | P2S 256 mm bed minus brim margin |
| Minimum wall | 1.6 mm structural (4 perimeters), checked as no section thinner than 1.2 mm persisting over 3 layers | Louisville cheat sheet, Stratasys |
| Overhang | ≤ 45° from vertical with no supports. Only declared bridges ≤ 10 mm are exempt | UZH AMF; bridges per Louisville |
| Recline | **15–25°** back from vertical | reviews: Nomad 21°, desk advice 15–25° |
| Phone envelope | 16 Pro Max in a 2.1 mm MagSafe case: **167.2 × 81.8 × 11.4 mm**, 270 g. Ring centre at the chassis centre ± 5 mm, giving a **sweep radius of 98 mm** | Vodafone/iFixit dims; Apple 2.1 mm case limit; ring offset **unconfirmed** |
| Free rotation | the phone must turn a **full 360°** on the magnet without touching the stand or the desk (3 mm desk margin) | a design goal of this collection; it covers portrait, landscape and StandBy |
| Camera plateau | protrudes 4.5 mm behind the phone's back. Outside r = 30.5 mm from the ring centre, nothing of the stand may sit within 4.5 mm behind the phone's back (6 o'clock ± 20° is exempt for the cable relief) | PhoneArena 4 mm bump; plateau outline **unconfirmed** |
| Stability, static | tip angle ≥ **15°** in every direction with the phone, the puck (50 g) and the stand; no optional ballast counted | derived (research §2.6) |
| Stability, tap | a **1 N** horizontal push at the puck centre, in any direction, must not tip the stand | derived. No sourced figure exists |
| Puck and cable | the puck (either size) and its cable route, as a Ø 4.0 mm tube, must not touch the stand | cable Ø **unconfirmed** (channel 4.6 mm) |
| Colour bodies | parts must not overlap (≤ 1 mm³) | — |
| First layer | each part rests on ≥ 300 mm² of the plate | derived (adhesion) |
| Morph box | no two designs share more than 2 of 9 cells | skill rule |

## What software can't check (listed again in the final report)

- the real puck size and the crush-rib grip, so **print `magstand/calibration/fit-test.stl` first**
- the ring position on your phone model and the camera plateau outline
- the cable's strain-relief size
- the friction of the puck face on a phone in a case, and whether the phone slides
- the grip of the pin joint and glue
- the first real print of every design

## Safety and IP

See [the report](../reports/MagSafe%20stand%20design%20methodology.md) §4–5. In short: PETG for every part, the charger stays unmodified, the ballast lid is glued, and the product names carry no Apple marks.
