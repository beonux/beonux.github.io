<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">beonux.github.io</h1>

<p align="center">
  The source of <a href="https://beonux.com/">beonux.com</a>, in English and French: see the desktop, find out if your computer can run it, and try it from a USB stick.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux.github.io/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/beonux.github.io/tree/feat/v0.0.1"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-3E429A?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/beonux.github.io"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/beonux.github.io?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://www.bestpractices.dev/projects/19080"><img src="https://img.shields.io/cii/percentage/19080?style=for-the-badge&amp;label=OpenSSF%20Best%20Practices&amp;logo=openssf" alt="OpenSSF Best Practices" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg?style=for-the-badge" alt="License: MIT OR Apache-2.0" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/ssg%200.0.77-93450a.svg?style=for-the-badge&amp;logo=rust" alt="ssg 0.0.77" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-1200-0.0.1.webp" alt="The Beonux desktop: the launcher and the control centre open, then the look changes from dark to light. Recorded before Beonux had its own window manager." width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): clone the source
- [Requirements](#requirements): the tools that build the site
- [Quick Start](#quick-start): build, check and open it on your computer

**The beonux.github.io ecosystem**

- [The beonux.github.io ecosystem](#the-beonuxgithubio-ecosystem): every Beonux repository and what it is for

**Website reference**

- [Capabilities at a glance](#capabilities-at-a-glance): what the site offers today
- [Ecosystem comparison](#ecosystem-comparison): which Beonux site answers which question
- [Benchmarks](#benchmarks): what is checked, and on what
- [Features](#features): the pages, the pictures and the evidence
- [Configuration](#configuration): where to change what
- [Examples](#examples): change a page and check it

**Operational**

- [When not to use beonux.github.io](#when-not-to-use-beonuxgithubio): what this repository cannot do
- [Development](#development): the commands, one by one
- [Security](#security): how to report a problem
- [Documentation](#documentation): guides, records and decisions
- [Stability guarantees](#stability-guarantees): what may still change
- [License](#license)

---

## Install

```sh
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux.github.io.git
cd beonux.github.io
```

---

## Requirements

- Git and Make
- Python 3.11 or newer, with its standard library only
- [`ssg`](https://crates.io/crates/ssg) 0.0.77, the site generator (`cargo install ssg --locked`)
- Google Chrome or Chromium, for the checks that open every page

---

## Quick Start

```sh
make check
python3 -m http.server 8000 --directory public --bind 127.0.0.1
```

Open [the local home page](http://127.0.0.1:8000/). Stop the server with Ctrl + C. Pictures and films come from cloudcdn.pro, so new ones show only after they are published there.

---

## The beonux.github.io ecosystem

Start with the [Beonux website](https://beonux.com/) for a tour of the desktop, or read the [USB guide](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md) to try it on your computer.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [beonux.github.io](https://github.com/beonux/beonux.github.io) | The website, beonux.com. | Discover |
| [beonux-wiki](https://github.com/beonux/beonux-wiki) | The handbook, from the first start to troubleshooting. | Discover |
| [beonux-typography](https://github.com/beonux/beonux-typography) | How Beonux uses type, as a website in English and French. | Discover |
| [beonux-core](https://github.com/beonux/beonux-core) | The system image, its installer and its image tests. | Install |
| [beonux-mac](https://github.com/beonux/beonux-mac) | A Mac app that puts Beonux beside macOS. In preparation. | Install |
| [beonux-iso](https://github.com/beonux/beonux-iso) | The earlier builder of a live USB key. Archived: beonux-core does this now. | Install |
| [beonux-calamares](https://github.com/beonux/beonux-calamares) | The earlier graphical installer. Archived: beonux-core does this now. | Install |
| [beonux-shell](https://github.com/beonux/beonux-shell) | The top bar, dock, launcher, control centre and lock screen. | Desktop |
| [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | The window manager of Beonux, and a Mac app with the same layout. | Desktop |
| [beonux-settings](https://github.com/beonux/beonux-settings) | System Settings, one app for every setting. | Desktop |
| [beonux-ai](https://github.com/beonux/beonux-ai) | The offline assistant, off until you turn it on. | Desktop |
| [beonux-fonts](https://github.com/beonux/beonux-fonts) | Beonux Sans, its terminal cut, and fonts for other languages. | Desktop |
| [beonux-icons](https://github.com/beonux/beonux-icons) | The icons, for light and dark. | Desktop |
| [beonux-wallpapers](https://github.com/beonux/beonux-wallpapers) | The wallpapers, each for light and dark. | Desktop |
| [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | The picture while the computer starts. | Desktop |
| [beonux-common](https://github.com/beonux/beonux-common) | The code that the Beonux apps share. In preparation. | Apps |
| [beonux-preview](https://github.com/beonux/beonux-preview) | Pictures and PDF files. In preparation. | Apps |
| [beonux-video](https://github.com/beonux/beonux-video) | Video Player. In preparation. | Apps |
| [beonux-music](https://github.com/beonux/beonux-music) | Audio Player. In preparation. | Apps |
| [beonux-terminal](https://github.com/beonux/beonux-terminal) | Terminal, for people who type commands. In preparation. | Apps |
| [beonux-calculator](https://github.com/beonux/beonux-calculator) | Calculator, with exact fractions, units and a list of sums. In preparation. | Apps |
| [beonux-calendar](https://github.com/beonux/beonux-calendar) | Calendar, kept in one file on the computer. In preparation. | Apps |
| [beonux-clock](https://github.com/beonux/beonux-clock) | Clock: world times, alarms, a stopwatch and timers. In preparation. | Apps |
| [beonux-qr](https://github.com/beonux/beonux-qr) | QR codes, as a Rust library. | System |
| [beonux-passkey](https://github.com/beonux/beonux-passkey) | Passkeys kept on the computer. In preparation. | System |
| [beonux-inventory](https://github.com/beonux/beonux-inventory) | Search everything that Beonux is made of. | System |
| [beonux-decisions](https://github.com/beonux/beonux-decisions) | The rules for updates and for going back, with their proofs. | System |
| [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Updates: look for one, try it, keep it or go back. | Maintenance |
| [beonux-recovery](https://github.com/beonux/beonux-recovery) | Tools that repair a computer that does not start. | Maintenance |
| [beonux-press](https://github.com/beonux/beonux-press) | Pictures, artwork and facts for reviewers. | Project |
| [beonux-i18n](https://github.com/beonux/beonux-i18n) | The words of every translation, their style rules and one check. | Project |
| [.github](https://github.com/beonux/.github) | The page of the organisation and the rules of the community. | Project |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Languages | Every page in English and French | In the source |
| Look | Light and dark, following the computer | In the source |
| Touch | Every control is at least 44 pixels wide and high | Checked on each build |
| Desktop pictures | Show how windows sit in one row | Drafts, to be taken again on the final image |
| Publication | beonux.com | Waits for the signed image |

---

## Ecosystem comparison

Three websites, one question each.

| Project | Question | For | Address |
| :--- | :---: | :---: | :---: |
| **beonux.github.io** | What is Beonux? | Everyone | beonux.com |
| beonux-wiki | How do I do it? | People who use it | docs.beonux.com |
| beonux-press | What can I print? | Journalists and reviewers | media.beonux.com |

See [`docs/COMPARISON.md`](docs/COMPARISON.md) for more on where to start.

---

## Benchmarks

The table shows what the checks cover. No speed of Beonux itself is claimed here.

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Pages that pass the layout and reading check | All, or the check fails | `make check` |
| Controls wide and high enough for a finger | All, or the check fails | Phone and tablet sizes in Chrome |
| Python lines run by the tests | All, or the check fails | `make coverage` |

See [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md) for how to measure it and for earlier results.

---

## Features

### Pages that answer a question

Can my computer run it? How do I try it? How do I go back? Each guide answers one question. A page says plainly what does not work yet.

### Claims with a date

Each statement about another product has a source and the day we read it, in [`data/claims.toml`](data/claims.toml). The build stops when one gets too old.

### Nothing that follows you

The site has no advertising and no tracking script. Its programs, styles and fonts come from the site itself. Its pictures and films come from cloudcdn.pro.

### Proof of the build

`make verify-website` measures every page and has the result checked by Lean, a proof assistant. [The guide](docs/WEBSITE-VERIFICATION.md) says what that proves and what it does not.

---

## Configuration

| Change | File |
| :--- | :--- |
| Name, address and languages of the site | [`ssg.toml`](ssg.toml) |
| Text of a page | [`content/`](content/index.md), and [`content/fr/`](content/fr/index.md) for French |
| Short texts of the layouts | [`i18n/en.toml`](i18n/en.toml) and [`i18n/fr.toml`](i18n/fr.toml) |
| Look | [`styles/`](styles/), joined into one file by the build |

`public/` is made by the build. Do not edit it.

---

## Examples

Change a sentence in [`content/tour.md`](content/tour.md) and the same one in [`content/fr/tour.md`](content/fr/tour.md). Then run:

```sh
make check
```

A sentence of 20 words or a control that is too small stops the check, with the page and the reason.

---

## When not to use beonux.github.io

- To install Beonux: the image and its installer are in [beonux-core](https://github.com/beonux/beonux-core).
- To change the handbook or the press pages: each has its own repository.
- As a download page today: there is no release yet.

---

## Development

```sh
make build      # write the site into public/
make check      # build, then check every page
make test       # check, then run the tests
make coverage   # fail when a line of a program is not run by a test
make lint       # needs ruff
```

Shell scripts and the programs in `scripts/browser/` are not measured by `make coverage`. The [runbook](docs/RUNBOOK.md) covers preview, publication and the way back.

---

## Security

Download Beonux only from a page that names its signature and how to check it. Keep passwords and private notes out of the source, because all of it is public.

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md). Keep the details out of public issues.

---

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Launch day](docs/LAUNCH-DAY.md) and [runbook](docs/RUNBOOK.md)
- [Accessibility record](docs/ACCESSIBILITY-RECORD.md)
- [Proof of the website](docs/WEBSITE-VERIFICATION.md)
- [Launch research](docs/LAUNCH-RESEARCH.md)
- [Plan](docs/IMPLEMENTATION-PLAN.md)
- [Contributing](CONTRIBUTING.md)
- [What comes from other people](docs/DEPENDENCIES.md)
- [Check who signed it](docs/VERIFYING.md)

---

## Stability guarantees

Version 0.0.1 is in preparation. The site is published when the signed Beonux image is ready, and it has no date yet. Addresses of pages may still change before then.

---

## License

Our own work in this repository is under [MIT or Apache-2.0](LICENSE), at your option. The [Beonux Icons licence](https://github.com/beonux/beonux-icons/blob/main/LICENSE) sets the terms of the artwork. Work by others keeps its own notice.
