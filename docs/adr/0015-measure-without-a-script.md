# 15. Measure visits without a script

Status: accepted
Date: 2026-12-29

## Context

The privacy page says the site carries no tracking script. The project still needs to know whether people find it and whether it is fast for them.

## Decision

Use Google Search Console, public field speed data and Cloudflare's own totals. Add no analytics script.

## Consequences

The privacy page stays true. The project cannot see what one visitor does, and small numbers may be missing from the public speed data.
