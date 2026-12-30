"""One number, 1.618, gives the spaces and the sizes of titles on the website."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PHI = 1.618
# Two steps are one golden ratio. The styles write three decimals.
STEPS = [PHI ** (step / 2) for step in range(-8, 13)]
ROUNDED = 0.0015
# The four sites share the header and the opening, whose places check_fit.py measures. They change together or not at all.
SHARED = re.compile(
    r"header|masthead|opening|machines|brand|\bnav\b|\.btn|menu|\.stage-|\.window|hero|prologue|intro-actions|\.motion|\.press\b"
)
SPACE = re.compile(r"(?<![\w-])((?:margin|padding|gap|row-gap|column-gap|font-size)[a-z-]*|--gap|--section-y)\s*:\s*([^;{}]+)")
SIZE = re.compile(r"(?<![\w.-])-?(\d*\.?\d+)(?:rem|em)\b")
# Text below this size is set for reading, and never made smaller to fit the scale.
SMALL_TEXT = 1.2


def sizes(value: str) -> list[float]:
    """The sizes that a rule sets. In a clamp these are the ends, and a sum follows from the window."""
    parts = re.split(r"(clamp\([^()]*\))", value)
    ends = [end for part in parts if part.startswith("clamp(") for end in (part[6:-1].split(",")[0], part[6:-1].split(",")[-1])]
    plain = [part for part in parts if not re.search(r"clamp\(|calc\(|min\(|max\(", part)]
    return [float(size) for text in ends + plain for size in SIZE.findall(text)]


def off_the_scale(css: str) -> list[str]:
    """Each space or title size that is no step of the scale, with its rule."""
    css, found = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL), []
    for match in SPACE.finditer(css):
        selector = re.split(r"[{};]", css[: css.rfind("{", 0, match.start())])[-1].strip()
        for size in sizes(match[2]):
            fits = size == 0 or any(abs(step - size) <= ROUNDED * max(1, size) for step in STEPS)
            if not (fits or SHARED.search(selector) or ("font-size" in match[1] and size < SMALL_TEXT)):
                found.append(f"{selector} {{ {match[1]}: {size:g} }}")
    return found


class TestGoldenRatio(unittest.TestCase):
    """The styles against the powers of the golden ratio."""

    def test_every_space_and_title_is_a_step_of_the_golden_ratio(self) -> None:
        """All styles for the screen. Paper has its own sizes in z-print.css."""
        for path in sorted((ROOT / "styles").glob("[1-9]*.css")):
            with self.subTest(path=path.name):
                self.assertEqual(off_the_scale(path.read_text(encoding="utf-8")), [])

    def test_a_space_beside_the_scale_is_named_with_its_rule(self) -> None:
        """Also at the end of a clamp. What the sites share, small text and sums are left alone."""
        self.assertEqual(off_the_scale(".card { gap: 1.5rem; margin: 0 1.618rem }"), [".card { gap: 1.5 }"])
        self.assertEqual(off_the_scale(".card { padding: clamp(1rem, 5vw, 3rem) }"), [".card { padding: 3 }"])
        for css in (".site-header { gap: 1.5rem }", ".note { font-size: 0.9rem }", ".a { margin: calc(1.5rem + 1px) }"):
            with self.subTest(css=css):
                self.assertEqual(off_the_scale(css), [])


if __name__ == "__main__":
    unittest.main()
