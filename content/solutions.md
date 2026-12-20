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
title: "Wayland Desktop — Beonux OS"
description: "Niri scrolling windows, Beonux Shell in Dusk and Porcelain, SQLite FTS5 search, and AppImage apps."
keywords: "Niri Wayland, beonux-shell, Dusk and Porcelain, beonux-icons, Wayland desktop"
layout: "page"
nav_solutions: "true"
eyebrow: "Wayland Desktop"
headline: "Give each idea space"
lead: "Niri lines up windows side by side so new apps never crush your current work."
---

Open Kitty with **Super + Return** and Yazi with **Super + E**. Niri places them side by side. Open a third app and your strip grows right. Press **Super + H** or **Super + L** to glide across columns.

## Light or dark, down to the details

Click the **b** mark in the bar to search apps. Open Settings and pick **Dusk** or **Porcelain**. You can tune motion and glass blur on their own.

View [Dusk in 5K](https://cloudcdn.pro/beonux-shell/v1/images/desktop-0.0.1.webp) or [Porcelain in 5K](https://cloudcdn.pro/beonux-shell/v1/images/porcelain-0.0.1.webp).

## Search and offline hints

Press **Super + Space** to open the launcher. Use `=` for quick math and `?` for local AI answers. In Zsh, press **Shift + Tab** for safe command hints before hitting Enter.

One SQLite FTS5 index at `~/.local/share/beonux/search.db` serves the desktop and terminal. Run `beonux-assist setup` to fetch a SHA-256 checked Qwen2.5 model for `127.0.0.1:11434`.

## Bring your own apps

Drop trusted AppImages into `~/Applications`. Need Arch `pacman` or AUR? Start a Distrobox container with Podman, or run coding agents in parallel with `claude-squad`. Explore [beonux-shell](https://github.com/beonux/beonux-shell/tree/feat/v0.0.1).
