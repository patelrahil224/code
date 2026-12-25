# FLUX research 3 — hard constraints (printer, process, hanging hardware)

## Printer: Bambu Lab P2S
- Build volume **256 × 256 × 256 mm** ([Bambu wiki P2S FAQ](https://wiki.bambulab.com/en/p2s/manual/p2s-faq); [Tom's Hardware review](https://www.tomshardware.com/3d-printing/bambu-lab-p2s-review)).
- 0.4 mm nozzle included ([B&H](https://www.bhphotovideo.com/c/product/1946344-REG/bambu_lab_pf004_u_us_p2s_3_d_printer.html)).
- Combo ships with **AMS 2 Pro, 4 slots** ([Tom's Hardware](https://www.tomshardware.com/3d-printing/bambu-lab-p2s-review)) → ≤ 4 colours per plate.
- Usable area: keep parts ≤ **250 mm** per axis (3 mm margin each side for the purge line / bed edge, same as the clock collection).

## FDM rules (0.4 mm nozzle, PLA)
| Rule | Sources say | Chosen |
|---|---|---|
| Overhang | ≈ 45° from vertical self-supporting ([UniMelb design guidelines](https://ms-kb.msd.unimelb.edu.au/next-lab/3d-printing/design-guidelines); [Fictiv](https://www.fictiv.com/?p=2583)) | **≤ 45°**, except declared bridges |
| Bridge | 2–18 mm in tests; no explicit limit in PLA bridging study ([PMC12845589](https://pmc.ncbi.nlm.nih.gov/articles/PMC12845589)) | **≤ 10 mm**, only declared bridges (keyhole cavity ceilings) |
| Min wall | 0.8 mm min, 1.2–2.0 reliable ([UniMelb FabLab](https://ms-kb.msd.unimelb.edu.au/the-fablab/3d-printing/fdm/modelling-for-fdm)) | **0.8 mm** min positive feature (2 lines), **1.2 mm** for free-standing fins/structural walls |
| Corners | nozzle radius rounds corners | no feature below 0.8 mm anywhere, incl. tapers |
| Fit clearance | ~0.2–0.4 mm total | **0.25 mm/side** for pegs |

## Multi-colour (AMS)
- Purge is colour-pair dependent; one X1C example: 79.6 g over 153 changes ≈ 0.5 g/change ([Micro Center](https://www.microcenter.com/site/mc-news/article/reduce-multifilament-waste.aspx)); flushing multiplier adjustable in Bambu Studio ([Bambu wiki](https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change); [forum calibration](https://forum.bambulab.com/t/ams-flushing-volumes-calibration-purge-reduction/37062)).
- Design rule: **colour by height** wherever possible (changes happen only on the few layers where two colours coexist). Designs that need per-layer colour mixing (lenticular prism, inlays) declare it and estimate the change count.

## Hanging hardware: keyhole slot + screw
Community references (no formal standard):
- 9 mm hole + 4 mm slot, head ≤ 9 mm ([Thangs keyhole hanger](https://thangs.com/designer/peaberry/3d-model/Keyhole%20Hanger%20(Single%20%26%20Double)-46684)).
- 9 mm hole + 5 mm slot, head ≤ 8 mm, shank ≤ 4 mm (IKEA insert replacement, [MakerWorld](https://makerworld.com/models/1624405)).
- Slot ≥ 4 mm, ≤ hole − 2 mm; pocket ~6 mm deep ([Printables keyhole negative](https://www.printables.com/model/1324283-keyhole-hanger-negative-volume)).
- Clock collection used 9.5 mm head / 4.8 mm slot / 3.5 mm cavity.

**Chosen (lib/wallart.scad):** entry hole Ø 9.5, slot 4.8 wide × 8 travel, lip 2.0, head cavity 4.0 high and Ø 9.5 wide, skin above ≥ 1.6 → keyhole zone ≥ 7.6 mm thick. Screw: Ø 4 mm pan/round-head wood screw, head ≤ Ø 8.5 × 3.2 mm, underside of the head 2.4 mm off the wall.

## Safety / load
Decorative, no mains, no heat, no food. Panel mass ≤ 0.6 kg; Ø4 screw into plug or stud. **PLA creeps above ~50 °C** (clock research): no direct sun / above radiators; PETG for those spots. Small parts (moiré posts) are a choking hazard only if detached — glued.
