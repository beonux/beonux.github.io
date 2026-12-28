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
title: "Try Beonux Linux from USB on a PC or Intel Mac"
description: "Try the Beonux Linux desktop from a USB stick while your own system stays on its drive. See what you need, what to check and how to begin."
layout: "page"
nav_pricing: "true"
eyebrow: "First boot"
headline: "Try it before you trust it."
lead: "Start Beonux from a USB stick and use it for real. Your usual system stays on its drive. For now, take the online tour or build a test image on Linux."
tour_label: "Desktop tour"
en_path: "/live-usb/"
fr_path: "/fr/live-usb/"
chapter_anchor: "hardware"
chapter_cta: "Check your hardware"
---

<nav class="chapter-nav" aria-label="On this page"><a href="#test">Where to start</a><a href="#hardware">Hardware requirements</a><a href="#usb">The USB stick</a><a href="#desktop">Your first live session</a><a href="#install">Install on a spare drive</a></nav>

<section class="guide-row" id="test">
<h2>Where to start</h2>
<div class="chapter-copy article-body">

<p class="tagline">Start with a click. Then a stick.</p>

[Take the desktop tour](/tour/) first. It runs in your browser and takes a few minutes.

Ready for the real thing? Begin with a virtual machine, then a spare PC. A live session lets you use the desktop before you install anything.

</div>
</section>

<section class="guide-row comparison" id="hardware">
<h2>Hardware requirements</h2>
<div class="chapter-copy article-body">

<p class="tagline">Find your match.</p>

<table>
<caption>Which USB image fits your computer</caption>
<thead><tr><th scope="col">Profile</th><th scope="col">Intended hardware</th><th scope="col">Check first</th></tr></thead>
<tbody>
<tr><th scope="row">x86-64-v3</th><td>Compatible Intel and AMD PCs</td><td>CPU features and UEFI boot</td></tr>
<tr><th scope="row">znver4</th><td>AMD Zen 4 and Zen 5</td><td>Exact CPU model and graphics</td></tr>
<tr><th scope="row"><a href="/intel-mac/">Intel Mac</a></th><td>Model-specific test</td><td>External boot, storage, keyboard, Wi-Fi and sound</td></tr>
</tbody>
</table>

A supported processor is a good sign, not a promise. T2 Macs need extra drivers, and Apple silicon needs a system built for another architecture.

</div>
</section>

<section class="guide-row" id="desktop-pc">
<h2>Desktop PCs and notebooks</h2>
<div class="chapter-copy article-body">

<p class="tagline">Your desk is the real test.</p>

Plug in the screens, speakers and network you use every day. Drag a window from one monitor to the other. Is the text sharp? Does the sound come from the right place?

On a laptop, pull out the charger. Close the lid, make a coffee and open it again. Wi-Fi should be waiting for you.

</div>
</section>

<section class="guide-row" id="usb">
<h2>The USB stick</h2>
<div class="chapter-copy article-body">

<p class="tagline">One stick. One whole new desktop.</p>

An ISO is a complete system in one file. A USB writing tool turns it into a stick your computer can start from. Writing it erases everything on that stick.

There is no signed image yet. [Tell me when it’s ready](/release/#notify). On Linux, you can also [build a test image](https://github.com/beonux/beonux-iso/blob/d101b9e877a793cf053efbadc510e531155a547d/docs/LIVE-ISO.md) now.

When it arrives, [check its signature](/release/#verify). In Fedora Media Writer, choose the image file and pick your stick by its size. Unplug other drives first.

</div>
</section>

<section class="guide-row" id="desktop">
<h2>Your first live session</h2>
<div class="chapter-copy article-body">

<p class="tagline">Look around. Nothing’s permanent.</p>

Choose the stick in your computer’s startup menu. Close the installer window and the desktop is yours. Open an app, play a song, dim the screen.

Leave your internal drives unmounted. Beonux includes a hardware check for sound, Wi-Fi, brightness and sleep. Write down anything it misses.

</div>


```mermaid
flowchart TB
    accTitle: The first live session
    power["<b>Boot from USB</b><br/>Pick it in the startup menu"]:::ingress
    desktop["<b>Try the desktop</b><br/>Open an app, play a song"]:::control
    note["<b>Write down the gaps</b><br/>Sound, Wi-Fi, light and sleep"]:::storage
    power --> desktop --> note
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. The first live session - start from the stick, try the desktop and write down what is missing.

**Legend:** blue: where you start; amber: what you do; grey: what you keep; solid line: the order.

**Terms & units:** Boot: to start a computer. USB: the stick your computer starts from. Wi-Fi: your wireless network.

</section>

<section class="guide-row" id="install">
<h2>Install on a spare drive</h2>
<div class="chapter-copy article-body">

<p class="tagline">One whole drive. Choose it with care.</p>

The installer takes over an entire drive and erases what’s on it. It can’t share a drive with Windows or macOS. Use a spare one and back up first.

Run `beonux-install --detect` to see your hardware. Read the drive’s name and size twice before you confirm.

[Report your hardware results](/contact/) · [Understand the boot slots](/platform/)

</div>
</section>
