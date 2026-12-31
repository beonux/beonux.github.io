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
headline: "Change your mind. Your system won’t mind."
lead: "Beonux keeps its own files read-only and puts each update in a second copy. If an update goes wrong, you go back. Your documents stay where they are."
tour_label: "Desktop tour"
en_path: "/platform/"
fr_path: "/fr/platform/"
chapter_anchor: "update"
chapter_cta: "See how an update works"
---

<nav class="chapter-nav" aria-label="On this page"><a href="#update">System updates</a><a href="#daily">Read-only system</a><a href="#storage">Storage</a><a href="#processors">Processor builds</a><a href="#ssh">Post-quantum SSH</a><a href="#rust">Built with Rust</a><a href="#inspect">Inspect your machine</a></nav>

<section class="guide-row" id="update">
<h2>System updates</h2>
<div class="chapter-copy article-body">

<p class="tagline">Don’t like the update? Go back.</p>

An update goes beside the version you use now, and nothing changes until you restart. Beonux installs one only when you ask.

1. Open System Settings, General, then Updates. Choose Look now, then Install. Restart to try the new version.
2. Open a real file, play a song and close the lid.
3. Happy? In the same place, choose Keep it. If not, restart and you are back where you were.

If the new version can’t start, turn the computer off and on. Beonux then starts the old version, with your files as they were. Beonux can’t check your sound or your screens, so listen and look before you keep an update.

Changed your mind after keeping it? Choose Go back in the same place.

Prefer a terminal? `beonux-update --try-once` tries the new version, `--keep` keeps it and `--return-previous` goes back.

This undoes a Beonux update. To leave Beonux altogether, see [how to go back to Windows or macOS](/go-back/).

</div>


```mermaid
stateDiagram-v2
    accTitle: An update on trial
    state "<b>New version</b><br/>In the spare slot" as spare
    state "<b>Trial start</b><br/>It starts once" as trial
    state "<b>New version stays</b><br/>Your next starts use it" as kept
    state "<b>Known version</b><br/>As it was before" as back
    state check <<choice>>
    [*] --> spare
    spare --> trial: You restart
    trial --> check: You try it
    check --> kept: You keep it
    check --> back: If not
    kept --> [*]
    back --> [*]
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
    class spare control
    class trial control
    class kept security
    class back storage
```

Figure 1. An update on trial - the new version waits beside the one you know, and you decide after the trial.

**Legend:** amber: a version on trial; green: your choice, and the version you keep; grey: the version you had before; solid line: what comes next.

**Terms & units:** Slot: one of two places that hold a system version.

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
<h2>Processor builds</h2>
<div class="chapter-copy article-body">

<p class="tagline">One made for your processor.</p>

Beonux comes in two versions. The standard one, x86-64-v3, is for Intel Core chips from 2013 on and for AMD Ryzen. The other, znver4, is for AMD Zen 4 and Zen 5.

Both use the kernel from CachyOS. The kernel is the core of the system: it shares out processor time between your apps. We make no speed claim, because we haven’t published a test.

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

The [release checks](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) list what we test before a release, and what each test must show.

</div>
</section>
