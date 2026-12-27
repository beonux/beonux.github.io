# 3. The site runs on Cloudflare Workers static assets

Status: accepted
Date: Recorded in the portfolio rules

## Context

GitHub Pages cannot set response headers.

## Decision

One Worker serves the preview and one serves beonux.com. Both are defined in `wrangler.jsonc`.

## Consequences

GitHub Pages is not a fallback: the owner had the old site unpublished on 2026-12-27, before launch (D21). To go back, redeploy an earlier Worker version. The owner holds the deploy token.
