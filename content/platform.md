---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
news_publication_date: "2026-12-20"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://beonux.com"
locale_path: "/"
base_path: "/"
site_path: "/"
site_url: "https://beonux.com/"
en_current: " aria-current=\"true\""
fr_current: ""
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Porcelain"
label_theme_dark: "Dusk"
ui_skip_link: "Skip to main content"
ui_platform: "Architecture"
ui_solutions: "Desktop"
ui_pricing: "Try Beonux"
ui_press: "Press"
ui_contact: "Contact"
ui_primary: "Primary"
ui_platform_2: "Architecture"
ui_platform_tour: "OS tour"
ui_solutions_2: "Desktop"
ui_by_team: "Hardware"
ui_talk_to_us: "Get Beonux"
ui_feeds: "Feeds"
ui_json_feed: "JSON Feed"
ui_sitemap: "Sitemap"
ui_built_with: "Built with"
ui_static_site_generator: "Static Site Generator"
ui_made_with_ssg: "Made with SSG"
ui_footer_note: "MIT Licence. Official Beonux OS website."
ui_explore_desktop: "Explore the desktop"
slug_platform: "platform"
slug_solutions: "solutions"
slug_pricing: "pricing"
slug_contact: "contact"
title: "Architecture — Beonux OS"
description: "Read-only EROFS + dm-verity /usr, writable Btrfs /home, CachyOS kernel, and post-quantum SSH."
keywords: "Beonux architecture, EROFS dm-verity, systemd-boot A/B, CachyOS kernel, Distrobox"
layout: "page"
nav_platform: "true"
eyebrow: "Architecture"
headline: "Keep the core steady"
lead: "Beonux pairs Arch Linux with the CachyOS kernel and locks system files read-only."
---

Pick `x86-64-v3` for Intel and AMD PCs, or `znver4` for AMD Zen 4 and 5. Intel Macs need per-model testing, and Apple silicon stays out of scope.

## What changes when you save a file?

Your files live in a writable home folder on Btrfs. System files in `/usr` sit inside a read-only EROFS image. Linux pairs that image with `dm-verity` to verify blocks against a trusted hash.

## A second chance to start

The A/B plan gives a new OS build three tries to boot. The health check tests the greeter and core units before approving the slot. Full forced-failure rollback tests stay in progress, so keep separate backups.

## A longer view of privacy

OpenSSH prefers `mlkem768x25519-sha256` with modern servers. It blends ML-KEM-768 and X25519 for SSH key exchange. Older hosts still fall back cleanly.

First-login seeding runs offline with zero web calls. Run `ss -tulnp` to inspect sockets, and note that optional local AI listens only on loopback. Read the [release checks](https://github.com/beonux/beonux-src/blob/feat/v0.0.1/docs/RELEASE-CHECKS.md) and [Beonux Wiki](https://wiki.beonux.com/architecture/).
