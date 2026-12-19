"""Night Shift Operator: Retro-Futuristic Mission Patch — entry program.

Emits the bundled patch artwork as entry.png in the output directory.
Byte-identical output on every run.
"""

import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PATCH_FILE = os.path.join(ROOT, "assets", "entry.png")


def read_patch():
    """Load the bundled patch and confirm it is a real PNG."""
    with open(PATCH_FILE, "rb") as handle:
        data = handle.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("bundled patch is not a PNG: " + PATCH_FILE)
    return data


def emit():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    data = read_patch()
    with open(target, "wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    emit()
    written = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
    size = os.path.getsize(written)
    if size != os.path.getsize(PATCH_FILE):
        raise SystemExit("delivered patch size mismatch")
    print("wrote %s (%d bytes)" % (written, size))
    sys.exit(0)
