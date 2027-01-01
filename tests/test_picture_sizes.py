# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""A page keeps the right room free for a picture, so that nothing jumps when the picture arrives."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PICTURE = re.compile(
    r'<img[^>]*?src="https://cloudcdn\.pro/beonux/v1/images/([\w/-]+?(?:\[\[home\.row_suffix\]\])?)-0\.0\.1\.webp"[^>]*?width="(\d+)" height="(\d+)"'
)


def size(path: Path) -> tuple[int, int]:
    """Width and height of a WebP file, from its first bytes: the plain form, or the one with a header of its own."""
    head = path.read_bytes()[:30]
    if head[12:16] == b"VP8X":
        return int.from_bytes(head[24:27], "little") + 1, int.from_bytes(head[27:30], "little") + 1
    if head[12:16] != b"VP8 ":
        raise ValueError(f"{path.name} is no picture that we know how to read")
    return int.from_bytes(head[26:28], "little") & 0x3FFF, int.from_bytes(head[28:30], "little") & 0x3FFF


def app_pages() -> list[tuple[Path, dict[str, str]]]:
    """The pages that show the window of an app, with the words at their top."""
    pages = [
        (path, dict(re.findall(r'^(app_\w+): "(.*)"$', path.read_text(encoding="utf-8"), re.MULTILINE)))
        for path in (ROOT / "content").rglob("*.md")
    ]
    return [(path, words) for path, words in pages if "app_window" in words]


class TestPictureSizes(unittest.TestCase):
    """The sizes in our pages, against the files that we upload."""

    def test_an_app_page_names_the_width_of_its_window(self) -> None:
        """Light and dark have the same size, and the style has the shape of each width."""
        style = (ROOT / "styles/d-apps.css").read_text(encoding="utf-8")
        self.assertEqual(len(app_pages()), 8)
        for path, words in app_pages():
            for look in ("light", "dark"):
                with self.subTest(page=str(path.relative_to(ROOT)), look=look):
                    file = ROOT / "images/home" / f"{words['app_window']}-{look}{words['app_window_language']}.webp"
                    self.assertEqual((words["app_window_width"], "960"), tuple(map(str, size(file))))
                    self.assertIn(f'[width="{words["app_window_width"]}"] {{ --shape: {words["app_window_width"]} / 960; }}', style)

    def test_every_other_picture_has_the_shape_of_its_file(self) -> None:
        """A page may show a picture smaller than it is, but never in another shape. The opening has one name for two languages."""
        seen = 0
        for path in [*(ROOT / "content").rglob("*.md"), *(ROOT / "_layouts").rglob("*.html")]:
            found = PICTURE.findall(path.read_text(encoding="utf-8"))
            both = [(name.replace("[[home.row_suffix]]", tail), *shape) for name, *shape in found for tail in ("", "-fr")]
            for name, width, height in dict.fromkeys(both):
                file = ROOT / "images" / f"{name}.webp"
                if not file.is_file():
                    continue
                seen += 1
                with self.subTest(page=str(path.relative_to(ROOT)), picture=name):
                    real = size(file)
                    self.assertAlmostEqual(int(width) / int(height), real[0] / real[1], delta=0.01)
        self.assertGreater(seen, 50)

    def test_a_file_of_another_kind_is_refused(self) -> None:
        """The reader must not guess a size from bytes that mean something else."""
        with self.assertRaisesRegex(ValueError, "no picture that we know"):
            size(ROOT / "images/home/share.jpg")


if __name__ == "__main__":
    unittest.main()
