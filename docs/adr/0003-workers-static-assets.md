# 3. The site runs on Cloudflare Workers static assets

Status: accepted
Date: Recorded in the portfolio rules

## Context

GitHub Pages cannot set response headers.

## Decision

One Worker serves the preview and one serves beonux.com. Both are defined in `wrangler.jsonc`.

## Consequences

GitHub Pages stays as the fallback until one release has shipped. The owner holds the deploy token.
