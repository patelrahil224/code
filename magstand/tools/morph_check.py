#!/usr/bin/env python3
"""Morphological-box check: every design picks one listed option per
attribute, and no two designs share more than `max_shared` cells.
Exits 1 and names the pair and the shared cells on failure.

usage: python3 magstand/tools/morph_check.py [path/to/morph.json]
"""
import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def problems(box: dict) -> list[str]:
    out = []
    attrs, designs, lim = box["attributes"], box["designs"], box["max_shared"]
    if len(attrs) < 6:
        out.append(f"morph: {len(attrs)} attributes, need >= 6")
    for a, opts in attrs.items():
        if len(opts) < 5:
            out.append(f"morph: attribute {a} has {len(opts)} options, need >= 5")
    for d, cells in designs.items():
        for a in attrs:
            if cells.get(a) not in attrs[a]:
                out.append(f"morph: {d} has no valid option for {a} ({cells.get(a)!r})")
    for (d1, c1), (d2, c2) in itertools.combinations(designs.items(), 2):
        shared = [a for a in attrs if c1.get(a) == c2.get(a)]
        if len(shared) > lim:
            out.append(f"morph: {d1} and {d2} share {len(shared)} cells > {lim}: {shared}")
    return out


def main():
    f = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs" / "morph-magstand.json"
    box = json.loads(f.read_text())
    p = problems(box)
    for x in p:
        print("FAIL", x)
    if not p:
        n = len(box["designs"])
        worst = max(sum(c1[a] == c2[a] for a in box["attributes"])
                    for c1, c2 in itertools.combinations(box["designs"].values(), 2))
        print(f"pass morph: {n} designs, {len(box['attributes'])} attributes, most shared cells in a pair = {worst}")
    sys.exit(1 if p else 0)


if __name__ == "__main__":
    main()
