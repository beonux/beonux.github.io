# 1. Images are served only from cloudcdn.pro

Status: accepted
Date: Recorded in the portfolio rules

## Context

Images on the site's own address tie every redesign to a site release and duplicate files other projects use.

## Decision

Every image address points to cloudcdn.pro. A published name never changes; a new picture gets a new name.

## Consequences

`make verify-images` compares each published file with its source. If the image host is down, pages keep their text and layout.
