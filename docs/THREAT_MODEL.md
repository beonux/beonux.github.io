# Threat Model: Beonux Official Website (`beonux.github.io`)

## Scope and Trust Boundaries

The website is made of finished pages. It has no accounts, no forms and no database, so there is little to steal. The danger is a page that shows something false, or a download that is not ours.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 48, "rankSpacing": 76}}}%%
flowchart TB
    EXT["<b>Input not trusted</b><br/>Files and downloads"]:::ingress
    READ["<b>Strict reading</b><br/>Refuses the unknown"]:::security
    CORE["<b>The build</b><br/>Rules checked in Lean"]:::control
    CI["<b>CI</b><br/>Actions pinned to a commit"]:::control
    OUT["<b>Tested website</b><br/>Files and their checksums"]:::storage
    EXT --> READ
    READ --> CORE
    CORE --> OUT
    CI -.-> OUT
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. Where trust begins - input is read strictly before the build uses it,
and CI checks the result.

**Legend:** blue is what is not trusted, green is a check, amber is what does the
work, grey is what is kept. A solid line is the way of the data, a dotted line is
a check from outside.

**Terms & units:** CI: continuous integration, the checks GitHub runs. Lean: a
language in which a program checks a proof. Pinned: fixed to one exact version by
its commit.

## What could go wrong, and what stops it

| What could happen | What stops it | Where to see it |
| :--- | :--- | :--- |
| A page runs a script that we did not write | The page allows scripts from its own address only, and none inside the page | `_layouts/base.html`, the line `Content-Security-Policy` |
| A search word is taken for code | No script of ours writes HTML from text, so it stays text | The scripts hold no `innerHTML` |
| A link leads somewhere else than it says, or nowhere | Every link between our own pages is followed after each build. Addresses outside are not asked for | `scripts/check_page_links.py` |
| A download is not the file that we made | The page names the checksum and the key, and says how to check both | `content/release.md` |
| A page says something false about another product | Each such statement names its source and the day it was read. After 90 days it has to be read again, or the check stops | `data/claims.toml`, `scripts/check-claims.py` |
| A tool of the build is replaced | Each action and each package is fixed to a commit or a checksum, and their number may only get smaller | `docs/DEPENDENCIES.md` |
| Someone changes our work under our name | The owner signs what enters a release branch, and the public keys are in the repository | [Check who signed it](VERIFYING.md) |
| A job of GitHub does more than it has to | Each job names its rights, and reads only unless it says why | `.github/workflows/` |
| The files of a release are not those of the source | They are made twice from the packed source and compared, and GitHub signs who built them | `scripts/release.py` |
| A broken file stops our programs | Fuzzers try random input, and each input that once failed runs in the tests | `fuzz/` |

## What this does not cover

Cloudflare delivers the pages. Somebody who gets into that account can change what readers see, and the source would not show it. We have not asked anybody from outside to test this repository.

## Vulnerability Disclosure

Security vulnerabilities MUST be reported privately via GitHub Private
Vulnerability Reporting as documented in [SECURITY.md](../SECURITY.md).
