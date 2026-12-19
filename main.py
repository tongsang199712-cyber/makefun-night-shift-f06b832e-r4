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


def punch_up_patch(image):
    """Deepen the night backdrop and sharpen the patch artwork.

    The badge lives or dies at thumbnail size: a contrast and saturation
    lift makes the orange sunburst and radar-scope eyes glow, deepening
    the navy field around the circle pushes the patch forward, and an
    unsharp pass crisps the ring lettering and stitch ticks.
    """
    from PIL import Image, ImageEnhance, ImageFilter

    boosted = ImageEnhance.Contrast(image).enhance(1.08)
    boosted = ImageEnhance.Color(boosted).enhance(1.16)
    boosted = ImageEnhance.Brightness(boosted).enhance(1.01)

    # Deepen the darkest navy tones so the circular patch pops forward.
    boosted = boosted.point(lambda v: int(v * 0.92) if v < 70 else v)

    return boosted.filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=2))


def _sparkle(draw, cx, cy, radius, colour):
    """Draw one four-point star sparkle."""
    points = [
        (cx, cy - radius),
        (cx + radius * 0.22, cy - radius * 0.22),
        (cx + radius, cy),
        (cx + radius * 0.22, cy + radius * 0.22),
        (cx, cy + radius),
        (cx - radius * 0.22, cy + radius * 0.22),
        (cx - radius, cy),
        (cx - radius * 0.22, cy - radius * 0.22),
    ]
    draw.polygon(points, fill=colour)


def add_night_sky(image):
    """Give the patch a night sky to sit in.

    A soft teal halo glows behind the circular badge so it lifts off the
    navy field, and a scatter of four-point sparkles and pin stars fills
    the empty corners — the operator is on watch while the stars are out.
    Positions are fixed fractions of the canvas, so output stays
    byte-identical on every run.
    """
    from PIL import Image, ImageDraw, ImageFilter

    width, height = image.size
    cx, cy = width / 2, height / 2
    patch_radius = width * 0.485

    glow = Image.new("RGB", (width, height), (0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    glow_draw.ellipse(
        [cx - patch_radius - 14, cy - patch_radius - 14,
         cx + patch_radius + 14, cy + patch_radius + 14],
        outline=(24, 130, 140),
        width=16,
    )
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    lit = Image.blend(image, Image.blend(image, glow, 0.55), 0.35)

    draw = ImageDraw.Draw(lit)
    cream = (245, 238, 210)
    teal = (110, 210, 205)
    gold = (250, 190, 80)
    sparkles = [
        (0.065, 0.075, 17, cream), (0.135, 0.045, 9, teal),
        (0.935, 0.065, 15, cream), (0.865, 0.040, 8, gold),
        (0.060, 0.925, 14, teal), (0.140, 0.960, 8, cream),
        (0.940, 0.930, 16, gold), (0.870, 0.965, 9, cream),
        (0.040, 0.480, 8, cream), (0.960, 0.470, 8, teal),
    ]
    for fx, fy, radius, colour in sparkles:
        _sparkle(draw, width * fx, height * fy, radius, colour)
    pin_stars = [
        (0.100, 0.150), (0.030, 0.260), (0.905, 0.155), (0.970, 0.270),
        (0.035, 0.740), (0.105, 0.855), (0.965, 0.735), (0.900, 0.850),
        (0.205, 0.030), (0.795, 0.028), (0.200, 0.975), (0.800, 0.972),
    ]
    for fx, fy in pin_stars:
        x, y = width * fx, height * fy
        draw.ellipse([x - 2.5, y - 2.5, x + 2.5, y + 2.5], fill=cream)
    return lit


def emit():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    try:
        from PIL import Image

        picture = Image.open(PATCH_FILE).convert("RGB")
        add_night_sky(punch_up_patch(picture)).save(target, "PNG")
    except ImportError:
        # Pillow unavailable: ship the bundled patch untouched.
        data = read_patch()
        with open(target, "wb") as handle:
            handle.write(data)


if __name__ == "__main__":
    emit()
    written = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
    size = os.path.getsize(written)
    if size == 0:
        raise SystemExit("delivered patch is empty")
    print("wrote %s (%d bytes)" % (written, size))
    sys.exit(0)
