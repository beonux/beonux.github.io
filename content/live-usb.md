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
title: "Try Beonux Linux from USB on a PC or Intel Mac"
description: "Try the Beonux Linux desktop from a USB stick while your own system stays on its drive. See what your computer needs and how to go back afterwards."
layout: "page"
nav_pricing: "true"
eyebrow: "First boot"
headline: "Try Beonux before you install it."
lead: "Run the whole desktop from a USB stick. Your usual system stays on its drive. If you like it, install it later. If not, shut down and take out the stick."
tour_label: "Desktop tour"
en_path: "/live-usb/"
fr_path: "/fr/live-usb/"
chapter_anchor: "hardware"
chapter_cta: "Check your hardware"
---

<nav class="chapter-nav" aria-label="On this page"><a href="#test">Where to start</a><a href="#hardware">Hardware requirements</a><a href="#works">Printer, sound and Wi-Fi</a><a href="#usb">The USB stick</a><a href="#desktop">Your first live session</a><a href="#install">Install</a><a href="#return">Go back</a></nav>

<section class="guide-row" id="test">
<h2>Where to start</h2>
<div class="chapter-copy article-body">

<p class="tagline">Give it an afternoon.</p>

[Take the desktop tour](/tour/) first. It runs in your browser and takes a few minutes.

Like what you see? You need a spare USB stick, a copy of the files you care about and a free afternoon.

</div>
</section>

<section class="guide-row comparison" id="hardware">
<h2>Hardware requirements</h2>
<div class="chapter-copy article-body">

<p class="tagline">Is your computer ready?</p>

<table>
<caption>What your computer needs</caption>
<thead><tr><th scope="col">Part</th><th scope="col">You need</th></tr></thead>
<tbody>
<tr><th scope="row">Processor</th><td>Intel Core from 2013 or later, or AMD Ryzen. Experts call this level x86-64-v3.</td></tr>
<tr><th scope="row">Newer AMD chips</th><td>Zen 4 and Zen 5 have a version of their own, called znver4.</td></tr>
<tr><th scope="row">Graphics</th><td>Intel or AMD. NVIDIA’s own driver is not included yet.</td></tr>
<tr><th scope="row">Memory</th><td>8 GB advised. We test with 4 GB, in a virtual machine.</td></tr>
<tr><th scope="row">Startup</th><td>UEFI, which almost every PC since 2013 has. Turn Secure Boot off in the same menu.</td></tr>
<tr><th scope="row">USB stick</th><td>8 GB or more</td></tr>
<tr><th scope="row">Disk, to install</th><td>At least 30 GB, on a drive you can erase</td></tr>
<tr><th scope="row"><a href="/intel-mac/">Intel Mac</a></th><td>Should run on most models from late 2013 to 2020. We haven’t tried one yet.</td></tr>
<tr><th scope="row">Apple silicon Mac</th><td>Not supported: M-series chips are a different kind of processor</td></tr>
</tbody>
</table>

