#!/usr/bin/env python3
"""Morphological-box diversity check: no two designs share more than MAX_SHARED cells.

usage: morph_check.py [docs/morph-flux.json]   (exit 1 on violation)
"""
import itertools
import json
import sys
from pathlib import Path

MAX_SHARED = 2
ROOT = Path(__file__).resolve().parents[2]


def check(box: dict, max_shared: int = MAX_SHARED) -> list[str]:
    attrs = list(box["attributes"])
    probs = []
    for a, opts in box["attributes"].items():
        if len(opts) < 5:
            probs.append(f"attribute '{a}' has {len(opts)} options (< 5)")
    if len(attrs) < 6:
        probs.append(f"only {len(attrs)} attributes (< 6)")
    for name, cells in box["designs"].items():
        if len(cells) != len(attrs):
            probs.append(f"{name}: {len(cells)} cells for {len(attrs)} attributes")
            continue
        for a, c in zip(attrs, cells):
            if c not in box["attributes"][a]:
                probs.append(f"{name}: '{c}' is not an option of '{a}'")
    for (n1, c1), (n2, c2) in itertools.combinations(box["designs"].items(), 2):
        shared = [f"{a}={x}" for a, x, y in zip(attrs, c1, c2) if x == y]
        if len(shared) > max_shared:
            probs.append(f"{n1} & {n2} share {len(shared)} cells (limit {max_shared}): {', '.join(shared)}")
    return probs


if __name__ == "__main__":
    f = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs" / "morph-flux.json"
    p = check(json.loads(f.read_text()))
    for x in p:
        print("MORPH:", x)
    print("morph check:", "FAIL" if p else f"ok ({len(json.loads(f.read_text())['designs'])} designs)")
    sys.exit(1 if p else 0)
