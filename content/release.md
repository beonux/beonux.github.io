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
title: "Beonux 0.0.1 | USB images and release status"
description: "Beonux 0.0.1 is a source preview. See when the first signed USB image arrives, which build fits your processor and how to verify it."
software: "true"
layout: "page"
nav_release: "true"
nav_platform: ""
eyebrow: "Version 0.0.1 (Prodigy)"
headline: "The source is here. The download isn’t yet."
lead: "Beonux 0.0.1 is a source preview. The first download will arrive when it’s signed and tested. Until then, take the full tour in your browser."
tour_label: "Desktop tour"
en_path: "/release/"
fr_path: "/fr/release/"
chapter_anchor: "media"
chapter_cta: "Check image availability"
---

<section class="guide-row" id="media">
<h2>USB images</h2>
<div class="chapter-copy article-body">

<p class="tagline">Good things are signed first.</p>

We won’t ask you to install something we can’t stand behind. The first image comes out when it’s signed and tested. [Explore the desktop now](/tour/), with nothing to download.

Choose x86-64-v3 for a compatible Intel or AMD PC. Choose znver4 for AMD Zen 4 or Zen 5. [Check your hardware](/live-usb/#hardware).

</div>
</section>

<section class="guide-row" id="notify">
<h2>Tell me when it’s ready</h2>
<div class="chapter-copy article-body">

<p class="tagline">You’ll know. We won’t know you.</p>

There are two ways to hear about the first image. Neither gives us your email address.

- **In a feed reader:** add the [release feed](https://github.com/beonux/beonux-iso/releases.atom).
- **On GitHub:** sign in, open the [release page](https://github.com/beonux/beonux-iso/releases), then choose Watch, Custom and Releases. GitHub will notify you.

</div>
</section>

<section class="guide-row" id="verify">
<h2>Verify a download</h2>
<div class="chapter-copy article-body">

<p class="tagline">Make sure it’s really ours.</p>

A signature proves that nobody changed the file on its way to you. Keep the ISO, its .sha256 file and its .sig file together. Confirm our key’s fingerprint somewhere other than the download page.

On Linux, open the [ISO repository](https://github.com/beonux/beonux-iso/tree/d101b9e877a793cf053efbadc510e531155a547d). Set ISO to the image path and KEY to the trusted public key path.

```sh
bash scripts/verify-iso.sh "$ISO" --sig "$ISO.sig" --pubkey "$KEY"
```

Stop if the checksum or signature fails. [Prepare the USB stick](/live-usb/#usb).

</div>


```mermaid
flowchart TB
    accTitle: From download to USB
    download["<b>Get the ISO</b><br/>Keep its .sha256 and .sig files"]:::ingress
    shield["<b>Check the signature</b><br/>If it fails, stop here"]:::security
    usb["<b>Write the USB</b><br/>This erases the stick"]:::control
    download --> shield --> usb
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
```

Figure 1. From download to USB - check the signature before you write the stick, and stop if it fails.

**Legend:** blue: what you download; green: a check; amber: a step that changes the stick; solid line: the order.

**Terms & units:** ISO: one file that holds a whole system. SHA-256: a fingerprint of the file. .sig: the file with our signature. USB: the stick your computer starts from.

</section>

<section class="guide-row" id="evidence">
<h2>What has been tested</h2>
<div class="chapter-copy article-body">

<p class="tagline">What we know. What we don’t.</p>

The desktop runs. Every [capture on this site](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md) comes from a live session at 5K. The laptop around it is an illustration.

We haven’t published results from real computers, and we haven’t proven the automatic return after a failed update. The [release checks](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) show each open test.

</div>
</section>
