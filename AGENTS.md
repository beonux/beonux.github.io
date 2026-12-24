# Beonux Website (`beonux.github.io` / `beonux.com`) Agent Instructions

Until the January 1, 2027 launch merge to `origin/main`, keep all release work on `feat/v0.0.1`. Do not increment the release version or merge the launch PR before then.

This repository follows `sebastienrousseau/standards`.
- **Versioning:** Starts at `0.0.1` and increments by `0.0.1`.
- **Branching:** Work on `feat/v<next-version>`; never commit directly to `main`.
- **Build:** Compiled via `ssg build -f ssg.toml` (`make build` / `make check`).
