# Beonux Website (`beonux.github.io` / `beonux.com`) Agent Instructions

Until the launch merge to `origin/main`, keep all release work on `feat/v0.0.1`. The launch waits for the signed Beonux image and has no date (`docs/adr/0011-hold-the-launch-for-the-signed-image.md`). Do not increment the release version, and do not merge the launch PR until the owner says so.

This repository follows `sebastienrousseau/standards`.
- **Versioning:** Starts at `0.0.1` and increments by `0.0.1`.
- **Branching:** Work on `feat/v<next-version>`; never commit directly to `main`.
- **Build:** Compiled via `ssg build -f ssg.toml` (`make build` / `make check`).
