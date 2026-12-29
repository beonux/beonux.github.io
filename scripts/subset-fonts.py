"""Rebuild the small, first-visit EN/FR webfonts using fontTools and Brotli."""
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

# The styles use weights 400 to 800, standard shaping and fixed-width figures. Alternates stay in the full fonts.
WEIGHTS = (400, 800)
FEATURES = [*subset.Options().layout_features, "tnum"]

directory = Path(__file__).resolve().parents[1] / "fonts"
for name in ("beonux-sans", "beonux-sans-italic", "beonux-sans-caption", "beonux-sans-compact", "beonux-sans-mono"):
    font = TTFont(directory / (name + ".woff2"), recalcTimestamp=False)
    options = subset.Options()
    options.layout_features = FEATURES
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(unicodes=list(range(256)) + list(range(0x300, 0x370)) +
                       list(range(0x2000, 0x2070)) + [0x152, 0x153, 0x178, 0x20ac, 0x2122, 0x2190, 0x2192, 0x2193, 0x2197, 0x2212, 0x2318, 0x2325] +
                       [0x1c5, 0x1e8a, 0x1e8b, 0x1e8c, 0x1e8d])
    subsetter.subset(font)
    if "fvar" in font:
        font = instantiateVariableFont(font, {"wght": WEIGHTS})
    font.flavor = "woff2"
    font.save(directory / (name + "-latin.woff2"))