Before you turn Secure Boot off, find your [BitLocker recovery key](https://support.microsoft.com/en-us/windows/find-your-bitlocker-recovery-key-6b71ad27-0b89-ea08-f143-056f5ab347d6). Keep it somewhere other than this PC, because Windows may ask for it at its next start.

On Windows, open Settings, System, then About to read the name of your processor. On a Mac, open the Apple menu, then About This Mac.

</div>
</section>

<section class="guide-row comparison" id="works">
<h2>Printer, webcam, sound and Wi-Fi</h2>
<div class="chapter-copy article-body">

<p class="tagline">Your things, plugged in and tried.</p>

<table>
<caption>What Beonux supports</caption>
<thead><tr><th scope="col">Device</th><th scope="col">What to expect</th></tr></thead>
<tbody>
<tr><th scope="row">Printer</th><td>Modern printers work over USB or the network, with no driver to install.</td></tr>
<tr><th scope="row">Wi-Fi and Bluetooth</th><td>Built in for the most common makes. A Mac with a T2 chip needs <a href="/intel-mac/#t2">files from its own macOS</a>.</td></tr>
<tr><th scope="row">Sound and microphone</th><td>Built in for laptops, desktop PCs and Intel Macs</td></tr>
<tr><th scope="row">Webcam</th><td>Most USB and laptop cameras</td></tr>
<tr><th scope="row">Sleep</th><td>The screen locks before the computer sleeps.</td></tr>
<tr><th scope="row">Disk encryption</th><td>The installer can protect your disk with a passphrase.</td></tr>
</tbody>
</table>

Linux can’t promise every device. That is why the USB stick comes first: try your own printer, camera and headphones before you install.

</div>
</section>

<section class="guide-row" id="desktop-pc">
<h2>Desktop PCs and notebooks</h2>
<div class="chapter-copy article-body">

<p class="tagline">Try the screens and speakers you use every day.</p>

Plug in the screens, speakers and network you use every day. Drag a window from one monitor to the other. Is the text sharp? Does the sound come from the right place?

On a laptop, pull out the charger. Close the lid, make a coffee and open it again. Wi-Fi should be waiting for you.

</div>
</section>

<section class="guide-row" id="usb">
<h2>The USB stick</h2>
<div class="chapter-copy article-body">

<p class="tagline">Three steps, and it’s ready.</p>

An ISO is a complete system in one file. A USB writing tool turns it into a stick your computer can start from. Writing it erases everything on that stick.

1. <a class="page-link" href="/release/#media">Download the version for your processor</a>
2. [Check its signature](/release/#verify), so you know it is ours.
3. Unplug your other drives. In Fedora Media Writer, choose the file and pick your stick by its size.

<p class="page-links"><a href="/release/#notify">Hear about new versions</a></p>

</div>
</section>

<section class="guide-row" id="desktop">
<h2>Your first live session</h2>
<div class="chapter-copy article-body">

<p class="tagline">Nothing is installed. Look around.</p>

Choose the stick in your computer’s startup menu. Close the installer window and the desktop is yours. Open an app, play a song, dim the screen.

Files you save here may disappear when you shut down. Don’t open your computer’s own drives. Beonux includes a hardware check for sound, Wi-Fi, brightness and sleep. Write down anything it misses.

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
<h2>Install Beonux</h2>
<div class="chapter-copy article-body">

<p class="tagline">This erases a whole drive. Back up first.</p>

The installer takes over an entire drive and erases what’s on it. It can’t share a drive with Windows or macOS. Use a spare drive or a second computer.

1. Copy your files to another disk, and open one to check the copy.
2. Start from the USB stick and open the installer.
3. Read the drive’s name and size twice before you confirm.

When it finishes, take out the stick and restart.

<p class="page-links"><a href="/platform/#update">See how updates work</a> <a href="/contact/">Report your results</a></p>

</div>
</section>

<section class="guide-row" id="return">
<h2>Go back to Windows or macOS</h2>
<div class="chapter-copy article-body">

<p class="tagline">Leave whenever you like. Here is how.</p>

<h3>After a USB trial</h3>

Shut down, pull out the stick and start your computer. Windows or macOS opens as before. On a PC, turn Secure Boot on again if you turned it off.

<h3>After installing on a spare drive</h3>

Choose your old drive in the startup menu. Your system is still there.

<h3>After installing over your old system</h3>

That system is gone, so you install it again. First copy your files from Beonux to another disk. For Windows, make a USB stick with [Microsoft’s tool](https://support.microsoft.com/en-us/windows/create-installation-media-for-windows-99a58364-8c02-206f-aa6f-40c3b507420d) on another PC. For a Mac, start [macOS Recovery](https://support.apple.com/en-gb/102655) and choose to reinstall macOS.

This is not the same as undoing a Beonux update. For that, see [how recovery works](/platform/#update).

</div>
</section>

