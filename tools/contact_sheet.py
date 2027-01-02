#!/usr/bin/env python3
"""Tile design renders into a labelled contact sheet.

usage: contact_sheet.py OUT.png [--cols 4] [--size 600] [prefix ...]
       contact_sheet.py OUT.jpg --rooms      # mosaic of room shots, no labels
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent


ROOMS = ["18_nautilus", "flux/08-portal", "01_phyllo", "flux/16-chladni", "06_coffer", "12_enso",
         "flux/07-strata", "13_gnomon", "flux/05-halftone", "02_kintsugi", "15_truchet", "20_origami"]


def rooms(out, cols=6, w=400, h=500, gap=8):
    """A quiet wall of room shots for the top of the README."""
    n = (len(ROOMS) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + gap) - gap, n * (h + gap) - gap), (255, 255, 255))
    for i, name in enumerate(ROOMS):
        im = Image.open(ROOT / "designs" / name / "room.jpg").convert("RGB")
        k = max(w / im.width, h / im.height)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        x, y = (im.width - w) // 2, (im.height - h) // 2
        sheet.paste(im.crop((x, y, x + w, y + h)), ((i % cols) * (w + gap), (i // cols) * (h + gap)))
    sheet.save(out, quality=88)
    print(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("only", nargs="*")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--size", type=int, default=600)
    ap.add_argument("--rooms", action="store_true")
    a = ap.parse_args()
    if a.rooms:
        return rooms(a.out)
    dirs = sorted(d for d in (ROOT / "designs").iterdir() if (d / "render.png").exists())
    if a.only:
        dirs = [d for d in dirs if any(d.name.startswith(o) for o in a.only)]
    s, lab = a.size, 54
    rows = (len(dirs) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * s, rows * (s + lab)), (246, 244, 240))
    try:
        f1 = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 22)
        f2 = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 16)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    dr = ImageDraw.Draw(sheet)
    for i, d in enumerate(dirs):
        meta = json.loads((d / "design.json").read_text())
        im = Image.open(d / "render.png").convert("RGB").resize((s, s), Image.LANCZOS)
        x, y = (i % a.cols) * s, (i // a.cols) * (s + lab)
        sheet.paste(im, (x, y))
        dr.text((x + 14, y + s + 6), f"{meta['id']} · {meta['name']}", fill=(25, 25, 25), font=f1)
        dr.text((x + 14, y + s + 32), meta["frame"], fill=(90, 90, 90), font=f2)
    sheet.save(a.out, optimize=True)
    print(a.out)


if __name__ == "__main__":
    main()
