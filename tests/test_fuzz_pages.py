# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""The programs that read our pages and our JavaScript come to an end, whatever they are given."""

import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fuzz"))
import fuzz_pages_and_code as pages

ROOT = Path(__file__).resolve().parents[1]
MARKS = [
    "`",
    "```",
    '"',
    "'",
    "/*",
    "*/",
    "//",
    "${",
    "}",
    "{",
    "(",
    ")",
    "/",
    "|",
    "\n",
    "#",
    "\\",
    "\0",
    "\r",
    "=>",
    "if (",
    "[",
    ": ",
    "- ",
    "a",
    " ",
]


class FuzzPagesTests(unittest.TestCase):
    """What ClusterFuzzLite tries for minutes, tried here for a moment."""

    def test_every_kept_text_is_read_to_its_end(self):
        """Two of them made the reader of JavaScript stand still."""
        kept = sorted((ROOT / "fuzz/corpus/pages_and_code").iterdir())
        self.assertGreaterEqual(len(kept), 4)
        for path in kept:
            with self.subTest(path=path.name):
                pages.check(path.read_bytes())

    def test_a_thousand_random_texts_are_read_to_their_end(self):
        """The same ones on every run, so that a fault can be found again."""
        chance = random.Random(20261231)
        for _ in range(1000):
            pages.check("".join(chance.choices(MARKS, k=chance.randrange(60))).encode())
