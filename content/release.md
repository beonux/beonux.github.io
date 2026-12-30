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
title: "Download Beonux 0.0.1 | Free Linux desktop for USB"
description: "Download Beonux 0.0.1, a free Linux desktop for PCs and Intel Macs. Choose the version for your processor, check its signature and try it from USB."
software: "true"
layout: "page"
nav_release: "true"
nav_platform: ""
eyebrow: "Version 0.0.1 (Prodigy)"
headline: "Download Beonux."
lead: "It is free. Choose the version for your processor and check that the file is ours. Then write it to a USB stick."
tour_label: "Desktop tour"
en_path: "/release/"
fr_path: "/fr/release/"
chapter_anchor: "media"
chapter_cta: "Choose your version"
---

<section class="guide-row comparison" id="media">
<h2>Choose your version</h2>
<div class="chapter-copy article-body">

<p class="tagline">Two files. Your processor decides.</p>

<table>
<caption>Which file to download</caption>
<thead><tr><th scope="col">Version</th><th scope="col">Choose it for</th></tr></thead>
<tbody>
<tr><th scope="row">x86-64-v3</th><td>A PC with an Intel Core chip from 2013 or later, a PC with an AMD Ryzen, or an <a href="/intel-mac/">Intel Mac</a> from late 2013 or later (not tried yet)</td></tr>
<tr><th scope="row">znver4</th><td>A PC with an AMD Zen 4 or Zen 5 chip</td></tr>
</tbody>
</table>

[Download from GitHub](https://github.com/beonux/beonux-core/releases/latest). Take `SHA256SUMS` too. It holds the code of every file, so you can check yours.

Not sure which AMD chip you have? The x86-64-v3 version works on both. [See what your computer needs](/live-usb/#hardware).

</div>
</section>

<section class="guide-row" id="verify">
<h2>Verify a download</h2>
<div class="chapter-copy article-body">

<p class="tagline">Make sure the file is ours.</p>

<h3>Did it arrive whole?</h3>

Every file has a code, its SHA-256. If anything in the file changes, so does the code. Yours must match the line for your file in `SHA256SUMS`.

1. Open PowerShell on Windows, or Terminal on a Mac.
2. Type `Get-FileHash` on Windows, or `shasum -a 256` on a Mac, then a space.
3. Drag the file into the window and press Enter.

Windows shows the letters as capitals, a Mac does not. That makes no difference.

<h3>Did we make it?</h3>

The code can’t tell you that. Our signature can. You need the free program GnuPG, which most Linux systems have. From the download page, take `SHA256SUMS.asc` and [our key](https://github.com/beonux/beonux-core/blob/540e8de3134329e393188ea73d00f76b8ad82179/mkosi.extra/usr/share/beonux/keys/beonux-release.pub) as well.

Put all the files in one folder. On Linux, open a terminal there and type:

```sh
gpg --import beonux-release.pub
gpg --verify SHA256SUMS.asc SHA256SUMS
sha256sum --ignore-missing -c SHA256SUMS
```

The answer to the second line names a key. Its fingerprint must be this one, which our [handbook](https://github.com/beonux/beonux-wiki/blob/edd0931175325480740b91d9711089a157fac7c5/content/installation.md) shows too:

```text
E6A8 C8FD EBD4 A081 C22C
58F9 6BA7 11AF 81E1 56AE
```

GnuPG also warns that it doesn’t know this key yet. That is normal.

On Windows or a Mac, use the first two lines, because you have checked the code already.

**Is one of them wrong? Stop there.** Don’t use the file, and [tell us](/contact/). If all is well, [prepare the USB stick](/live-usb/#usb).

</div>


```mermaid
flowchart TB
    accTitle: From download to USB
    download["<b>Get the ISO</b><br/>Take SHA256SUMS and its .asc"]:::ingress
    shield["<b>Check the signature</b><br/>If it fails, stop here"]:::security
    usb["<b>Write the USB</b><br/>This erases the stick"]:::control
    download --> shield --> usb
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
```

Figure 1. From download to USB - check the signature before you write the stick, and stop if it fails.

**Legend:** blue: what you download; green: a check; amber: a step that changes the stick; solid line: the order.

**Terms & units:** ISO: one file that holds a whole system. SHA-256: a fingerprint of the file. .asc: the file with our signature. USB: the stick your computer starts from.

</section>

<section class="guide-row" id="support">
<h2>Support</h2>
<div class="chapter-copy article-body">

<p class="tagline">Free, and brand new. Keep a second computer.</p>

Version 0.0.1 (Prodigy) is our first release. We haven’t set a support period yet, so don’t rely on Beonux as your only computer.

If something doesn’t work, [tell us](/contact/). If you want to leave, see [how to go back](/live-usb/#return).

</div>
</section>

<section class="guide-row" id="notify">
<h2>Hear about new versions</h2>
<div class="chapter-copy article-body">

<p class="tagline">Two ways, and neither gives us your email.</p>

- **In a feed reader:** add the [release feed](https://github.com/beonux/beonux-core/releases.atom).
- **On GitHub:** sign in, open the [release page](https://github.com/beonux/beonux-core/releases), then choose Watch, Custom and Releases. GitHub will notify you.

</div>
</section>

<section class="guide-row" id="evidence">
<h2>What has been tested</h2>
<div class="chapter-copy article-body">

<p class="tagline">See what passed, and what is still open.</p>

The [release checks](https://github.com/beonux/beonux-core/blob/88be0aaef9320ac90161ae40ec1121b2537fba55/docs/RELEASE-CHECKS.md) list every test of this version, with the ones still open.

The [5K captures](https://github.com/beonux/beonux-shell/blob/main/docs/DEMO.md) come from a running desktop. The moving windows on the homepage and in the tour film are drawn, with sample content.

</div>
</section>
