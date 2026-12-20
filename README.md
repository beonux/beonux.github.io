<!-- SPDX-License-Identifier: MIT -->

<p align="center">
  <img src="images/beonux-org-avatar.png" alt="beonux.github.io logo" width="128" />
</p>

<h1 align="center">beonux.github.io</h1>

<p align="center">
  Official website for Beonux OS (beonux.com), compiled with Static Site Generator (ssg) and the saas theme, featuring product tour, ISO downloads, security posture, and Press Kit.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux.github.io/ci.yml?branch=feat%2Fv0.0.1&style=for-the-badge&logo=github" alt="CI Build" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-4349C8.svg?style=for-the-badge" alt="License: MIT" height="28" /></a>
  <img src="https://img.shields.io/badge/SSG-v0.0.77%2B-9CA2FF.svg?style=for-the-badge" alt="SSG" height="28" />
</p>

---

## Quick Start

```bash
make build
make preview
```

## Structure

- `content/`: Markdown pages (`index.md`, `platform.md`, `solutions.md`, `pricing.md`, `press.md`, `contact.md`, `404.md`)
- `_layouts/`: `saas` theme HTML templates & styles
- `images/`: Beonux desktop tour GIF, screenshots, wallpapers, and plain `b` marks
- `ssg.toml`: Site, i18n, agentic discovery (`llms.txt`, `agents.txt`), and Cloudflare edge headers config

## License

Licensed under the [MIT License](LICENSE).
