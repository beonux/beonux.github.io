# 11. Hold the launch until the signed image is ready

Status: accepted
Date: 2026-12-28

## Context

[Decision 2](0002-launch-on-1-january.md) set the launch for 1 January 2027. The website is ready, but Beonux has no signed image. On that date a visitor would find a site with nothing to download. The owner was asked whether the website should wait, even if that means missing 1 January.

## Decision

The website waits for the signed image. The launch has no date. It happens when the image is published and the pages offer it. The version stays 0.0.1.

## Consequences

Plan item P1.1, the real download, now comes before launch and belongs to release 0.0.1. All work stays on `feat/v0.0.1`, and pull request 7 is not merged until the owner says so. beonux.com keeps its redirect until then. The preview stays available and hidden from search engines. No page or document promises a launch date.
