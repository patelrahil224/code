#!/usr/bin/env python3
"""Tile the FLUX renders into a labelled contact sheet.

usage: contact_sheet.py OUT.png [--cols 5] [--size 560] [prefix ...] [--crop]
--crop: crop each render to the artwork (drops the light-switch scale cue) for the gallery.
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import DESIGNS  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("only", nargs="*")
    ap.add_argument("--cols", type=int, default=5)
    ap.add_argument("--size", type=int, default=560)
    ap.add_argument("--detail", action="store_true", help="use the seam close-ups (detail.png) of XL designs")
    a = ap.parse_args()
    img = "detail.png" if a.detail else "render.png"
    dirs = sorted(d for d in DESIGNS.iterdir() if (d / img).exists())
    if a.only:
        dirs = [d for d in dirs if any(d.name.startswith(o) for o in a.only)]
    s, lab = a.size, 64
    rows = (len(dirs) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * s, rows * (s + lab)), (244, 242, 238))
    try:
        f1 = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 22)
        f2 = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 15)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    dr = ImageDraw.Draw(sheet)
    for i, d in enumerate(dirs):
        meta = json.loads((d / "meta.json").read_text())
        im = Image.open(d / img).convert("RGB").resize((s, s), Image.LANCZOS)
        x, y = (i % a.cols) * s, (i // a.cols) * (s + lab)
        sheet.paste(im, (x, y))
        w, h = meta["size_mm"]
        dr.text((x + 14, y + s + 6), f"{meta['id']} · {meta['name']}", fill=(25, 25, 25), font=f1)
        sub = (f"seam close-up ({meta['xl']['detail'][2]:g} mm field) — {meta['xl']['tiles']} tiles" if a.detail
               else f"{meta['frame']} — {w:g} × {h:g} mm")
        while dr.textlength(sub, font=f2) > s - 24 and len(sub) > 10:      # keep the caption inside its cell
            sub = sub[:-2].rstrip() + "…" if not sub.endswith("…") else sub[:-3].rstrip() + "…"
        dr.text((x + 14, y + s + 34), sub, fill=(90, 90, 90), font=f2)
    sheet.save(a.out, optimize=True)
    print(a.out)


if __name__ == "__main__":
    main()
