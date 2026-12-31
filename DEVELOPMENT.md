# Development (beonux.github.io)

Run `make lint` and `make check` before pushing. CI also runs `make verify-images` and `make verify-website`.

- **Interface text** lives in `i18n/en.toml` and `i18n/fr.toml`. Templates refer to it as `[[section.key]]`. The build fails when a key is missing from either file.
- **Images** are served from cloudcdn.pro. Keep the source under `images/` and refer to it by its published name, for example `system/desktop-dark-800-0.0.1.webp` for `images/system/desktop-dark-800.webp`. Publish it with `python3 scripts/cdn_assets.py stage <cloudcdn.pro>/clients/beonux/v1/images` before the site uses it. A published name never changes content: a changed image needs a new version.
- **Homepage questions** each carry a short answer in `content/index.md`. The build turns the visible text into the page's FAQ data.

See `AGENTS.md` for repository rules and versioning (`0.0.1` increments).

Edit styles in `styles/`. The build joins the files in name order into `_layouts/styles.css`, which is not committed. After adding a symbol to a page, run `uv run --no-project --with fonttools --with brotli python scripts/subset-fonts.py` if the font test reports it as missing.

`make tools` installs Lighthouse, axe and Wrangler from `tools/package-lock.json`.

## In a container

An editor that knows dev containers opens this repository with everything that `make build check release` needs. The image is Ubuntu 26.04, held by its checksum, and CI builds and uses it. The tests that look at the pages in a browser are not part of it, because Ubuntu has no Chromium package outside of Snap. CI runs them.
