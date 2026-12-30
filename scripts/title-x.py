"""Cut the x of titles out of Beonux Display, using fontTools and Brotli.

Usage: title-x.py path/to/beonux-fonts/fonts/web/beonux-display.woff2
"""

import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

# X, x, and both with a dot or two dots above. Titles use weight 600.
LETTERS = [0x58, 0x78, 0x1E8A, 0x1E8B, 0x1E8C, 0x1E8D]
WEIGHT = 600

font = TTFont(sys.argv[1], recalcTimestamp=False)
options = subset.Options()
options.layout_features = []
options.name_IDs = [0, 1, 2, 13, 14]
subsetter = subset.Subsetter(options=options)
subsetter.populate(unicodes=LETTERS)
subsetter.subset(font)
font = instantiateVariableFont(font, {"wght": WEIGHT})
font.flavor = "woff2"
font.save(Path(__file__).resolve().parents[1] / "fonts/beonux-display-x.woff2")
