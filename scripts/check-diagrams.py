"""Check that every diagram follows DIAGRAM-STANDARD.md of the pinned standards."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KINDS = ("flowchart TB", "flowchart LR", "sequenceDiagram", "stateDiagram-v2", "erDiagram", "xychart-beta")
BLOCK = re.compile(r"^```mermaid\n(.*?)^```\n(.*?)(?=^#|^```|\Z)", re.MULTILINE | re.DOTALL)
SKIPPED = {"build", "node_modules", "public", "target"}
DRAWN = re.compile(r"[┌┐┘╔╗╚╝]|\+-{2,}\+")
PARTS = {"en": ("Legend:", "Terms & units:"), "fr": ("Légende :", "Termes et unités :")}


def faults(text, language="en"):
    """Name what is wrong with the diagrams of one page."""
    blocks = BLOCK.findall(text)
    for number, (diagram, below) in enumerate(blocks, 1):
        if not re.sub(r"\A%%\{.*\}%%\n", "", diagram).startswith(KINDS):
            yield f"diagram {number} is not a kind the standard names"
        if "stroke-dasharray" in diagram:
            yield f"diagram {number} has a dashed border"
        for part in (f"Figure {number}. ", *PARTS[language]):
            if part not in below:
                yield f"diagram {number} lacks '{part.strip()}' below it"
    if text.count("```mermaid") != len(blocks):
        yield "a diagram has no end"
    if DRAWN.search(text):
        yield "a box is drawn with characters; use Mermaid"


def pages():
    """List the Markdown files of the repository, without tools and built output."""
    for page in sorted(ROOT.rglob("*.md")):
        folders = page.relative_to(ROOT).parts[:-1]
        if not any(part in SKIPPED or part.startswith(".") for part in folders):
            yield page.relative_to(ROOT)


def main():
    """Check the pinned release, then every page."""
    if not re.fullmatch(r"v\d+\.\d+\.\d+\n[0-9a-f]{40}\n", (ROOT / ".standards-version").read_text()):
        raise SystemExit(".standards-version needs a release and its commit")
    found = [
        f"{page}: {fault}"
        for page in pages()
        for fault in faults((ROOT / page).read_text(), "fr" if page.parts[:2] == ("content", "fr") else "en")
    ]
    if found:
        raise SystemExit("\n".join(found))


if __name__ == "__main__":
    main()
