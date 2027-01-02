# 05 · GROOVE

*The clock as a record of a sound.*

![GROOVE render](render.png)

| Up close | In a room |
|---|---|
| ![GROOVE close-up](detail.jpg) | ![GROOVE in a room](room.jpg) |

## Concept
- **Analogy:** a vinyl LP. *Centre* = the label, *hours* = transients in the
  waveform, *minute* = the tonearm.
- **Form:** a spiral groove (28 turns) whose depth is modulated by a synthetic
  waveform. The waveform spikes at each hour angle. The minute hand is shaped
  like a tonearm with a headshell.
- **Palette:** gloss black disc, vermilion label with flush cream print, copper
  tonearm.

**Methods used:** Music / vinyl analogy (label = centre, tonearm = minute) · Variable-area waveform modulation · Emergent indices: hour transients align into 12 rays · Pierced-free single-colour relief read by light

## Parts
Outline ≈ 240 × 240 mm · face datum (clamp surface) at z = 3 mm.

| Part | Role | Colour | Suggested filament | AMS |
|---|---|---|---|---|
| `stl/disc.stl` | body | ![#151515](https://placehold.co/14x14/151515/151515.png) `#151515` | PLA Basic Black (or Silk Black) | 1 |
| `stl/label.stl` | body | ![#D8412B](https://placehold.co/14x14/D8412B/D8412B.png) `#D8412B` | PLA Matte Scarlet Red | 2 |
| `stl/print.stl` | body | ![#F2E8D3](https://placehold.co/14x14/F2E8D3/F2E8D3.png) `#F2E8D3` | PLA Matte Ivory White | 3 |
| `stl/hour.stl` | hour hand (52 mm) | ![#F2E8D3](https://placehold.co/14x14/F2E8D3/F2E8D3.png) `#F2E8D3` | PLA Matte Ivory White | — |
| `stl/minute.stl` | minute hand (98 mm) | ![#C98A4B](https://placehold.co/14x14/C98A4B/C98A4B.png) `#C98A4B` | PLA Silk Copper | — |
| `stl/second.stl` | second hand (96 mm) | ![#F2E8D3](https://placehold.co/14x14/F2E8D3/F2E8D3.png) `#F2E8D3` | PLA Matte Ivory White | — |
| `stl/foot.stl` | stand-off foot ×2 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |
| `stl/foot_key.stl` | stand-off foot ×1 | ![#888888](https://placehold.co/14x14/888888/888888.png) `#888888` | any PLA | — |

`05_groove.3mf` holds every part in one file for Bambu Studio / OrcaSlicer.
Body parts share one coordinate frame: when Bambu Studio asks *"Load as a single
object with multiple parts?"* answer **Yes**, then give each part its AMS slot.

## Print settings (Bambu Studio / OrcaSlicer, 0.4 mm nozzle)
| Setting | Value |
|---|---|
| orientation | Face up. Disc + label as one object, label = AMS 2 (only the top 0.4 mm changes colour). |
| layer height | 0.2 (0.12 for the top 1.2 mm with variable layer height for crisp lands) |
| walls | 2 |
| top bottom | 4 / 4 |
| infill | 12% gyroid |
| supports | none |
| hands | 0.12 mm, 100% |
| time estimate | ~6 h |

## Edit it
Open `clock.scad` in OpenSCAD (2021.01 or newer; 2024+ nightlies with the
Manifold backend render in seconds). Every key dimension is a named variable at
the top; `PART` selects which body to render (`"assembly"` gives the coloured
preview). Rebuild everything with `python3 tools/build.py 05`.
