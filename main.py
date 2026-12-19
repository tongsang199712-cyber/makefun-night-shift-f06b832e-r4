"""Night Shift Operator: Retro-Futuristic Mission Patch — entry program.

Emits the bundled patch artwork as entry.png in the output directory.
Byte-identical output on every run.
"""

import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PATCH_FILE = os.path.join(ROOT, "assets", "entry.png")


def emit():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(PATCH_FILE, "rb") as handle:
        data = handle.read()
    with open(target, "wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    emit()
    sys.exit(0)
