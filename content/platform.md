---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
updated: "2026-12-28"
news_publication_date: "2026-12-20"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026 - 2027"
form_origin: ""
locale_path: "/"
base_path: "/"
site_path: "/"
share_alt: "A laptop and a larger display side by side, both running Beonux"
site_url: "https://beonux.com/"
en_current: " aria-current=\"true\""
fr_current: ""
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Porcelain"
label_theme_dark: "Dusk"
ui_skip_link: "Skip to main content"
ui_platform: "Architecture"
ui_solutions: "Switching guide"
ui_pricing: "Try Beonux"
ui_press: "Project brief"
ui_contact: "Get involved"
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
ui_footer_note: "Code under MIT or Apache-2.0."
ui_explore_desktop: "Explore the desktop"
slug_platform: "platform"
slug_solutions: "solutions"
slug_pricing: "live-usb"
slug_contact: "contact"
title: "Beonux Linux security | System updates and recovery"
description: "See how Beonux keeps system files read-only, prepares each update in a second copy and gives your documents a space of their own."
layout: "page"
nav_platform: "true"
eyebrow: "System architecture"
headline: "Your files here. The system there."
lead: "Beonux keeps its own files read-only and puts each update in a second copy. Your documents stay where they are."
tour_label: "Desktop tour"
en_path: "/platform/"
fr_path: "/fr/platform/"
chapter_anchor: "update"
chapter_cta: "See how an update works"
---

<nav class="chapter-nav" aria-label="On this page"><a href="#update">System updates</a><a href="#daily">Read-only system</a><a href="#storage">Storage</a><a href="#processors">Your processor</a><a href="#ssh">Post-quantum SSH</a><a href="#rust">Built with Rust</a><a href="#inspect">Inspect your machine</a></nav>

<section class="guide-row" id="update">
<h2>System updates</h2>
<div class="chapter-copy article-body">

<p class="tagline">Nothing changes until you ask.</p>

An update goes beside the version you use now, and nothing changes until you restart. Beonux installs an update only when you ask.

Version 0.0.1 is the first one, so there is no update yet.

</div>

</section>

<section class="guide-row" id="daily">
<h2>Read-only system</h2>
<div class="chapter-copy article-body">

<p class="tagline">Experiment. The system stays put.</p>

Install, remove, experiment. An ordinary app can’t rewrite the protected system files, so your tools can change while the foundation holds still.

It can still change documents your account can edit. Keep a separate copy of anything you’d miss.

</div>
</section>

<section class="guide-row" id="storage">
<h2>Storage</h2>
<div class="chapter-copy article-body">

<p class="tagline">System files here. Your files there.</p>

Your photos and projects never share a space with system files. The system lives in one read-only place, and your files live in another. Beonux checks its own files each time it reads them, and refuses any that were changed. Experts call such a system immutable, or atomic.

This protects the system, not your documents. Keep a backup of those. For specialists: the system is an EROFS image in `/usr`, checked by dm-verity.

</div>
</section>

<section class="guide-row" id="processors">
<h2>Your processor</h2>
<div class="chapter-copy article-body">

<p class="tagline">One version. Nothing to choose.</p>

Beonux comes in one version. It is made for Intel Core chips from 2013 on and for AMD Ryzen. NVIDIA cards are not supported yet.

It uses the kernel from CachyOS. The kernel is the core of the system: it shares out processor time between your apps. We make no speed claim, because we haven’t published a test.

</div>
</section>

<section class="guide-row" id="ssh">
<h2>Post-quantum SSH</h2>
<div class="chapter-copy article-body">

<p class="tagline">Stronger keys for remote connections.</p>

SSH is a way to work on another computer from a distance. When the other computer supports it, Beonux picks a key exchange designed to resist future quantum computers. It covers outgoing SSH connections, and nothing else.

For specialists: the method is `mlkem768x25519-sha256`.

</div>
</section>

<section class="guide-row" id="rust">
<h2>Built with Rust</h2>
<div class="chapter-copy article-body">

<p class="tagline">Fewer ways to go wrong.</p>

Rust is a programming language. It prevents many memory errors, a kind of mistake that attackers often use. So we write key parts of Beonux in it:

- The window manager
- The installer and the updater
- System Settings and Preview
- Audio Player and Video Player

Some basic tools come from other Rust projects: `sudo-rs` for administrator rights, `ntpd-rs` for the clock, and uutils for everyday commands.

Not everything is Rust. The Linux kernel, the panels and many apps use other languages.

</div>
</section>

<section class="guide-row" id="inspect">
<h2>Inspect your machine</h2>
<div class="chapter-copy article-body">

<p class="tagline">Don’t take our word for it.</p>

Two commands show it. Open a terminal in Beonux. `findmnt /usr` shows that the system is read-only. `ss -tulnp` lists every service that is listening.

The [release checks](https://github.com/beonux/beonux-core/blob/e42d34ae2e7c83e36478153ef6f44c7c6c7c746f/docs/RELEASE-CHECKS.md) list what we test before a release, and what each test must show.

</div>
</section>
