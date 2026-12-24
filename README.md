<!-- SPDX-License-Identifier: MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">beonux.github.io</h1>

<p align="center">
  Explore the Beonux desktop, choose a build for your computer and see how the system keeps your files separate.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux.github.io/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/beonux.github.io/tree/main"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-4349C8?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/beonux.github.io"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/beonux.github.io?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg?style=for-the-badge" alt="License: MIT" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/ssg%200.0.77-93450a.svg?style=for-the-badge&amp;logo=linux" alt="ssg 0.0.77" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-0.0.1.gif" alt="Beonux Shell on niri. Open the launcher and control centre, then switch from Dusk to Porcelain." width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install)
- [Requirements](#requirements)
- [Quick Start](#quick-start)

**The beonux.github.io ecosystem**

- [The beonux.github.io ecosystem](#the-beonuxgithubio-ecosystem)

**Desktop reference**

- [Capabilities at a glance](#capabilities-at-a-glance)
- [Ecosystem comparison](#ecosystem-comparison)
- [Benchmarks](#benchmarks)
- [Features](#features)
- [Configuration](#configuration)
- [Examples](#examples)

**Operational**

- [When not to use beonux.github.io](#when-not-to-use-beonuxgithubio)
- [Development](#development)
- [Security](#security)
- [Documentation](#documentation)
- [Stability guarantees](#stability-guarantees)
- [License](#license)

---

## Install

Visit the [desktop tour](https://github.com/beonux/beonux-shell/tree/main#see-it-in-action) to see Beonux in use. To build the website locally, clone this repository.

```sh
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux.github.io.git
cd beonux.github.io
```

---

## Requirements

Use Git, Make, Python 3 and the `ssg` static site generator. The local preview has been tested with ssg 0.0.77. Check `ssg --version` before building.

---

## Quick Start

```sh
make check
python3 -m http.server 8000 --directory public --bind 127.0.0.1
```

Visit [the local home page](http://127.0.0.1:8000/). Follow the live USB route, read the hardware notes and open the press page. Stop the server with Ctrl+C.

---

## The beonux.github.io ecosystem

Start with the [Beonux website](https://beonux.github.io/) for a desktop tour, or read the [live USB guide](https://github.com/beonux/beonux-iso/blob/main/docs/LIVE-ISO.md) to try it on your hardware.

| Area | Repository | What you’ll find |
| --- | --- | --- |
| Discover | [beonux.github.io](https://github.com/beonux/beonux.github.io) | Explore the website and see how the desktop works. |
| Discover | [beonux-wiki](https://github.com/beonux/beonux-wiki) | Read the handbook, from the first boot to troubleshooting. |
| Install | [beonux-iso](https://github.com/beonux/beonux-iso) | Build live USB media and try the desktop. |
| Install | [beonux-src](https://github.com/beonux/beonux-src) | Inspect the CachyOS image, CPU profiles and verified system files. |
| Install | [beonux-calamares](https://github.com/beonux/beonux-calamares) | Find the configuration and themes for the graphical installer. |
| Desktop | [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | See the Beonux boot splash. |
| Desktop | [beonux-shell](https://github.com/beonux/beonux-shell) | Explore the panel, launcher and controls for the niri desktop. |
| Desktop | [beonux-icons](https://github.com/beonux/beonux-icons) | Browse the icons for the Dusk and Porcelain themes. |
| Desktop | [beonux-settings](https://github.com/beonux/beonux-settings) | Find the default shortcuts, terminal settings and session configuration. |
| Maintenance | [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Check for an update, try it once and choose which system to keep. |
| Maintenance | [beonux-recovery](https://github.com/beonux/beonux-recovery) | Inspect the EFI recovery tools for boot slots and Btrfs snapshots. |
| Project | [beonux-press](https://github.com/beonux/beonux-press) | Find screenshots, artwork and notes for reviewers. |
| Project | [.github](https://github.com/beonux/.github) | Visit the organization profile and find the community guidelines. |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Website | Preview the tour and follow the build guides | Source preview |
| Live USB | Try the desktop before choosing a disk | Preview |
| Desktop | Find an app or switch between Dusk and Porcelain | Recorded on niri |
| Press kit | Check a claim before publishing it | Review material |

---

## Ecosystem comparison

| Project | Start here for | What you get | What you need |
| :--- | :---: | :---: | :---: |
| Tour | Seeing the workflow | Recorded desktop | A browser |
| Build guide | Trying the preview | ISO source and checks | Linux build host |
| Press kit | Reporting on Beonux | Dated facts and artwork | A verified version |

See [the comparison](docs/COMPARISON.md) for the evidence and limits.

---

## Benchmarks

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Desktop tour | 3840 × 2160 GIF | Six views of Beonux Shell |

See [how to measure it](docs/BENCHMARKS.md).

---

## Features

### Give your windows room

Open a terminal with **Super + Enter** and your files with **Super + E**. Niri places Kitty and Yazi in neighbouring columns. Open another app and the strip extends sideways. Your first two windows keep their width. Move left with **Super + H**, right with **Super + L**, or take in the whole workspace with **Super + Tab**.

Use **Super + A** for the control centre. In **Settings → Appearance → Theme & colors**, choose Dusk for a dark room or Porcelain for daylight. Contrast, transparency and motion have separate switches.

### Keep the tools you like

Save a trusted AppImage in `~/Applications`. Check the publisher’s signature or checksum, give the file permission to run and open it. Apps that follow XDG conventions keep preferences in `~/.config` and data in `~/.local/share`. Each app decides which paths it uses. An AppImage runs with your permissions.

For development, the image recipe includes Distrobox and Podman. Create an Arch environment, then use pacman inside it. You can also review and build AUR packages there. The container shares your home directory by default. Treat its packages as software with access to your files.

### Post-quantum protection for SSH

When you connect to a compatible server, the SSH client prefers `mlkem768x25519-sha256`. It combines ML-KEM-768 with X25519 to help protect recorded sessions against future decryption. Older servers can negotiate a fallback, including a classical exchange. Check the negotiated algorithm on a real connection before relying on it. This policy covers SSH key exchange. It makes no promise about disk encryption, web traffic or every app.

[How OpenSSH handles post-quantum key agreement](https://www.openssh.com/pq.html)

---

## Configuration

Edit [site metadata](ssg.toml), [the home page](content/index.md) and [page layouts](_layouts/). The generated `public/` directory is disposable. Check [the download guide](content/pricing.md) against the actual release feed.

---

## Examples

Preview changes with `make build`. Inspect `public/index.html` and `public/press/index.html`, then follow each call to action using just the keyboard. Check the site in both colour schemes on a narrow screen as well as a large display.

---

## When not to use beonux.github.io

This repository builds the public website. It cannot create an ISO, sign an image or provision an installed system.

---

## Development

```sh
make check
```

Run `make check` and inspect the generated home page, press page, sitemap and robots file. The [desktop recording notes](https://github.com/beonux/beonux-shell/tree/main/docs/DEMO.md) describe the capture. Check resolution with `magick identify` on the downloaded GIF. It measures image dimensions, not interactive frame rate.

---

## Security

Use the release project for downloads. Before linking a disk image, check its origin and the matching verification instructions. Keep credentials and private review notes out of generated pages.

Use [beonux.github.io security policy](SECURITY.md) for vulnerability reports. Keep sensitive findings out of public issues.

---

## Documentation

- [Platform overview](content/platform.md)
- [Use cases](content/solutions.md)
- [Press page](content/press.md)
- [Contributing](CONTRIBUTING.md)
- [Desktop tour and full-size screenshots](https://github.com/beonux/beonux-shell/tree/main#see-it-in-action)
- [Beonux organisation](https://github.com/beonux)

---

## Stability guarantees

The v0.0.1 preview describes work in progress. Site publication and operating system releases have separate schedules.

---

## License

The [MIT licence](LICENSE) covers this repository’s original work. The [Beonux Icons licence](https://github.com/beonux/beonux-icons/blob/main/LICENSE) sets separate terms for artwork. Third-party assets retain their own notices.
