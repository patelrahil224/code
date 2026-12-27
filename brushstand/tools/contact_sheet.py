#!/usr/bin/env python3
"""Tile the renders into gallery/brushstand-contact-sheet.jpg.

Rows: one per design and brand. Columns: 1 brush loaded, 1 brush empty,
2 brushes loaded, 2 brushes empty.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

COLL = Path(__file__).resolve().parent.parent
OUT = COLL.parent / "gallery" / "brushstand-contact-sheet.jpg"
T = 420
PAD = 44


def font(sz):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(f).exists():
            return ImageFont.truetype(f, sz)
    return ImageFont.load_default()


def main():
    import json
    slugs = [json.loads(m.read_text())["slug"] for m in sorted(COLL.glob("designs/*/meta.json"))]
    rows = [(d, b) for d in slugs for b in ("oralb", "sonicare")]
    cols = [("1", ""), ("1", "-empty"), ("2", ""), ("2", "-empty")]
    W, H = len(cols) * T, len(rows) * (T + PAD)
    sheet = Image.new("RGB", (W, H), (233, 230, 225))
    dr = ImageDraw.Draw(sheet)
    f = font(22)
    brand = {"oralb": "Oral-B 3757", "sonicare": "Sonicare HX6100"}
    for r, (d, b) in enumerate(rows):
        y = r * (T + PAD)
        for c, (n, suf) in enumerate(cols):
            p = COLL / "renders" / f"{d}-{b}-{n}{suf}.png"
            if p.exists():
                im = Image.open(p).convert("RGB").resize((T, T), Image.LANCZOS)
                sheet.paste(im, (c * T, y + PAD))
            else:
                dr.text((c * T + 20, y + PAD + T // 2), "missing", fill=(160, 0, 0), font=f)
            label = f"{d.upper()} · {brand[b]} · {n} brush{'es' if n == '2' else ''}{' (empty)' if suf else ''}"
            dr.text((c * T + 12, y + 10), label, fill=(60, 60, 60), font=font(15))
    OUT.parent.mkdir(exist_ok=True)
    sheet.save(OUT, quality=90)
    print(OUT)


if __name__ == "__main__":
    main()
