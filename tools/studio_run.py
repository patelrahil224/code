"""Start tools/studio.py with whichever Blender is available."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

STUDIO = str(Path(__file__).resolve().parent / "studio.py")


def studio_cmd() -> list[str]:
    """Blender as the `bpy` module of some Python (BPY_PYTHON, or this one), else the binary."""
    exe = os.environ.get("BPY_PYTHON")
    if not exe and importlib.util.find_spec("bpy"):
        exe = sys.executable
    return [exe, STUDIO] if exe else ["blender", "-b", "--factory-startup", "-P", STUDIO, "--"]


def run_scene(scene: dict) -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        sj = Path(tmp) / "scene.json"
        sj.write_text(json.dumps(scene))
        r = subprocess.run([*studio_cmd(), str(sj)], capture_output=True, text=True)
    if r.returncode != 0 or not all(Path(s["out"]).exists() for s in scene["shots"]):
        print(r.stdout[-3000:], r.stderr[-3000:])
        return False
    return True
