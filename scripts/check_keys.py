"""Hold every shortcut the pages name to the keys of the desktop itself.

`data/keys.toml` lists each key the pages name, with what the desktop's config.kdl says it does.
Without an argument the pages are compared with that list. With the path of a config.kdl, the list
is compared with the desktop too, so a key that moves there is found here.
"""

import html
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ("content/**/*.md", "i18n/*.toml", "_layouts/index.html")
HELD = {"⌘": "Mod", "Super": "Mod", "⌥": "Alt", "Alt": "Alt", "Option": "Alt", "Ctrl": "Ctrl", "Shift": "Shift", "Maj": "Shift"}
ORDER = ("Mod", "Alt", "Ctrl", "Shift")
PRESSED = {
    "Space": "Space",
    "Espace": "Space",
    "Enter": "Return",
    "Entrée": "Return",
    "Escape": "Escape",
    "Échap": "Escape",
    "←": "Left",
    "→": "Right",
    "left or right arrow": "Left Right",
    "flèche gauche ou droite": "Left Right",
    "← or →": "Left Right",
    "← ou →": "Left Right",
}
NAMES = "|".join(sorted(HELD, key=len, reverse=True))
CHORD = re.compile(rf"(?:(?:{NAMES})(?: (?:or|ou) Windows)? ?\+? ?)+\+ ({'|'.join(sorted(PRESSED, key=len, reverse=True))}|[\w←→]+)")
BIND = re.compile(r'^\s*((?:\w+\+)+\w+)\s[^{\n]*?hotkey-overlay-title="([^"]+)"', re.MULTILINE)


def plain(text):
    """Write pressed keys, drawn or in code marks, as one line of words joined by a plus."""
    text = re.sub(r"\[\[[\w.]*key_shift\]\]", "Shift", html.unescape(text)).replace("`", "")
    text = re.sub(r"</kbd>\s*<kbd>", " + ", text)
    return re.sub(r"\s+", " ", re.sub(r"</?kbd>", "", text))


def written(held, pressed):
    """Spell one key as the list does, whatever order its page uses."""
    return "+".join([name for name in ORDER if name in held] + [pressed])


def named_keys(text):
    """List the shortcuts of the desktop that one page names."""
    for match in CHORD.finditer(plain(text)):
        words = match[0].rsplit("+ ", 1)[0]
        held = {HELD[name] for name in re.findall(NAMES, words)}
        if "Mod" in held:
            for pressed in PRESSED.get(match[1], match[1]).split():
                yield written(held, pressed)


def desktop_keys(config):
    """Read each key of a config.kdl, and what it does."""
    found = {}
    for chord, title in BIND.findall(config):
        *held, pressed = chord.split("+")
        found[written(held, pressed)] = title
    return found


def page_faults(root, listed):
    """Name a shortcut that is not in the list, and one in the list that no page names."""
    seen = set()
    for page in sorted(path for pattern in SOURCES for path in root.glob(pattern)):
        name = str(page.relative_to(root))
        for key in named_keys(page.read_text()):
            if name in listed["elsewhere"].get(key, []):
                continue
            seen.add(key)
            if key not in listed["desktop"]:
                yield f"{name}: {key} is not a key of the desktop in data/keys.toml"
    for key in listed["desktop"].keys() - seen:
        yield f"data/keys.toml: no page names {key}"


def desktop_faults(listed, config):
    """Name each listed key that the desktop has given up, or uses for something else."""
    real = desktop_keys(config)
    for key, title in listed["desktop"].items():
        if real.get(key) != title:
            yield f"{key}: the pages say “{title}”, the desktop says “{real.get(key, 'nothing')}”"


def main(arguments):
    """Stop the build on any fault."""
    listed = tomllib.loads((ROOT / "data/keys.toml").read_text())
    found = list(page_faults(ROOT, listed))
    for path in arguments:
        found += desktop_faults(listed, Path(path).read_text())
    if found:
        raise SystemExit("\n".join(found))
    print(f"[keys] {len(listed['desktop'])} shortcuts, each a key of the desktop{', read just now' if arguments else ''}.")


if __name__ == "__main__":
    main(sys.argv[1:])
