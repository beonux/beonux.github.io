# 13. Set security headers in the repository

Status: accepted
Date: 2026-12-29

## Context

The website standard asks for the security headers in a Cloudflare zone rule. This site sets them in `assets/worker-headers`, which the build publishes as `_headers`.

## Decision

The headers stay in the repository, for this site, the handbook and the press room. The owner receives a proposal to change the standard.

## Consequences

A change to a header is reviewed, tested and undone like any other change. No header may also be set in the zone. Until the standard changes, this is a recorded exception to its section 2.
