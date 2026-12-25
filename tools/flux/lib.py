"""Shared constants for the FLUX tools, parsed from lib/wallart.scad (single source)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIB = ROOT / "lib" / "wallart.scad"
DESIGNS = ROOT / "designs" / "flux"


def constants(path: Path = LIB) -> dict:
    out = {}
    for m in re.finditer(r"^([A-Z][A-Z0-9_]*)\s*=\s*(-?[\d.]+)\s*;", path.read_text(), re.M):
        out[m.group(1)] = float(m.group(2))
    return out


C = constants()
assert abs(C["KH_MIN_T"] - (C["KH_LIP"] + C["KH_CAV"] + C["KH_SKIN"])) < 1e-9, "KH_MIN_T out of sync"
assert C["KH_LIP"] + C["KH_CAV"] > C["SCREW_GAP"] + C["SCREW_HEAD_H"] and C["SCREW_GAP"] > C["KH_LIP"] and C["KH_HEAD_D"] > C["SCREW_HEAD_D"] and C["KH_SLOT"] > C["SCREW_D"]
