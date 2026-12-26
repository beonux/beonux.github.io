"""Draw a plain open laptop around a screen capture. It is no real model and carries no brand."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BEZEL, CHIN, HINGE = 58, 120, 46
DECK = (5244, 3500)
DEPTH, SPREAD, LIP = 1010, 430, 74
METAL, WELL, KEY = (150, 152, 166), (52, 53, 66), (17, 18, 26)
UNIT, SPACE = 292, 26
ROWS = (
    (("esc", 1.5), *((f"F{n}", 1) for n in range(1, 13)), ("", 1.5)),
    (*((c, 1) for c in "`1234567890-="), ("backspace", 2)),
    (("tab", 1.5), *((c, 1) for c in "QWERTYUIOP[]"), ("\\", 1.5)),
    (("caps lock", 1.75), *((c, 1) for c in "ASDFGHJKL;'"), ("enter", 2.25)),
    (("shift", 2.25), *((c, 1) for c in "ZXCVBNM,./"), ("shift", 2.75)),
    (("ctrl", 1.25), ("fn", 1), ("super", 1.25), ("alt", 1.25), ("", 5.5), ("alt", 1.25), ("ctrl", 1.25),
     ("←", .75), ("↑↓", .75), ("→", .75)),
)


def key(draw, box, label, font):
    """Draw one key with a lit front edge and its label."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle((x0, y0 + 7, x1, y1 + 7), 30, fill=(78, 80, 98))
    draw.rounded_rectangle(box, 30, fill=KEY)
    draw.text(((x0 + x1) / 2, (y0 + y1) / 2), label, font=font, fill=(214, 215, 230), anchor="mm")


def keyboard(draw, left, top, typeface):
    """Lay out the rows. The up and down arrows share one place."""
    large, small = ImageFont.truetype(typeface, 104), ImageFont.truetype(typeface, 62)
    y = top
    for number, row in enumerate(ROWS):
        x, height = left, UNIT * (.62 if number == 0 else 1)
        for label, units in row:
            box = (x, y, x + units * UNIT - SPACE, y + height - SPACE)
            font = large if len(label) == 1 else small
            if label == "↑↓":
                middle = (box[1] + box[3]) / 2
                key(draw, (box[0], box[1], box[2], middle - 8), "↑", small)
                key(draw, (box[0], middle + 8, box[2], box[3]), "↓", small)
            else:
                key(draw, box, label, font)
            x += units * UNIT
        y += height
    return y


def deck(typeface):
    """Draw the keyboard half as seen from straight above."""
    shade = np.linspace(.80, 1.08, DECK[1])[:, None, None] * np.array(METAL)[None, None]
    flat = Image.fromarray(np.broadcast_to(shade, (DECK[1], DECK[0], 3)).clip(0, 255).astype("uint8"))
    draw = ImageDraw.Draw(flat)
    left, top = (DECK[0] - 15 * UNIT + SPACE) // 2, 250
    bottom = top + 5.62 * UNIT
    draw.rounded_rectangle((left - 30, top - 30, DECK[0] - left + 30, bottom + 8), 52, fill=WELL)
    keyboard(draw, left, top, typeface)
    for x in range(90, left - 90, 44):
        for y in range(top, int(bottom), 44):
            for side in (x, DECK[0] - x):
                draw.ellipse((side - 8, y - 8, side + 8, y + 8), fill=(84, 86, 100))
    pad = (DECK[0] // 2 - 1020, int(bottom) + 150, DECK[0] // 2 + 1020, DECK[1] - 170)
    draw.rounded_rectangle(pad, 60, fill=(158, 160, 174), outline=(112, 114, 130), width=9)
    return flat.convert("RGBA")


def tilt(flat, size):
    """Lean the flat drawing back so its near edge is wider than its far edge."""
    width, height = flat.size
    seen = ((SPREAD, 0), (size[0] - SPREAD, 0), (size[0], size[1]), (0, size[1]))
    drawn = ((0, 0), (width, 0), (width, height), (0, height))
    rows, target = [], []
    for (x, y), (u, v) in zip(seen, drawn, strict=True):
        rows += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        target += [u, v]
    terms = np.linalg.solve(np.array(rows, float), np.array(target, float))
    return flat.transform(size, Image.PERSPECTIVE, tuple(terms), Image.BICUBIC)


def lid(screen, rounded):
    """Put the capture in a thin black bezel with a camera, above a slim metal edge."""
    size = (screen.width + 2 * BEZEL, screen.height + BEZEL + CHIN)
    # The lower corners meet the hinge, so only the upper ones are round.
    shape = rounded((size[0], size[1] + 120), 120).crop((0, 0, *size))
    inner = rounded((size[0] - 16, size[1] + 120), 112).crop((0, 0, size[0] - 16, size[1] - 8))
    face = Image.new("RGBA", size)
    face.paste((*METAL, 255), (0, 0), shape)
    face.paste((9, 9, 15, 255), (8, 8), inner)
    face.paste(screen, (BEZEL, BEZEL), rounded(screen.size, 40))
    draw = ImageDraw.Draw(face)
    middle = size[0] // 2
    draw.ellipse((middle - 13, 20, middle + 13, 46), fill=(38, 40, 58))
    draw.ellipse((middle - 5, 28, middle + 5, 38), fill=(92, 98, 150))
    return face


def base(typeface, rounded):
    """Join the hinge, the tilted keyboard half and its front edge."""
    width = DECK[0] + 2 * SPREAD
    picture = Image.new("RGBA", (width, HINGE + DEPTH + LIP))
    edge = np.linspace(.74, .34, LIP + 60)[:, None, None] * np.array(METAL)[None, None]
    front = Image.fromarray(np.broadcast_to(edge, (LIP + 60, width, 3)).astype("uint8")).convert("RGBA")
    picture.paste(front, (0, HINGE + DEPTH - 60), rounded(front.size, 62))
    top = tilt(deck(typeface), (width, DEPTH))
    picture.alpha_composite(top, (0, HINGE))
    draw = ImageDraw.Draw(picture)
    draw.rectangle((SPREAD + 150, 0, width - SPREAD - 150, HINGE + 8), fill=(24, 24, 33))
    draw.line((0, HINGE + DEPTH, width, HINGE + DEPTH), fill=(214, 216, 228), width=7)
    notch = (width // 2 - 420, HINGE + DEPTH + 2, width // 2 + 420, HINGE + DEPTH + 34)
    draw.rounded_rectangle(notch, 16, fill=(70, 72, 86))
    glow = Image.new("RGBA", picture.size)
    ImageDraw.Draw(glow).rectangle((SPREAD, HINGE, width - SPREAD, HINGE + 70), fill=(10, 10, 20, 130))
    picture.alpha_composite(Image.composite(glow.filter(ImageFilter.GaussianBlur(30)), Image.new("RGBA", glow.size),
                                            picture.getchannel("A")))
    return picture
