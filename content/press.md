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
title: "Beonux project brief | Desktop evidence and pilot tests"
description: "Beonux in brief: what the Linux desktop does today, what still needs proof, real 5K captures, the press kit and how to run a pilot."
layout: "page"
nav_press: "true"
eyebrow: "Project brief"
headline: "Look closely. That’s the point."
lead: "Beonux is a Linux desktop built around the person using it. Here is what runs today, what we still have to prove and everything you need to tell the story."
tour_label: "Desktop tour"
en_path: "/press/"
fr_path: "/fr/press/"
chapter_anchor: "preview"
chapter_cta: "Explore the project"
---

<nav class="chapter-nav" aria-label="On this page"><a href="#preview">The running desktop</a><a href="#pilot">A small pilot</a><a href="#milestones">Before a rollout</a><a href="#partners">Press and partners</a></nav>

<section class="guide-row" id="preview">
<h2>The running desktop</h2>
<div class="chapter-copy article-body">

<p class="tagline">Real pixels. Real desktop.</p>

Every picture of the desktop is a capture of Beonux running, not a mock-up. Open them at full size and look around. Start with the [tour](/tour/) or the [4K demo](https://cloudcdn.pro/beonux-shell/v1/images/demo-0.0.1.gif).

The [source code](https://github.com/beonux) is public, from the image to the icons. You can also read [how we recorded the captures](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md).

</div>
</section>

<section class="guide-row" id="pilot">
<h2>A small pilot</h2>
<div class="chapter-copy article-body">

<p class="tagline">One person. One real day.</p>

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

<p class="tagline">Ask for proof. We do.</p>

Before you give Beonux to a team, look for a signed image and results from your exact hardware. Neither exists yet.

Then test the thing that matters most. Save a file, install an update, go back and open the file again. The [release checklist](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) covers each step.

</div>
</section>

<section class="guide-row" id="partners">
<h2>Press and partners</h2>
<div class="chapter-copy article-body">

<p class="tagline">Everything for your story.</p>

The [press kit](https://github.com/beonux/beonux-press/tree/cbbbfe6e1f3b533009a2b45c0b055fb24a29baaf) has the facts, the logo and a guide for reviewers. Want to test Beonux on your hardware? [Write to us](/contact/) and tell us what you’d like to learn.

</div>
</section>
<section class="guide-row" id="method">
<h2>How we made this</h2>
<div class="chapter-copy article-body">

<p class="tagline">Real captures. Clear limits.</p>

The six 5,120 × 2,880 captures came from a software-rendered Linux arm64 session. The launcher showed sample app entries. The session had no network or audio devices.

The opening picture shows a separate session, with a sample novel, a file manager and an added editor. The laptop is drawn and is no real model. Its screen is one real capture. The windows outside the screen are captures too, placed where the row puts them.

The pictures show how the controls work. To find out whether Wi-Fi or sound works on your Mac or PC, use the [USB test guide](/live-usb/). The [capture notes](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md) list the setup and render steps.

[Sebastien Rousseau](https://sebastienrousseau.com/) maintains the project. AI assisted with drafting these guides from the project sources and vendor documentation. Human editorial review of this revision is pending before publication.

</div>
</section>
