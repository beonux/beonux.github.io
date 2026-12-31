# Development (beonux.github.io)

Run `make lint test coverage` before pushing. CI runs the same on every push, with `python3 scripts/bench.py since HEAD^`. On a pull request it also runs `make verify-images` and `make verify-website`.

- **Interface text** lives in `i18n/en.toml` and `i18n/fr.toml`. Templates refer to it as `[[section.key]]`. The build fails when a key is missing from either file.
- **Images** are served from cloudcdn.pro. Keep the source under `images/` and refer to it by its published name, for example `system/desktop-dark-800-0.0.1.webp` for `images/system/desktop-dark-800.webp`. Publish it with `python3 scripts/cdn_assets.py stage <cloudcdn.pro>/clients/beonux/v1/images` before the site uses it. A published name never changes content: a changed image needs a new version.
- **Homepage questions** each carry a short answer in `content/index.md`. The build turns the visible text into the page's FAQ data.

See `AGENTS.md` for repository rules and versioning (`0.0.1` increments).

Edit styles in `styles/`. The build joins the files in name order into `_layouts/styles.css`, which is not committed. After adding a symbol to a page, run `uv run --no-project --with fonttools --with brotli python scripts/subset-fonts.py` if the font test reports it as missing.

`make tools` installs Lighthouse, axe and Wrangler from `tools/package-lock.json`.

## What the checks cover

CI runs every check on Ubuntu, and the tests on a Mac too. The result is a folder of files that is the same wherever it is made, and Cloudflare serves it. What differs between computers is the browser, so CI looks at each page in Chrome at several widths. No check looks at them in Firefox or Safari. A person went through them in Safari, as `docs/ACCESSIBILITY-RECORD.md` says.

`scripts/check_complexity.py` measures the Python code. `scripts/check_js.py` holds the JavaScript to the same limits. It reads the language itself, because Node.js brings no program that does. Code that it cannot read is a fault.

## In a container

An editor that knows dev containers opens this repository with everything that `make check-files release` needs. The image is Ubuntu 26.04, held by its checksum, and CI builds and uses it. The tests that look at the pages in a browser are not part of it, because Ubuntu has no Chromium package outside of Snap. CI runs them.
