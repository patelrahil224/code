#!/usr/bin/env python3
"""Write magstand/designs/NN_slug/README.md for every design from its
meta.json, the build's stl/iface.json and a fresh run of the checks.
Print time and filament use are not given: no slicer ran.

usage: python3 magstand/tools/gen_docs.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLL = HERE.parent
sys.path.insert(0, str(HERE))
import check as C  # noqa: E402


def readme(d: Path) -> str:
    meta = json.loads((d / "meta.json").read_text())
    iface = json.loads((d / "stl" / "iface.json").read_text())
    D = C.Design(d)
    probs = C.check_design(D)
    tip, margin, com, W = C.stability(D)
    head = iface["head"]
    L = [f"# {d.name[:2]} · {meta['title']}: {meta['frame'][0].lower()}{meta['frame'][1:]}", "",
         f"*One-second read: \"{meta['one_second_read']}\".*", "",
         f"| With a phone | Landscape | Empty |", "|---|---|---|",
         f"| ![](../../renders/{d.name}-phone.png) | ![](../../renders/{d.name}-landscape.png) | ![](../../renders/{d.name}-empty.png) |", "",
         "## Concept", "",
         f"- **Analogy:** {meta['analogy']}",
         f"- **Rule:** {meta['rule']}",
         f"- **Discipline:** {meta['discipline']}", "",
         "## Parts", "",
         "| Part | Print file | Colour | Material | Qty | Print size (mm) | Infill | Print pose |",
         "|---|---|---|---|---|---|---|---|"]
    for p in meta["parts"]:
        st = iface["parts"][p["name"]]
        bb = " × ".join(f"{v:.0f}" for v in st["print_bbox"])
        col = f"{p['colour']['name']} `{p['colour']['hex']}`"
        pose = p.get("note", "as modelled" if p.get("print_rotate", [0, 0, 0]) == [0, 0, 0] else "rotated, see the 3MF")
        L.append(f"| {p['name']} | [`print/{p['name']}.stl`](print/{p['name']}.stl) | {col} | {p['material']} | "
                 f"{p.get('qty', 1)} | {bb} | {p.get('infill', 15)} % | {pose} |")
    L += ["", "Ready-to-slice plates: " + ", ".join(f"[`{f}`]({f})" for f in iface["plates"]) +
          ". Each plate groups the parts of one colour, already in their print pose.", "",
          "## Process", ""]
    for k, v in meta["process"].items():
        L.append(f"- **{k.replace('_', ' ')}:** {v}")
    L += ["- Print time and filament use are not given here, because no slicer ran in the build. Read them from Bambu Studio after you load the 3MF.", "",
          "## Assembly", "", meta["assembly"], "",
          "You also need an Apple MagSafe Charger (15 W or 25 W). It presses into the pocket, with the cable in the 6 o'clock notch. "
          "For a stand that doesn't charge, print [`calibration/magnet-insert.stl`](../../calibration/magnet-insert.stl) and glue an N52 ring magnet (54.1 × 46 × 2.55 mm) into it. "
          "Print [`calibration/fit-test.stl`](../../calibration/fit-test.stl) first.", "",
          "## Verified", "",
          f"- Puck centre **{head[2]:.0f} mm** above the desk, phone leaning **{head[3]:.1f}°** back from vertical.",
          f"- Static tip angle **{tip:.0f}°** (rule ≥ {D.lib['min_tip']}°), with a 270 g phone and case, the 50 g puck and the estimated part masses. "
          f"A 1 N tap at puck height leaves a **{margin:.1f}×** margin.",
          "- " + ("All 10 checks in `tools/check.py` pass: watertight, bed, head interface, puck, cable route, 360° phone turn and camera zone, part overlap, walls, overhangs, stability."
                  if not probs else "**Checks failing:** " + "; ".join(probs)), ""]
    return "\n".join(L)


def main():
    for d in sorted((COLL / "designs").iterdir()):
        if (d / "meta.json").exists():
            (d / "README.md").write_text(readme(d))
            print("wrote", (d / "README.md").relative_to(COLL.parent))


if __name__ == "__main__":
    main()
