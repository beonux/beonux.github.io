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
ui_footer_note: "Code under MIT or Apache-2.0."
ui_explore_desktop: "Explore the desktop"
slug_platform: "platform"
slug_solutions: "solutions"
slug_pricing: "live-usb"
slug_contact: "contact"
title: "Beonux press kit | Facts, pictures and who makes it"
description: "Facts for journalists and partners: what the Beonux Linux desktop is, who makes it, its price and licences, real 5K captures and the press kit."
layout: "page"
nav_press: "true"
eyebrow: "Press and partners"
headline: "The facts about Beonux."
lead: "What it is, who makes it, what it costs and where to find real pictures. Everything here is free to quote."
tour_label: "Desktop tour"
en_path: "/press/"
fr_path: "/fr/press/"
chapter_anchor: "preview"
chapter_cta: "Explore the project"
---

<nav class="chapter-nav" aria-label="On this page"><a href="#facts">Key facts</a><a href="#preview">The running desktop</a><a href="#pilot">A first test</a><a href="#milestones">Before a rollout</a><a href="#partners">Press and partners</a></nav>

<section class="guide-row comparison" id="facts">
<h2>Key facts</h2>
<div class="chapter-copy article-body">

<p class="tagline">Beonux in one minute.</p>

<table>
<caption>Beonux at a glance</caption>
<thead><tr><th scope="col">Question</th><th scope="col">Answer</th></tr></thead>
<tbody>
<tr><th scope="row">What is it?</th><td>A Linux desktop where windows sit in one long row and keep their width</td></tr>
<tr><th scope="row">Who is it for?</th><td>People who keep many windows open, on a PC or an Intel Mac</td></tr>
<tr><th scope="row">Price</th><td>Free</td></tr>
<tr><th scope="row">Version</th><td>0.0.1, named Prodigy</td></tr>
<tr><th scope="row">Maker</th><td><a href="https://sebastienrousseau.com/">Sebastien Rousseau</a>, who maintains the project</td></tr>
<tr><th scope="row">Licence</th><td>Our software is open source: MIT or Apache-2.0 for most of our code. The window manager and Preview are under GPL 3.0 or later. The icons, the logo and the name are protected, all rights reserved. Fonts and bundled software keep their own licences.</td></tr>
<tr><th scope="row">Built on</th><td>Arch Linux packages, the CachyOS kernel and our own window manager, whose scrolling row follows <a href="https://github.com/niri-wm/niri">niri</a></td></tr>
<tr><th scope="row">Support period</th><td>Not set yet</td></tr>
<tr><th scope="row">Press contact</th><td><a href="mailto:press@beonux.com">press@beonux.com</a></td></tr>
</tbody>
</table>

</div>
</section>

<section class="guide-row" id="preview">
<h2>The running desktop</h2>
<div class="chapter-copy article-body">

<p class="tagline">Real captures, at full size.</p>

