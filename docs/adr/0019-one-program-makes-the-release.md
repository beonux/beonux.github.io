<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# 19. One program makes the release

Status: accepted
Written down: 2026-12-31

## Context

A release is made on one day, and that day is the worst one for finding out that a file is missing. A list of commands in a workflow can only be tried by releasing.

## Decision

`scripts/release.py` makes every file of a release. `make release` runs it on any computer, and the workflow runs the same program. It packs the last commit, unpacks it in an empty folder and builds from there. It does this twice and compares every byte. Nothing is sent by it.

A signed tag makes a draft, and the owner publishes it. The tag has to name the version of the files, and all checks of its commit have to be green.

## Consequences

A file that nobody committed is found on the day it is forgotten. Everyone can make the same files and compare them with ours. Two steps cannot be rehearsed, because they need a tag: the signature that says who built the files, and the draft.
