# 10. Diagrams are drawn before publishing, in light and dark

Status: accepted
Date: 2026-12-27

## Context

DIAGRAM-STANDARD.md, in release v0.0.27 of the standards, asks for icon cards, a caption, a legend, a list of terms and 7:1 contrast in both themes. The owner wants this in 0.0.1. Mermaid in the browser would add a large script, a looser content policy and a slower page. cloudcdn.pro refuses the embedded HTML that Mermaid writes.

## Decision

The source stays Mermaid text in each page. `scripts/render-diagrams.py` lets Mermaid place each diagram, then draws it as two small SVG files, one per theme. The page shows the one that fits the theme, and it changes with the theme switch. The build adds the caption, the legend and the terms from the text below each diagram.

## Consequences

Readers load 3 to 5 KB per diagram and no script. The words in a drawing cannot be selected, so each picture carries them as its text alternative. A changed diagram gets a new file name, and must be on cloudcdn.pro before the site can ship.
