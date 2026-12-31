#!/usr/bin/env python3
"""Every command that a page shows is one that the programs know.

    check_snippets.py [NAME=COMMAND ...]

Looked at are the shell blocks and the commands between backticks of every page
at the root and in docs/, but for the list of changes, which also tells of what is gone. COMMAND prints what the program NAME knows, such as its
help. A NAME that is given twice knows what both print. No command of a page is
run: some of them change a computer.

A line of `make` has to name a target of the Makefile. A program whose
help shows [WORD] takes any word, so only its options are looked at.
"""

import re
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAST = "CHANGELOG.md"
WORD = re.compile(r"-{0,2}[a-z][a-z-]*")
FREE = "[WORD]"


def commands(text: str) -> list[tuple[int, str]]:
    """The commands of a page, each with its line."""
    found, block = [], None
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            block = line.strip("` ") if block is None else None
        elif block == "sh":
            found.append((number, line))
        elif block is None:
            found += [(number, code) for code in re.findall(r"`([^`]+)`", line)]
    return found


def known(arguments: list[str]) -> dict[str, set[str]]:
    """The words that each program prints about itself."""
    words: dict[str, set[str]] = {}
    for argument in arguments:
        name, _, command = argument.partition("=")
        said = subprocess.run(shlex.split(command), cwd=ROOT, capture_output=True, text=True, check=True).stdout
        words.setdefault(name, set()).update(WORD.findall(said))
        words[name].update({FREE} & set(re.findall(r"\[\w+\]", said)))
    return words


def asked(rest: list[str]) -> list[str]:
    """The commands and options among the words after a program."""
    # What follows -e is the command of another program. A path or a number is up to the person.
    own = rest[: rest.index("-e") + 1] if "-e" in rest else rest
    return [word for word in (word.partition("=")[0] for word in own) if WORD.fullmatch(word)]


def fault(line: str, programs: dict[str, set[str]]) -> str:
    """What is wrong with one command, or nothing."""
    try:
        words = shlex.split(line, comments=True)
    except ValueError:
        return "is not a whole command"
    name, *rest = words[words[:1] == ["sudo"] :] or [""]
    name = name.rpartition("/")[2]
    if name == "make":
        rest = [word for word in rest if "=" not in word]
    knows = programs.get(name)
    if knows is None:
        return ""
    lost = [word for word in asked(rest) if word not in knows and (word.startswith("-") or FREE not in knows)]
    return f"{name} does not know {', '.join(lost)}" if lost else ""


def main() -> int:
    """Look at each page that is there, and name each command that is not known."""
    programs = known(sys.argv[1:])
    makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
    programs["make"] = set(re.findall(r"^([a-z][a-z-]*):", makefile, re.MULTILINE))
    seen, faults = 0, []
    for page in sorted(path for path in [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md")] if path.name != PAST):
        for number, line in commands(page.read_text(encoding="utf-8")):
            seen += 1
            said = fault(line, programs)
            faults += [f"{page.relative_to(ROOT)}:{number}: {said}"] if said else []
    print("\n".join(faults) or f"commands on the pages: {seen} looked at, all known")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
