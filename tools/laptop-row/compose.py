#!/usr/bin/env python3
"""Continue the Beonux window row past the screen, from real captures.

    compose.py CAPTURES FONT OUTPUT    needs Pillow and NumPy
"""
import sys
from pathlib import Path

import laptop
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SCREEN = (5120, 2880)
GAP, RADIUS = 42, 49
LEFT, TOP = -2560, -330
CANVAS = (10240, 4740)
WIDTHS = (960, 1280, 2048, 3200)


def rounded(size, radius):
    """Draw a smooth rounded mask at twice the size, then reduce it."""
    mask = Image.new("L", (size[0] * 2, size[1] * 2))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] * 2 - 1, size[1] * 2 - 1), radius * 2, fill=255)
    return mask.resize(size, Image.LANCZOS)


def locate(screen, window):
    """Find where the middle window sits in the screen by lining up its brightest text."""
    pixels = np.asarray(screen.convert("L"), float)
    text = np.asarray(window.convert("L"), float)[150:900:3, 60:1700:3] > 120
    spots = ((x, y) for y in range(120, 220) for x in range(1300, 1325))
    return max(spots, key=lambda p: pixels[p[1] + 150:p[1] + 900:3, p[0] + 60:p[0] + 1700:3][text].mean())


def shadow(canvas, position, mask, strength, blur):
    """Lay a soft shadow, blurred at an eighth of the size to keep it quick."""
    layer = Image.new("RGBA", CANVAS)
    layer.paste((8, 8, 20, strength), position, mask)
    small = layer.resize((CANVAS[0] // 8, CANVAS[1] // 8)).filter(ImageFilter.GaussianBlur(blur))
    canvas.alpha_composite(small.resize(CANVAS))


def place(canvas, picture, position, mask):
    """Paste a picture through its mask, on top of what is there."""
    layer = Image.new("RGBA", CANVAS)
    layer.paste(picture, position, mask)
    canvas.alpha_composite(layer)


def window_row(windows, corner):
    """Set the neighbours at the desktop's own spacing and fade the far ends."""
    row, size = Image.new("RGBA", CANVAS), windows[0].size
    mask, outline = rounded(size, RADIUS), rounded((size[0] + 8, size[1] + 8), RADIUS + 4)
    for index in (0, 1, 3, 4):
        x, y = corner[0] + (index - 2) * (size[0] + GAP) - LEFT, corner[1] - TOP
        shadow(row, (x, y + 40), mask, 110, 9)
        place(row, (92, 93, 122, 255), (x - 4, y - 4), outline)
        face = Image.new("RGBA", size, (17, 17, 30, 255))
        face.alpha_composite(windows[index])
        place(row, face, (x, y), mask)
    pixels, across = np.asarray(row).copy(), np.arange(CANVAS[0]) + LEFT
    outside = np.maximum(-across, across - SCREEN[0]).clip(0)
    fade = np.clip((-LEFT - outside) / 900, 0, 1)
    pixels[..., 3] = (pixels[..., 3] * (fade * fade * (3 - 2 * fade))).astype("uint8")
    return Image.fromarray(pixels)


def main(captures, typeface, output):
    """Compose the picture and save it at each published width."""
    screen = Image.open(captures / "dscreen.png").convert("RGBA")
    windows = [Image.open(captures / f"d{number}.png").convert("RGBA") for number in range(1, 6)]
    picture = window_row(windows, locate(screen, windows[2]))
    lid, base = laptop.lid(screen, rounded), laptop.base(typeface, rounded)
    corner = (-laptop.BEZEL - LEFT, -laptop.BEZEL - TOP)
    under = (corner[0] - laptop.SPREAD, corner[1] + lid.height)
    shadow(picture, (corner[0], corner[1] + 50), lid.getchannel("A"), 150, 11)
    shadow(picture, (under[0], under[1] + 90), base.getchannel("A"), 190, 10)
    picture.alpha_composite(base, under)
    picture.alpha_composite(lid, corner)
    output.mkdir(exist_ok=True)
    for width in WIDTHS:
        size = (width, round(CANVAS[1] * width / CANVAS[0]))
        picture.resize(size, Image.LANCZOS).save(output / f"laptop-row-{width}.webp", quality=86, method=6)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]))
