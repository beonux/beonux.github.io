---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
news_publication_date: "2026-12-20"
language: "en-GB"
lang_code: "EN"
lang_change: "Language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://beonux.com"
locale_path: "/"
base_path: "/"
site_path: "/"
en_current: ' aria-current="true"'
fr_current: ""
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
ui_platform: "Architecture"
ui_solutions: "Desktop"
ui_pricing: "Download"
ui_primary: "Primary"
ui_platform_2: "Architecture"
ui_platform_tour: "OS tour"
ui_solutions_2: "Desktop"
ui_by_team: "Hardware"
ui_talk_to_us: "Get Beonux"
ui_json_feed: "JSON Feed"
ui_built_with: "Built with"
ui_static_site_generator: "Static Site Generator"
ui_made_with_ssg: "Made with SSG"
slug_platform: "platform"
slug_solutions: "solutions"
slug_pricing: "pricing"
slug_contact: "contact"
title: "Architecture — Beonux OS"
description: "How Beonux combines CachyOS CPU-tuned performance with hermetic EROFS + dm-verity /usr, systemd-boot A/B rollback, and AppImage + Distrobox extensibility."
keywords: "Beonux architecture, EROFS dm-verity, systemd-boot A/B, CachyOS kernel, systemd-sysext, Distrobox"
layout: "page"
nav_platform: "true"
---

# Architecture: Speed without system drift

Beonux takes the CPU-tuned responsiveness of Arch and `linux-cachyos` and delivers it inside a **verified, read-only A/B appliance**.

## Core Pillars

- **Hermetic `/usr` (`EROFS` + `dm-verity`):** Every system binary and library is read-only and cryptographically verified on read.
- **Automatic A/B Rollback:** `systemd-sysupdate` writes updates to the inactive slot; `beonux-health.service` verifies boot health or automatically reverts via `systemd-boot`.
- **Apps Without Compromise:**
  - **AppImage-first:** Native XDG user data, clean desktop integration, zero Flatpak runtime bloat.
  - **Distrobox (`podman`):** Full `pacman` + AUR access inside `$HOME`.
  - **`systemd-sysext`:** Optional signed extensions overlaid cleanly onto `/usr`.
- **Post-Quantum & Zero-Port Posture:** Zero listening ports (`ss -tulnp` clean), `nftables`, `AppArmor`, `sudo-rs`, and `X25519MLKEM768` hybrid PQC SSH/TLS.
