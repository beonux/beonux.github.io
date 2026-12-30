# 9. Large titles show the cut x, and text shows a whole one

Status: accepted
Date: 2026-12-27

## Context

The cut in the x belongs to titles. Beonux Display draws it, but its small web copy is 32 KB. With it, the homepage scored 98 for speed in 12 of 12 runs, and the rule asks for 99.

## Decision

Large titles take only the x from Beonux Display, a file under 1 KB. Every other letter stays Beonux Sans. Section labels of 20 pixels keep the whole x, because the gaps are too fine at that size.

## Consequences

The homepage scored 99 in 9 of 9 runs. The widths match, so no text moves. When Beonux Display changes its x, `scripts/title-x.py` rebuilds the file. The other letters of a title do not carry the finer curves of Beonux Display.
