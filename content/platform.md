---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
updated: "2026-12-27"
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
share_alt: "Dusk and Porcelain themes in the Beonux desktop appearance settings"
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
ui_footer_note: "Website code under MIT or Apache-2.0."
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
headline: "Steady underneath. Free on top."
lead: "The best system is one you rarely think about. Beonux keeps its own files read-only, puts updates in a second copy and gives your documents a space apart."
tour_label: "Desktop tour"
en_path: "/platform/"
fr_path: "/fr/platform/"
chapter_anchor: "processors"
chapter_cta: "Inspect the system"
---

<nav class="chapter-nav" aria-label="On this page"><a href="#processors">Processor builds</a><a href="#storage">Storage</a><a href="#update">System updates</a><a href="#ssh">Post-quantum SSH</a><a href="#inspect">Inspect your machine</a></nav>

<section class="guide-row" id="daily">
<h2>Read-only system</h2>
<div class="chapter-copy article-body">

<p class="tagline">The system stays put. You don’t have to.</p>

Install, remove, experiment. An ordinary app can’t rewrite the protected system files, so your tools can change while the foundation holds still.

It can still change documents your account can edit. Keep a separate copy of anything you’d miss.

</div>
</section>

<section class="guide-row" id="processors">
<h2>Processor builds</h2>
<div class="chapter-copy article-body">

<p class="tagline">Two builds. One fits you.</p>

Beonux uses the CachyOS kernel and comes in two builds. The x86-64-v3 build is for compatible Intel and AMD processors. The znver4 build is for AMD Zen 4 and Zen 5.

We haven’t published speed results yet. When we do, they’ll name the machine and the test.

</div>
</section>

<section class="guide-row" id="storage">
<h2>Storage</h2>
<div class="chapter-copy article-body">

<p class="tagline">The system here. Your life there.</p>

Your photos and projects never share a space with system files. The system lives in `/usr`, a sealed, read-only image. Your files live on ordinary writable storage.

As the system reads itself, the kernel checks each block against a trusted record. That’s dm-verity at work, on an EROFS image. It protects the system, so your own files still need a backup.

</div>
</section>

<section class="guide-row" id="update">
<h2>System updates</h2>
<div class="chapter-copy article-body">

<p class="tagline">Try the new. Keep the known.</p>

An update goes into the spare slot, beside the version you use now. Start it once. If it suits you, keep it. If not, your next restart is designed to return you to where you were.

A new version gets three attempts to start, with a basic health check. That check can’t hear your microphone or see your screen. Open a real file and make a call before you decide.

Run `beonux-upgrade status` to see both slots. The [updater notes](https://github.com/beonux/beonux-upgrade/tree/6f2834fa15968d03453a8510fa2198b3fdb60911#configuration) list what still needs checking.

Automatic fallback hasn’t been proven on real hardware yet. To test it now, use a virtual machine and keep a copy of one file outside it.

</div>


```mermaid
stateDiagram-v2
    accTitle: An update on trial
    state "<b>New version</b><br/>In the spare slot" as spare
    state "<b>Trial start</b><br/>Up to three attempts" as trial
    state "<b>New version stays</b><br/>Your next starts use it" as kept
    state "<b>Known version</b><br/>As it was before" as back
    state check <<choice>>
    [*] --> spare
    spare --> trial: You restart
    trial --> check: Basic health check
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

**Legend:** amber: a version on trial; green: the check, and the version you keep; grey: the version you had before; solid line: what comes next.

**Terms & units:** Slot: one of two places that hold a system version. Health check: a basic test that the system has started.

</section>

<section class="guide-row" id="ssh">
<h2>Post-quantum SSH</h2>
<div class="chapter-copy article-body">

<p class="tagline">Ready for tomorrow’s computers.</p>

Some data needs to stay secret for years. When you connect to a compatible server over SSH, Beonux prefers `mlkem768x25519-sha256`. It pairs an established key exchange with one designed to resist quantum attacks.

Both computers have to support it. It covers outgoing SSH connections, and nothing else.

</div>
</section>

<section class="guide-row" id="inspect">
<h2>Inspect your machine</h2>
<div class="chapter-copy article-body">

<p class="tagline">Don’t take our word for it.</p>

Open a terminal and ask the system yourself. `findmnt /usr` shows that the system is read-only. `ss -tulnp` lists every service that is listening.

The [release checks](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) show what we’ve tested and what is still open.

</div>
</section>
