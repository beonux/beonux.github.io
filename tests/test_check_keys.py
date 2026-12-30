"""Tests for the check that compares our shortcuts with the keys of the desktop."""

import contextlib
import io
import runpy
import sys
import unittest
from unittest import mock

from support import ROOT, folder, load, write

keys = load("check_keys")
CONFIG = """binds {
    Mod+Space repeat=false hotkey-overlay-title="Launcher" { spawn "dms"; }
    Mod+H repeat=false hotkey-overlay-title="Put the window into the dock" { minimize-window; }
    Mod+Alt+Ctrl+Left hotkey-overlay-title="Move the window left" { move-column-left; }
    XF86AudioMute repeat=false { spawn "dms"; }
}"""
LISTED = {"desktop": {"Mod+Space": "Launcher"}, "elsewhere": {"Mod+R": ["content/mac.md"]}}


class TestNamedKeys(unittest.TestCase):
    """Read a shortcut however a page writes it."""

    def test_every_way_to_write_a_shortcut_is_read(self):
        """Signs, words, French, drawn keys, a table and a hard space all name the same keys."""
        for text, expected in (
            ("Press ⌘ + Space, type", ["Mod+Space"]),
            ("⌘ ou Windows + Espace, un nom", ["Mod+Space"]),
            ("⌥\u00a0⌘\u00a0+\u00a0E opens", ["Mod+Alt+E"]),
            ("⌘ + Maj + 4, tracez", ["Mod+Shift+4"]),
            ("⌥ ⌘ + left or right arrow:", ["Mod+Alt+Left", "Mod+Alt+Right"]),
            ("| `Ctrl + Super + Alt + ←` or `→` |", ["Mod+Alt+Ctrl+Left", "Mod+Alt+Ctrl+Right"]),
            ("<kbd>⌘</kbd> <kbd>[[home.key_shift]]</kbd><kbd>4</kbd>", ["Mod+Shift+4"]),
        ):
            self.assertEqual(list(keys.named_keys(text)), expected, text)

    def test_a_sign_that_is_only_explained_is_no_shortcut(self):
        """The line that says what a sign means, and a key of an app, name nothing."""
        for text in ("⌘ is the Windows key and ⌥ is Alt.", "Press Shift + Tab in the terminal"):
            self.assertEqual(list(keys.named_keys(text)), [], text)


class TestKeys(unittest.TestCase):
    """Refuse a shortcut that the desktop does not have."""

    def site(self, text):
        """Make a site of one page about Beonux and one about a Mac."""
        root = folder(self)
        write(root / "content/tour.md", text)
        write(root / "content/mac.md", "Hold ⌘ + R.")
        return root

    def test_a_known_key_passes_and_an_old_one_is_named(self):
        """Super and H once moved between windows, and a page may not say so any more."""
        self.assertEqual(list(keys.page_faults(self.site("⌘ + Space"), LISTED)), [])
        found = "".join(keys.page_faults(self.site("⌘ + Space or ⌘ + L"), LISTED))
        self.assertIn("content/tour.md: Mod+L is not a key of the desktop", found)

    def test_a_key_of_another_system_counts_on_its_own_page_only(self):
        """A Mac starts its recovery with a key that Beonux does not use."""
        self.assertIn("content/tour.md: Mod+R", "".join(keys.page_faults(self.site("⌘ + Space, ⌘ + R"), LISTED)))

    def test_a_listed_key_that_no_page_names_is_reported(self):
        """The list holds what the pages say, and nothing left over."""
        self.assertEqual(list(keys.page_faults(self.site("Nothing."), LISTED)), ["data/keys.toml: no page names Mod+Space"])

    def test_a_key_that_does_something_else_now_is_named(self):
        """The same key with another meaning is as wrong as a key that is gone."""
        self.assertEqual(list(keys.desktop_faults(LISTED, CONFIG)), [])
        listed = {"desktop": {"Mod+H": "Go to the window on the left", "Mod+L": "Go to the window on the right"}}
        found = "".join(keys.desktop_faults(listed, CONFIG))
        self.assertIn("Mod+H: the pages say “Go to the window on the left”, the desktop says “Put the window into the dock”", found)
        self.assertIn("the desktop says “nothing”", found)

    def test_the_command_reads_both_sides_and_stops_on_a_fault(self):
        """The same command runs on every build, and with the desktop's own file on GitHub."""
        root = self.site("⌘ + Space")
        write(root / "data/keys.toml", '[desktop]\n"Mod+Space" = "Launcher"\n[elsewhere]\n"Mod+R" = ["content/mac.md"]\n')
        write(root / "config.kdl", CONFIG)
        write(root / "empty.kdl", "")
        with mock.patch.object(keys, "ROOT", root), contextlib.redirect_stdout(io.StringIO()) as said:
            keys.main([])
            keys.main([str(root / "config.kdl")])
            with self.assertRaises(SystemExit):
                keys.main([str(root / "empty.kdl")])
        self.assertIn("read just now", said.getvalue())

    def test_our_own_pages_name_only_keys_of_the_desktop(self):
        """The command as the build runs it, on the pages as they are."""
        path = str(ROOT / "scripts/check_keys.py")
        with mock.patch.object(sys, "argv", [path]), contextlib.redirect_stdout(io.StringIO()) as said:
            runpy.run_path(path, run_name="__main__")
        self.assertIn("each a key of the desktop", said.getvalue())


if __name__ == "__main__":
    unittest.main()
