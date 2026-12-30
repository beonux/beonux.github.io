"""Fill the [[section.key]] placeholders in rendered pages from the i18n catalogues."""

import re
import tomllib
from pathlib import Path

CATALOGUES = Path(__file__).resolve().parents[1] / "i18n"
PLACEHOLDER = re.compile(r"\[\[([a-z0-9_]+)\.([a-z0-9_]+)\]\]")


def load_messages(directory=CATALOGUES):
    """Read each language file, rejecting any that lacks or adds a key."""
    messages = {path.stem: tomllib.loads(path.read_text()) for path in sorted(directory.glob("*.toml"))}
    expected = message_keys(messages["en"])
    for language, catalogue in messages.items():
        if difference := message_keys(catalogue) ^ expected:
            raise ValueError(f"{language} catalogue differs from English: {sorted(difference)}")
    return messages


def message_keys(catalogue):
    """List every section.key pair in a catalogue."""
    return {f"{section}.{key}" for section, entries in catalogue.items() for key in entries}


def fill_messages(html, catalogue):
    """Replace every placeholder. An unknown key fails the build."""
    return PLACEHOLDER.sub(lambda match: catalogue[match[1]][match[2]], html)
