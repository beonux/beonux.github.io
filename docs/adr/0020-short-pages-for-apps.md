# 20. Keep the pages of apps short

Status: accepted
Date: 2026-12-31

## Context

The release check asks for five paragraphs and 150 words on every page. The pages about one app or part have 110 to 153 words. The list of all parts has about 2,000 words, but only four paragraphs, because it is a list. None of these pages had met the check, which ran on the signed branch only.

## Decision

The owner chose to keep them short. A page about one app or part needs 100 words. The list of all parts needs four paragraphs. Every other page keeps the old limits.

## Consequences

`proofs/BeonuxSiteProofs/Website.lean` holds both limits, and `tests/test_page_contract.py` checks them at each build. CI now runs the whole release check on night branches too, so that a new kind of page meets the rules on the day it is written.
