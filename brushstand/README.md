# BRUSHSTAND: charging stands for electric toothbrushes

Ten 3D-printable stands that hold the toothbrush's **original charger**. Each comes for **Oral-B / Braun (Type 3757 charger)** and **Philips Sonicare (HX6100 charger)**, for **one or two brushes**: 40 ready-to-print variants.

**Not sure which charger you have?** Print the [UNIVERSAL ring](universal/README.md): four spring fingers hold any charger from 40 to 64 mm, with no measuring.

### Sculptural line (round 3)

One generating rule per design, taken from the [design research](../reports/Toothbrush%20stand%20design%20inspiration.md).

| **05 · TORSION** | **06 · NAUTILUS** | **07 · VEIL** |
|---|---|---|
| ![](renders/bathroom-torsion-sonicare-2.jpg) | ![](renders/bathroom-nautilus-sonicare-2.jpg) | ![](renders/bathroom-veil-sonicare-2.jpg) |
| Gaudí's double-twist column: faceted foot melting into a circle, gold crown. Brush only. | A log-spiral shell with growth ribs and a gold spiral edge. With toothpaste, floss, interdentals. | Crossing straight rods form a gold hyperboloid cage on a charcoal drum. Brush only. |
| [designs/05_torsion](designs/05_torsion/README.md) | [designs/06_nautilus](designs/06_nautilus/README.md) | [designs/07_veil](designs/07_veil/README.md) |

| **08 · ORGAN** | **09 · SOLITAIRE** | **10 · DISSOLVE** |
|---|---|---|
| ![](renders/bathroom-organ-sonicare-2.jpg) | ![](renders/bathroom-solitaire-sonicare-2.jpg) | ![](renders/bathroom-dissolve-sonicare-2.jpg) |
| A pipe-organ façade with brass mouths. With toothpaste, floss, interdentals. | The brush set like a gem: emerald-cut hobnail base, four gold-tipped claws. Brush only. | A stone block eroding into diamonds over a gold liner. With toothpaste. |
| [designs/08_organ](designs/08_organ/README.md) | [designs/09_solitaire](designs/09_solitaire/README.md) | [designs/10_dissolve](designs/10_dissolve/README.md) |

### Luxury line (round 2)

| **03 · FLUTE**: the stand as a column base | **04 · ARCADE**: the stand as a small loggia |
|---|---|
| ![](renders/bathroom-flute-sonicare-2.jpg) | ![](renders/bathroom-arcade-sonicare-2.jpg) |
| ![](renders/flute-sonicare-2-empty.png) | ![](renders/arcade-sonicare-2-empty.png) |
| Charger hidden in a fluted drum, flush silk-gold inlay ring, floating plinth. Charger + brush only. | Clay monolith with the chargers flush and the bays sunk in, a continuous arched screen behind, engraved arch lines, cap-stone line. Charger + brush + toothpaste, interdentals, floss. |
| [designs/03_flute](designs/03_flute/README.md) | [designs/04_arcade](designs/04_arcade/README.md) |

How the luxury designs were derived: [visual references](../docs/REFERENCES-brushstand.md) and [briefs](../docs/DESIGN_BRIEFS-brushstand.md).

### Everyday line (round 1)

| | **01 · MINIMAL**: the stand as a plinth | **02 · ORGANIZER**: the stand as a small skyline |
|---|---|---|
| | ![](renders/minimal-oralb-2-empty.png) | ![](renders/organizer-sonicare-1-empty.png) |
| Holds | charger(s) + brush(es) | charger(s) + brush(es) + toothpaste, interdental brushes, floss |
| In a bathroom | ![](renders/bathroom-minimal-sonicare-2.jpg) | ![](renders/bathroom-organizer-sonicare-2.jpg) |
| Files | [designs/01_minimal](designs/01_minimal/README.md) | [designs/02_organizer](designs/02_organizer/README.md) |

All 40 at a glance: [contact sheet](../gallery/brushstand-contact-sheet.jpg).

## How it works

