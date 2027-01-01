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
title: "Linux on an Intel Mac | iMac, Mac mini and MacBook"
description: "Find out if your Intel Mac can run Beonux. Look up the model and year, see if it has a T2 chip, and learn how to try Linux from a USB stick."
layout: "page"
nav_pricing: ""
eyebrow: "Intel Mac compatibility"
headline: "Your Intel Mac isn’t finished yet."
lead: "Apple’s newest macOS leaves Intel Macs behind, but the screen and keyboard may have years left in them. Find your model, then try Beonux from a USB stick."
tour_label: "Desktop tour"
en_path: "/intel-mac/"
fr_path: "/fr/intel-mac/"
chapter_anchor: "identify"
chapter_cta: "Identify my Mac"
nav_mac: "true"
---

<section class="guide-row comparison" id="identify">
<h2>Intel or Apple silicon</h2>
<div class="chapter-copy article-body">

<p class="tagline">Two clicks to find out.</p>

Beonux should run on the Macs in this table, but we haven’t tried one yet. Start from a USB stick, and leave macOS where it is.

Open the Apple menu and choose About This Mac. If you see an Intel processor, read on. If you see an M-series chip, [take the tour in your browser](/tour/) instead.

Then find the model and year. If yours is in the last column, see [which setting to change](#t2). Some older models have an NVIDIA card. NVIDIA cards are not supported yet.

<table>
<caption>Intel Macs by model and year</caption>
<thead><tr><th scope="col">Mac</th><th scope="col">As it is</th><th scope="col">One setting</th></tr></thead>
<tbody>
<tr><th scope="row">MacBook Air</th><td>2013 to 2017</td><td>2018 to 2020</td></tr>
<tr><th scope="row">MacBook Pro</th><td>Late 2013 to 2017</td><td>2018 to 2020</td></tr>
<tr><th scope="row">MacBook 12"</th><td>2015 to 2017</td><td>None</td></tr>
<tr><th scope="row">iMac</th><td>Late 2013 to 2019</td><td>27-inch from 2020, and iMac Pro</td></tr>
<tr><th scope="row">Mac mini</th><td>Late 2014</td><td>2018</td></tr>
<tr><th scope="row">Mac Pro</th><td>None: the 2013 processor is too old</td><td>2019</td></tr>
</tbody>
</table>

</div>


```mermaid
flowchart TB
    accTitle: Check an Intel Mac
    laptop["<b>Identify the Mac</b><br/>Apple menu, About This Mac"]:::ingress
    chip["<b>Check the processor</b><br/>Intel, with x86-64-v3"]:::security
    lock["<b>Look for a T2 chip</b><br/>It controls what can start"]:::security
    sound["<b>Test each device</b><br/>Wi-Fi, sound and sleep"]:::control
    laptop --> chip --> lock --> sound
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
```

Figure 1. Check an Intel Mac - find the model, check its two chips, then test each device.

**Legend:** blue: where you start; green: a check; amber: a test you do; solid line: the order.

**Terms & units:** x86-64-v3: the processor instructions that Beonux needs. T2: the Apple chip that controls what can start the Mac. Wi-Fi: your wireless network.

</section>

<section class="guide-row" id="t2">
<h2>Macs with a T2 chip</h2>
<div class="chapter-copy article-body">

<p class="tagline">One setting to change, and how to put it back.</p>

Many Macs from 2018 to 2020 have an Apple T2 chip. It controls what can start the Mac. In System Information, look for it under Controller or iBridge, or check [Apple’s list of T2 Macs](https://support.apple.com/en-gb/103265).

Beonux includes the drivers these Macs need for the keyboard, trackpad and sound. Wi-Fi also needs files that belong to Apple, and we may not share them. A [small script](https://github.com/beonux/beonux-core/blob/main/docs/MAC.md) copies them from your own macOS, so run it before you erase macOS.

Some things work less well here, says the [t2linux project](https://wiki.t2linux.org/state/), which makes these drivers. The built-in microphone is quiet, and some models have trouble with sleep. On some, Bluetooth stutters on 2.4 GHz Wi-Fi, so choose a 5 GHz network.

To start it, restart the Mac and hold ⌘ + R. In [Startup Security Utility](https://support.apple.com/en-gb/102522), choose No Security and allow external media. Your Mac then no longer checks what starts, and that includes macOS. Somebody with your Mac in hand could start another system on it.

To undo it, open the same window, choose Full Security and disallow external media. macOS starts as before, and Beonux no longer does.

</div>
</section>

<section class="guide-row" id="desktop-mac">
<h2>iMac and Mac mini</h2>
<div class="chapter-copy article-body">

<p class="tagline">Start with the screen.</p>

On an iMac, begin with the display: is it sharp, and does brightness respond? On a Mac mini, connect the screen and speakers you use every day.

Then let it sleep and wake it up. Note the year, the processor and what worked.

</div>
</section>

<section class="guide-row" id="test">
<h2>Before you install</h2>
<div class="chapter-copy article-body">

<p class="tagline">Try an ordinary day before you decide.</p>

Starting up is the easy part. Write an email, join a call and watch something with headphones on. Close the lid between tasks.

Use a spare USB stick and leave macOS on its drive. If something is missing, write down the model and [tell us](/contact/).

<p class="page-links"><a href="/live-usb/">Prepare the USB stick</a> <a href="/live-usb/#return">Going back to macOS</a></p>

</div>
</section>
