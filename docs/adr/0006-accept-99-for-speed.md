# 6. The speed rule accepts a score of 99

Status: accepted
Date: 2026-12-26

## Context

The release check asked for a Lighthouse performance score of 100 in two of three runs. On GitHub's machines, with images from cloudcdn.pro, the homepages and the French Intel Mac page score 99 or 100 depending on the run. Their main picture appears in 1.9 to 2.2 seconds, which Google rates as good.

## Decision

Two of three runs must score 99 or more. The other limits stay: no run below 95, the main picture within 2.5 seconds, layout shift within 0.1 and blocking time within 200 ms.

## Consequences

A page can lose one point without stopping a release. A page that scores 98 twice still stops it.
