# Architecture: Beonux Official Website (`beonux.github.io`)

## Overview

`beonux/beonux.github.io` provides the Bilingual EN/FR static website built with `ssg`, 10/10 quality gate enforcement, and readability/layout verification.
Every build, test, formal proof, and supply-chain verification step executes
deterministically with zero unapproved third-party dependencies.

## System Boundaries

```mermaid
flowchart TD
    SRC["Repository Sources & Configs"] --> TEST["Unit & Automation Tests (100% Coverage Gate)"]
    SRC --> LEAN["Lean 4 Kernel Proofs (proofs/)"]
    SRC --> FUZZ["ClusterFuzzLite Fuzzers (fuzz/)"]
    SRC --> SBOM["SPDX 2.3 SBOM & SHA-256 Manifest"]
    TEST --> TELE["beonux.telemetry.v1 JSON"]
    LEAN --> TELE
    FUZZ --> TELE
    SBOM --> TELE
    TELE --> CI["SHA-Pinned CI, CodeQL & OpenSSF Scorecard"]
```

## Core Components

- **Domain Boundary:** Markdown content sources, static site generator templates, generated HTML/CSP assets, and Cloudflare Workers static asset deployment.
- **Formal Specification (`proofs/BeonuxSiteProofs`):** Lean 4.37.1 proofs
  verifying version monotonicity, 6-locale i18n totality, domain invariants,
  and formal security properties (`Security.lean`) with zero `sorry`/`admit`/`axiom`.
- **Fuzzing (`fuzz/`):** ClusterFuzzLite targets with deterministic seed corpora
  for continuous PR and batch fuzzing.
- **Localization (`scripts/i18n_catalog.py` or `src/i18n.rs`):** Zero-dependency
  6-locale catalog (`en-GB` default, `en-US`, `fr-FR`, `de-DE`, `es-ES`, `ja-JP`)
  with verified placeholder parity.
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
   linting, and benchmarks run as blocking CI gates.
