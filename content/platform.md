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
ui_pricing: "Try Beonux"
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
description: "A scrollable Linux desktop with Niri, a read-only system built around the CachyOS kernel and space for your own apps."
keywords: "Beonux architecture, EROFS dm-verity, systemd-boot A/B, CachyOS kernel, systemd-sysext, Distrobox"
layout: "page"
nav_platform: "true"
---

# Keep the core steady

Beonux pairs Arch Linux with the CachyOS kernel. Check your processor before choosing x86-64-v3 for compatible Intel and AMD PCs, or znver4 for AMD Zen 4 and 5. Intel Macs also need model-specific testing. Apple silicon is outside these profiles.

## What changes when you save a file?

Your work lives in a writable home folder on Btrfs. The system files in `/usr` live in a separate read-only EROFS image. The design pairs that image with dm-verity so Linux can detect changes against a trusted root hash.

## A second chance to start

The A/B plan gives a new version three attempts to start. The health service checks the greeter and failed services before boot approval. Two usable slots and automatic fallback still need verification. Keep backups of personal files.

## A longer view of privacy

The SSH client prefers a hybrid post-quantum key exchange with compatible servers. It combines ML-KEM-768 and X25519. Check the exchange on each connection. It applies to SSH alone.

A firewall can restrict incoming connections while services still listen. Check `ss -tulnp` after sign-in. The optional AI server uses loopback. First-login software setup may also contact Flathub.

[Review the tests behind these claims](https://github.com/beonux/beonux-src/blob/feat/v0.0.1/docs/RELEASE-CHECKS.md).