- **The charger drops into a through-pocket** (0.75 mm play per side) and stands on the counter itself. The stand never carries it, never covers it, and water drains out underneath.
- **The cable runs out the back** through a 7 × 6 mm channel under the rim.
- **01/02: a sloped, open-front collar** at handle mid-height catches a knocked brush. Lift the brush 15 mm and tilt it out. The collar's 43.6° slope is what lets it print without supports.
- **05/07: the charger is fully enclosed.** Set it on the counter and lower the stand over it; the brush lifts straight up.
- **03/04/06/08/09: flush charger.** The stand rises to 2 mm below the charger top, so only the seat shows. These designs have no collar; the brush stands on its charger as intended.
- **No supports anywhere.** Every variant fits a 256 mm bed (the widest is ORGAN Sonicare ×2 at 248 mm, which needs the full plate). Gold details are a separate ring or liner (FLUTE, TORSION, DISSOLVE), a second AMS colour in the same print (NAUTILUS, ORGAN) or a filament change by height (VEIL, SOLITAIRE).

## Print this first

**`calibration/fit-test-oralb.stl`** or **`calibration/fit-test-sonicare.stl`**: a 5 mm ring with the exact pocket outline, about 10 minutes. The Oral-B footprint (46.7 × 59.9 mm) comes from a third-party measurement. The Sonicare footprint (Ø 52 mm) is **assumed**: no official figure was found. If the ring doesn't fit, measure your charger and change the one `charger()` line in [`lib/brushstand.scad`](lib/brushstand.scad). All eight stands follow.

## Files

```
brushstand/
  lib/brushstand.scad        charger table, pocket, cord channel, spine, collar, bay sizes, rules
  designs/01_minimal/        stand.scad · meta.json · README · stl/ (STL + 3MF + .iface.json per variant)
  designs/02_organizer/      same
  designs/03_flute/          same, plus stl/accent/ (silk-gold inlay rings)
  designs/04_arcade/         same
  designs/05..10/            stand.py (Python mesh design) instead of stand.scad · meta.json · README · stl/
  lib/luxe.py, probe.scad    geometry kit; reads the charger numbers from brushstand.scad
  calibration/               fit-test rings for both chargers
  renders/                   loaded and empty studio renders of every variant
  tools/build.py             OpenSCAD → Manifold → STL / 3MF, interface report
  tools/check.py             10 automatic checks (below)
  tools/test_checks.py       proves every check can fail
  tools/render.py            Blender renders with generic stand-in props
  tools/render_bathroom.py   photoreal bathroom renders (oak top, subway tiles, basin, window light)
  tools/contact_sheet.py, gen_docs.py
docs/SPEC-brushstand.md, DESIGN_BRIEFS-brushstand.md, PLAN-brushstand.md
```

## Rebuild and verify

```
pip install trimesh manifold3d shapely scipy networkx lxml pillow
sudo apt install openscad blender
python3 brushstand/tools/build.py         # 40 stands + their second-colour parts + 2 fit tests
python3 brushstand/tools/check.py         # must print "all variants pass"
python3 brushstand/tools/test_checks.py   # must print "all checks proven"
python3 brushstand/tools/render.py && python3 brushstand/tools/contact_sheet.py
# bathroom scenes need a Blender with OpenImageDenoise (Ubuntu's has none):
uv venv -p 3.11 bpyenv && uv pip install -p bpyenv/bin/python "bpy==4.2.*"
BPY_PYTHON=bpyenv/bin/python python3 brushstand/tools/render_bathroom.py minimal-sonicare-2 organizer-sonicare-2
BPY_PYTHON=bpyenv/bin/python python3 brushstand/tools/render_bathroom.py flute-sonicare-2 arcade-sonicare-2 --style luxe
```

Checks: watertight · fits the bed and lies flat · pocket matches the library · charger + 0.5 mm clearance is free · Ø 31 mm handle is free · lift-and-tilt removal path is free · no wall under 1.2 mm · no overhang over 45° except the cord-channel bridges · bays at least their library size · tip angle ≥ 15° with toothpaste, floss and interdentals loaded · accent parts closed, not overlapping the body, and seated on it.

Not checked by software: the real charger and handle sizes (print the fit test), the cable exit position of your charger, and the first real print.

## Selling

The brand names are only for compatibility ("for Oral-B 3757 chargers"). Use no logos or brand typefaces. The stand doesn't modify the mains-powered charger; keep the plug away from splashes.
