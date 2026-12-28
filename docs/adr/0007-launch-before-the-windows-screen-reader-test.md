# 7. Launch before the Windows screen reader test

Status: accepted; the launch date was dropped by [decision 11](0011-hold-the-launch-for-the-signed-image.md)
Date: 2026-12-27

## Context

The plan asked for six tasks to pass before launch in VoiceOver with Safari, NVDA with Firefox, Safari Reader and Firefox Reader View, in English and French. They pass with VoiceOver and Safari Reader. NVDA runs only on Windows and has not been tried. Axe reports no violation on any page.

## Decision

The site launches on 1 January 2027 without the NVDA test. The test follows after launch.

## Consequences

A fault that only NVDA users meet could be public until then. The [accessibility record](../ACCESSIBILITY-RECORD.md) says what nobody has tested. Plan item P0.7 stays open, in release 0.0.2, until NVDA with Firefox and Firefox Reader View pass.
