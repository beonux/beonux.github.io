# 21. Show one quiet page before the launch

Status: accepted
Date: 2026-12-31

## Context

[Decision 11](0011-hold-the-launch-for-the-signed-image.md) holds the website until the signed image is ready. beonux.com sends every visitor to another website until then. The owner wanted something of Beonux to be public at midnight, with the download announced as coming soon.

## Decision

beonux.com may show one page in English and French before the launch. It has the name, one sentence, "Coming soon" and a link to follow new versions. It makes no other claim and names no date. The owner publishes it from their own computer, then switches off the redirect. The website itself stays held, and decision 11 still applies to it.

## Consequences

`main` stays as it is, because its rules ask for the checks of the whole website. The page uses the Worker `beonux-website`, and the website replaces it on launch day. Any other address of beonux.com shows the same page with the status 404. The files are in `/tmp/beonux.github.io/quiet-page` on the owner's computer and are not part of this repository.
