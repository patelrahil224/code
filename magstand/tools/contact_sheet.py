#!/usr/bin/env python3
"""Tile the renders into gallery/magstand-contact-sheet.jpg.
One row per design: phone (portrait), landscape, empty.

usage: python3 magstand/tools/contact_sheet.py [--out path] [--views phone landscape empty]
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

COLL = Path(__file__).resolve().parent.parent
T, PAD = 440, 46


def font(sz, bold=True):
    f = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(f, sz) if Path(f).exists() else ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(COLL.parent / "gallery" / "magstand-contact-sheet.jpg"))
    ap.add_argument("--views", nargs="*", default=["phone", "landscape", "empty"])
    ap.add_argument("--no-labels", action="store_true")
    a = ap.parse_args()
    ds = [d for d in sorted((COLL / "designs").iterdir()) if (d / "meta.json").exists()]
    W, H = len(a.views) * T, len(ds) * (T + PAD)
    sheet = Image.new("RGB", (W, H), (233, 230, 225))
    dr = ImageDraw.Draw(sheet)
    for r, d in enumerate(ds):
        meta = json.loads((d / "meta.json").read_text())
        y = r * (T + PAD)
        label = f"{d.name[:2]} · {meta['title']}: {meta['frame'][0].lower()}{meta['frame'][1:]}"
        if not a.no_labels:
            dr.text((12, y + 12), label, fill=(55, 55, 55), font=font(20))
        else:
            dr.text((12, y + 12), f"{chr(65 + r)}", fill=(55, 55, 55), font=font(22))
        for c, v in enumerate(a.views):
            p = COLL / "renders" / f"{d.name}-{v}.png"
            if p.exists():
                sheet.paste(Image.open(p).convert("RGB").resize((T, T), Image.LANCZOS), (c * T, y + PAD))
            else:
                dr.text((c * T + 20, y + PAD + T // 2), "missing", fill=(160, 0, 0), font=font(18))
    Path(a.out).parent.mkdir(exist_ok=True)
    sheet.save(a.out, quality=88)
    print(a.out)


if __name__ == "__main__":
    main()
