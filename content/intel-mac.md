---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
updated: "2026-12-26"
news_publication_date: "2026-12-20"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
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
title: "Linux on an Intel Mac | iMac, Mac mini and MacBook"
description: "Give your Intel Mac a second life with Linux. Find your model, check its processor and T2 chip, and learn how to try Beonux without touching macOS."
layout: "page"
nav_pricing: ""
eyebrow: "Intel Mac compatibility"
headline: "Your Intel Mac isn’t finished yet."
lead: "That screen and keyboard may have years left in them. Find your model, see what needs checking and learn how to try Beonux without touching macOS."
tour_label: "Desktop tour"
en_path: "/intel-mac/"
fr_path: "/fr/intel-mac/"
chapter_anchor: "identify"
chapter_cta: "Identify my Mac"
nav_mac: "true"
---

<section class="guide-row" id="identify">
<h2>Intel or Apple silicon</h2>
<div class="chapter-copy article-body">

<p class="tagline">Two clicks to find out.</p>

Open the Apple menu and choose About This Mac. If you see an Intel processor, read on. If you see an M-series chip, [take the tour in your browser](/tour/) instead.

Beonux needs an Intel processor that supports x86-64-v3. Note the model and year, because two Macs with the same name can differ.

The 13-inch MacBook Air from 2019, [MacBookAir8,2](https://support.apple.com/en-gb/102869), is on our list to test. We have no results for its Wi-Fi, sound or sleep yet.

</div>


```mermaid
flowchart TD
    accTitle: Check an Intel Mac
    A["Identify the Mac"] --> B["Check CPU and T2"] --> C["Test each device"]
```

</section>

<section class="guide-row" id="t2">
<h2>Macs with a T2 chip</h2>
<div class="chapter-copy article-body">

<p class="tagline">The chip that guards the door.</p>

Many Macs from 2018 to 2020 have an Apple T2 chip. It controls what can start the Mac. In System Information, look for it under Controller or iBridge.

The USB image recipe includes a T2 kernel and drivers. Your Mac must also allow external startup. Support varies by model.

[Identify a T2 Mac with Apple’s model list](https://support.apple.com/en-gb/103265)

</div>
</section>

<section class="guide-row" id="desktop-mac">
<h2>iMac and Mac mini</h2>
<div class="chapter-copy article-body">

<p class="tagline">Big screen. Small box. Fresh start.</p>

On an iMac, begin with the display: is it sharp, and does brightness respond? On a Mac mini, connect the screen and speakers you use every day.

Then let it sleep and wake it up. Note the year, the processor and what worked.

</div>
</section>

<section class="guide-row" id="test">
<h2>Before you install</h2>
<div class="chapter-copy article-body">

<p class="tagline">Give it an ordinary day.</p>

Starting up is the easy part. Write an email, join a call and watch something with headphones on. Close the lid between tasks.

Use a spare USB stick and leave macOS alone. If something is missing, write down the model and [tell us](/contact/).

[Prepare the live USB](/live-usb/)

</div>
</section>