The full-size captures show Beonux running. The moving windows on the homepage and in the tour film are drawn, so please print the captures instead. Start with the [tour](/tour/) or the [4K demo](https://cloudcdn.pro/beonux-shell/v1/images/demo-0.0.1.gif).

The [source code](https://github.com/beonux) is public, from the image to the icons. You can also read [how we recorded the captures](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md).

</div>
</section>

<section class="guide-row" id="pilot">
<h2>A first test</h2>
<div class="chapter-copy article-body">

<p class="tagline">Try it with one person first.</p>

Pick someone who keeps a lot of windows open. Give them one machine and one task they do every day. Then watch, and write down where they pause.

</div>


```mermaid
flowchart TB
    accTitle: Plan a pilot
    laptop["<b>Choose a machine</b><br/>One person, one machine"]:::ingress
    window["<b>Test one task</b><br/>Something they do every day"]:::control
    note["<b>Record the result</b><br/>Write down where they pause"]:::storage
    laptop --> window --> note
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. Plan a pilot - one person tries one daily task, and you write down where they pause.

**Legend:** blue: where you start; amber: what they do; grey: what you keep; solid line: the order.

**Terms & units:** Pilot: a small trial before a rollout.

</section>

<section class="guide-row" id="milestones">
<h2>Before a rollout</h2>
<div class="chapter-copy article-body">

<p class="tagline">What to check before a team uses it.</p>

Before you give Beonux to a team, test it on your exact hardware. This is a first release, and it has no support period yet.

Then test the thing that matters most. Save a file, install an update, go back and open the file again. The [release checklist](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) covers each step.

</div>
</section>

<section class="guide-row" id="partners">
<h2>Press and partners</h2>
<div class="chapter-copy article-body">

<p class="tagline">The logo, the facts and a guide for reviewers.</p>

The [press kit](https://github.com/beonux/beonux-press/tree/c9e8360d1976939294c60da06d5adba9d24b2fe9) has the facts, the logo and a guide for reviewers. Want to test Beonux on your hardware? [Write to us](/contact/) and tell us what you’d like to learn.

</div>
</section>
<section class="guide-row" id="method">
<h2>How we made this</h2>
<div class="chapter-copy article-body">

<p class="tagline">How we took the pictures and wrote the guides.</p>

The six 5,120 × 2,880 captures came from a software-rendered Linux arm64 session. The launcher showed sample app entries. The session had no network or audio devices.

The moving windows on the homepage and in the tour film are drawn. They hold sample text, and photos and a film that anyone may reuse. The laptop and the display are drawn too, and are no real models.

The pictures show how the controls work. To find out whether Wi-Fi or sound works on your Mac or PC, use the [USB test guide](/live-usb/). The [capture notes](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md) list the setup and render steps.

[Sebastien Rousseau](https://sebastienrousseau.com/) maintains the project. AI assisted with drafting these guides from the project sources and vendor documentation.

</div>
</section>
<section class="guide-row comparison" id="credits">
<h2>Photo credits</h2>
<div class="chapter-copy article-body">

<p class="tagline">Thank you to the photographers.</p>

Eleven photographers gave the photos on this website to everyone. The licence, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), asks for no credit. We name them because the work is theirs.

<table>
<caption>Who took the photos</caption>
<thead><tr><th scope="col">Photographer</th><th scope="col">Photo</th><th scope="col">Where you see it</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="https://unsplash.com/@teddykelley">Teddy Kelley</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Dog_Adventures_in_Nature_%28Unsplash%29.jpg">Dog Adventures in Nature</a></td><td>Wallpaper: Boat</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@jplenio">Johannes Plenio</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Johannes_Plenio_2017-05-24_%28Unsplash_qkfxBc2NQ18%29.jpg">Photo without a title</a></td><td>Wallpaper: Jetty</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@hannes_wolf">Hannes Wolf</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Peacocking_%28Unsplash%29.jpg">Peacocking</a></td><td>Wallpaper: Peacock</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@brisch27">Brigitta Schneiter</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Morning_mood_1_%28Unsplash%29.jpg">Morning mood</a></td><td>Wallpaper: Peak</td></tr>
<tr><th scope="row">StockSnap</th><td><a href="https://pixabay.com/photos/blue-umbrella-parachute-2602906/">Blue umbrella parachute</a></td><td>Wallpaper: Balloon</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@danielacuevas">Daniela Cuevas</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Cappadocia,_Turkey,_2015-06-09_%28Unsplash%29.jpg">Cappadocia</a></td><td>Browser window and film</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@vingtcent">Vincent Guth</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Vincent_Guth_2016_%28Unsplash%29.jpg">Vincent Guth 2016</a></td><td>Film in the video player</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@thkelley">Thomas Kelley</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Hot_air_balloon_in_mountains_%28Unsplash%29.jpg">Hot air balloon in mountains</a></td><td>Film in the video player</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@sgabriel">Sebastien Gabriel</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Hot_air_balloon_%28Unsplash%29.jpg">Hot air balloon</a></td><td>Browser window and film</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@joemania">Joe Mania</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Desert_Dunes_%28Unsplash%29.jpg">Desert Dunes</a></td><td>Browser window</td></tr>
<tr><th scope="row"><a href="https://unsplash.com/@ecasap">Elaine Casap</a></th><td><a href="https://commons.wikimedia.org/wiki/File:Solo_Adventures_in_the_Desert_%28Unsplash%29.jpg">Solo Adventures in the Desert</a></td><td>Browser window</td></tr>
</tbody>
</table>

We cropped and coloured the wallpapers. The photographers have no part in Beonux and do not endorse it. The sixth wallpaper, Golden light, is our own drawing. The [full record](https://github.com/beonux/beonux-wallpapers/blob/d917b37918f9ed52d228e29c0875e0812085318f/CREDITS.md) has the date and the proof for each wallpaper.

</div>
</section>
