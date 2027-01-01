---
name: "Beonux"
short_name: "BX"
author: "Beonux"
date: "2026-12-20"
updated: "2027-01-01"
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
title: "Privacy on the Beonux website"
description: "No account and no analytics script. See what the Beonux website keeps on your device, and what leaves it when you follow a link."
layout: "page"
nav_platform: ""
eyebrow: "Website privacy"
headline: "What you search for is your business."
lead: "No account. No analytics script. Here is the little this website keeps on your device, and what leaves it when you follow a link."
tour_label: "Desktop tour"
en_path: "/privacy/"
fr_path: "/fr/privacy/"
chapter_anchor: "search"
chapter_cta: "Read about search"
---

<section class="guide-row" id="search">
<h2>Search and appearance</h2>
<div class="chapter-copy article-body">

<p class="tagline">Your words stay in the tab.</p>

Search runs in your browser. It downloads an index, then looks for your words without sending them anywhere. Close the tab and they’re gone.

The homepage asks your browser if you use a Mac or a PC. It then marks the right answer for you. That stays in your browser too.

We remember one thing: the theme you choose, saved on your device under `theme`. Pick the system theme to clear it. For the desktop itself, read the [system guide](/platform/).

</div>


```mermaid
sequenceDiagram
    accTitle: Where a search runs
    autonumber
    %% you: ingress
    %% tab: security
    %% site: storage
    participant you as You
    participant tab as This tab
    participant site as beonux.com
    you->>tab: Open search
    activate tab
    tab->>site: Get the index
    site-->>tab: Send it
    you->>tab: Type a word
    tab->>tab: Look for it
    tab-->>you: Show pages
    deactivate tab
```

Figure 1. Where a search runs - your words stay in this tab, and only the index comes from the site.

**Legend:** blue: you; green: your browser tab; grey: our website; solid line: a request; dotted line: a reply.

**Terms & units:** Index: the list of words and pages that search reads. Tab: the page open in your browser.

</section>

<section class="guide-row" id="requests">
<h2>Links you open</h2>
<div class="chapter-copy article-body">

<p class="tagline">You choose what leaves.</p>

To show a page, our host receives a request for its text, fonts and images. Images come from CloudCDN. The issue form sends your title to GitHub, where you can review it before posting.

</div>
</section>

<section class="guide-row" id="desktop">
<h2>The Beonux desktop</h2>
<div class="chapter-copy article-body">

<p class="tagline">What your computer connects to.</p>

This page is about the website. The desktop goes online too.

- **Clock:** it asks Cloudflare and two public time services, in Germany and Sweden.
- **Website names:** your router looks up their addresses. For encrypted lookups at Cloudflare, turn on Private lookups in System Settings. Turn it off for a hotel’s Wi-Fi sign-in page.
- **Updates:** it looks on GitHub soon after it starts, then once a day. It installs nothing until you say so. GitHub is also asked when you look for a newer list of parts.
- **Weather:** it is off until you turn it on. Then it comes from Open-Meteo, for the city of your time zone or the place you choose. Finding your place on the map uses other services.
- **Music:** the player card can fetch cover pictures from Apple Music, iTunes and YouTube.
- **Lyrics:** they stay off until you turn them on in the settings. The song’s title, artist, album and length may then go to six services. They are Better Lyrics, Unison, LyricsPlus, LRCLIB, KuGou and YouTube Music. You can switch off each one.
- **List of apps:** once Beonux is installed, it gets the list of apps from Flathub after your first sign-in, about 54 MB. The store then has it when you open it.
- **Apps:** Bazaar gets them, and their pictures, from Flathub. It also contacts its own site, usebazaar.org. Each app makes its own connections. Once you have installed an app, Beonux asks Flathub once a day whether there is an update for it.

We also recorded two test versions, for about an hour each. They contacted the clock services, Open-Meteo and GitHub. With the app store open, they contacted Flathub and usebazaar.org too. When we looked at apps in the store, their pictures came from imgproxy.flathub.org.

These records can’t show everything. We didn’t install an app, and some pictures may come from elsewhere. This list may not be complete yet.

</div>
</section>

<section class="guide-row" id="contact">
<h2>Your questions</h2>
<div class="chapter-copy article-body">

<p class="tagline">Ask us anything about your data.</p>

For questions about your data, email [contact@beonux.com](mailto:contact@beonux.com). Remove account details and private files from public reports.

</div>
</section>
