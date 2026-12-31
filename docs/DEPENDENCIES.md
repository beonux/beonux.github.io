<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# What comes from other people

Nothing on this list reaches a reader, or a computer that runs Beonux. It helps us to make and check the work.

## Packages

The lock files hold 227 packages. `dependency-baseline.json` keeps that number and `make check` holds it. It may only get smaller, and a new package needs the owner's yes by name.

| Package | Where it is fixed | Why it is here |
| --- | --- | --- |
| `axe-core` | `tools/package-lock.json` | Finds faults of accessibility on each page in a real browser. Approved by the owner on 31 December 2026, in the form of the beonux-core session. |
| `lighthouse` | `tools/package-lock.json` | Measures every finished page three times as a phone: speed, accessibility and search basics. It brings most of the packages. Approved by the owner on 31 December 2026, in the form of the beonux-core session. |
| `wrangler` | `tools/package-lock.json` | Publishes on Cloudflare. Cloudflare may change the interface behind it, so our own tool would break. Approved by the owner on 29 December 2026. |
| `reuse` | `.github/reuse.txt` | Checks in CI that every file names its licence. Approved by the owner by name; the list with its checksums on 31 December 2026. |
| `chardet` | `.github/reuse.txt` | Tells `reuse` in which letters a file is written. Approved by the owner by name. |
| `attrs` | `.github/reuse.txt` | Holds the settings of `reuse`. |
| `boolean.py` | `.github/reuse.txt` | Reads “and” and “or” in the name of a licence, for `license-expression`. |
| `charset-normalizer` | `.github/reuse.txt` | `reuse` can use it in place of `chardet`; fixed so that no other version comes in. |
| `click` | `.github/reuse.txt` | Reads the options of `reuse`. |
| `jinja2` | `.github/reuse.txt` | Writes the reports of `reuse`. |
| `license-expression` | `.github/reuse.txt` | Reads names such as `MIT OR Apache-2.0`. |
| `markupsafe` | `.github/reuse.txt` | Needed by `jinja2`. |
| `python-debian` | `.github/reuse.txt` | Reads the older form of a licence list. |
| `python-magic` | `.github/reuse.txt` | Tells text from pictures. |
| `tomlkit` | `.github/reuse.txt` | Reads `REUSE.toml`. |

## Programs

| Program | Why it is here |
| --- | --- |
| ssg | Builds the pages. Our own generator, from crates.io. |
| ruff | Checks the style and complexity of the Python code. Needs no other package. |
| Google Chrome or Chromium | Opens the finished pages for the checks of layout, touch and contrast. |
| Node.js and npm | Run the packages of `tools/`. |
| fontTools | Cuts the fonts down to the letters in use. Only when a font changes. |
| Mermaid CLI | Draws the diagrams of the pages. Only when a diagram changes. |
| Lean | Proves the rules of the release certificate. |
| curl and gh | Ask GitHub for the keys of the desktop, the downloads and the last result. |

Python itself comes with its standard library, and our programs use nothing else but fontTools.

## GitHub Actions

Each one is fixed to a commit, and Dependabot proposes newer ones.

| Action | Why it is here |
| --- | --- |
| `actions/attest-build-provenance` | Signs who built the files of a release. |
| `actions/checkout` | Brings the code of the commit into the job. |
| `actions/download-artifact` | Takes that package in the job that publishes it. |
| `actions/upload-artifact` | Hands the tested package from one job to the next. |
| `github/codeql-action/analyze` | Ends that search and reports. |
| `github/codeql-action/init` | Starts the search for faults in the code. |
| `github/codeql-action/upload-sarif` | Shows the findings of the fuzzers and of Scorecard on GitHub. |
| `google/clusterfuzzlite/actions/build_fuzzers` | Builds the fuzzers of `fuzz/`. |
| `google/clusterfuzzlite/actions/run_fuzzers` | Runs them on each pull request and every night. |
| `jdx/mise-action` | Installs `ssg` and `ruff` in the versions of `mise.toml`. |
| `leanprover/lean-action` | Checks the proof of the release certificate. |
| `ossf/scorecard-action` | Measures how the repository is kept, from outside. |

## For fuzzing only

The fuzzers run on the Python image of OSS-Fuzz, fixed by its digest, with Atheris. Both are approved for every repository of the owner.

## For the container only

`.devcontainer/` starts from the official image `ubuntu:26.04`, held by its checksum. The owner approved it on 30 December 2026. It adds `build-essential`, `ca-certificates`, `git`, `make`, `python3`, `rustup` from Ubuntu, and builds `ssg` with them. Nothing of it is in a release.
