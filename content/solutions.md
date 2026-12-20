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
title: "Wayland Desktop & Offline AI — Beonux OS"
description: "Explore beonux-shell (DBar, Dock, Control Centre, Super+Space Spotlight with BeonuxAI), Niri scrollable tiling, Shift+Tab terminal suggestions, and SQLite FTS5 shared search."
keywords: "beonux-shell, Niri Wayland, Super+Space AI launcher, Shift+Tab terminal AI, SQLite FTS5 search, llama.cpp Qwen2.5, Dusk and Porcelain"
layout: "page"
nav_solutions: "true"
---

# Dusk & Porcelain Wayland Desktop

Beonux ships one cohesive desktop experience pairing **Niri** scrollable tiling with **beonux-shell** (Quickshell) and **beonux-icons**.

![Beonux OS live desktop tour](/images/beonux-demo.gif)

## Key Screens & Surfaces (`beonux-shell`)

| Surface | Role in the Beonux MVP |
| :--- | :--- |
| **Greeter & Lock (`Greeter`, `Lock`)** | Clean Dusk login & lock screen with blurred wallpaper and Niri session launch. |
| **Top Bar & Dock (`DBar`, `Dock`)** | Adaptive Dusk (`#0D0D18`) & Porcelain (`#F3F4F8`) workspace strip, tray, and pinned app dock. |
| **`Super+Space` AI Spotlight (`DLauncherV2` + `BeonuxAI`)** | Focused command bar: launch apps, search files via SQLite FTS5, calculate (`=`), ask offline AI (`?`), or toggle themes. |
| **Control Centre, OSD & Notifications** | Unified audio, brightness, Wi-Fi/Bluetooth, power profiles, and non-intrusive OSDs. |
| **Power Menu (`PowerMenuModal`)** | Hold-to-confirm Restart, Sign out, Shut down, Lock, and Sleep modal. |

## Offline AI, `Shift+Tab` & Shared Search

- **Shared SQLite FTS5 Search (`beonux-search`):** One `~/.local/share/beonux/search.db` full-text index shared by Files, Desktop Spotlight, Terminal, and Assistant — respecting `.aiignore` and `ai-policy.json` exclusions (`~/.ssh`, `~/.gnupg`).
- **`Shift+Tab` Terminal Suggestions:** Type a partial command in Zsh and press `Shift+Tab` for inline `beonux-assist` command suggestions and explanations (nothing runs until `Enter`; normal `Tab` completion stays untouched).
- **Local `llama.cpp` Loopback (`beonux-assist setup`):** On both the Live ISO and installed system, run **Setup Offline AI (Qwen 2.5)** (`beonux-assist setup`) to download the SHA-256 verified `Qwen2.5-1.5B-Instruct-Q4_K_M.gguf` model and start `beonux-ai.service` on `127.0.0.1:11434`.
