# Architecture: Beonux Official Website (`beonux.github.io`)

## Overview

`beonux/beonux.github.io` provides the Bilingual EN/FR static website built with `ssg`, 10/10 quality gate enforcement, and readability/layout verification.
Every build, test, formal proof, and supply-chain verification step executes
deterministically with zero unapproved third-party dependencies.

## System Boundaries

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 48, "rankSpacing": 76}}}%%
flowchart TB
    SRC["<b>Sources</b><br/>Pages, styles and scripts"]:::ingress
    TEST["<b>Tests and fuzzing</b><br/>tests/ and fuzz/"]:::security
    PAGE["<b>Page checks</b><br/>Browser, axe and Lighthouse"]:::security
    LEAN["<b>Release certificate</b><br/>Lean must accept it"]:::security
    PACK["<b>Tested website</b><br/>One package, one checksum"]:::storage
    LIVE["<b>Cloudflare Workers</b><br/>Preview, or production"]:::control
    SRC --> TEST
    SRC --> PAGE
    TEST --> LEAN
    PAGE --> LEAN
    LEAN --> PACK
    PACK --> LIVE
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. From source to live site - tests and page checks run on every pull
request, Lean must accept the results, and only that package is deployed.

**Legend:** blue is what goes in, green is a check, grey is what is kept, amber
is what serves the site. A solid line shows the order.

**Terms & units:** axe: a program that tests accessibility. Fuzzing: running code
on made-up input to find faults. Lean: a language in which a program checks a
proof. Lighthouse: a program that scores the speed of a page. Checksum: a
fingerprint of a file.

## Core Components

- **Domain Boundary:** Markdown content sources, static site generator templates, generated HTML/CSP assets, and Cloudflare Workers static asset deployment.
- **Formal Specification (`proofs/BeonuxSiteProofs`):** Lean 4.37.1 proofs
  verifying version monotonicity, 6-locale i18n totality, domain invariants,
  and formal security properties (`Security.lean`) with zero `sorry`/`admit`/`axiom`.
- **Fuzzing (`fuzz/`):** ClusterFuzzLite targets with deterministic seed corpora
  for continuous PR and batch fuzzing.
- **Report messages (`scripts/i18n_catalog.py`):** Messages for the checks in six
  locales, with verified placeholder parity. The website itself is in English and
  French only.
- **Interface text (`i18n/`, `scripts/site_messages.py`):** One catalogue per
  site language. The build fills `[[section.key]]` placeholders in the templates
  and rejects catalogues whose keys differ.
- **Images (`images/`, `scripts/cdn_assets.py`):** Sources stay here. Visitors
  load versioned copies from cloudcdn.pro, and CI compares the two before a deploy.
- **Supply Chain & Observability (`scripts/sbom.py`, `scripts/observability.py`):**
  Deterministic SPDX 2.3 JSON SBOM generation, REUSE 3.3 licensing metadata, and
  structured `beonux.telemetry.v1` JSON output.

## Key Engineering Invariants

1. **Hermetic & Reproducible:** Repeated builds and SBOM generations produce
   byte-identical outputs.
2. **Fail Safe:** Every state transition validates inputs and digests before
   mutating persistent state.
3. **Zero Listening Ports:** No runtime component opens an unauthenticated
   network listener.
4. **100% Verification Discipline:** Automated tests, formal proofs, fuzzing,
   linting and benchmarks run as blocking CI gates. CI measures each change
   against the version before it, on one computer. `make bench` compares with
   the record of the maintainer's computer, and shows a slow drift.
