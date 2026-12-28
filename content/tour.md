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
title: "Beonux desktop tour | Open apps and arrange windows"
description: "Look around the Beonux desktop in your browser. Open apps in a few letters, scroll through windows that keep their width and switch from dark to light."
layout: "tour"
nav_solutions: ""
eyebrow: "Desktop tour"
headline: "Come in. Look around."
lead: "Open an app, spread out your work and make the place your own. Everything here comes from a running Beonux desktop, and you don’t need to install a thing."
nav_tour: "true"
tour_label: "Desktop tour"
en_path: "/tour/"
fr_path: "/fr/tour/"
---

<nav class="chapter-nav" aria-label="Tour chapters"><a href="#boot">Boot</a><a href="#first">Overview</a><a href="#windows">Layouts</a><a href="#launcher">Launcher</a><a href="#controls">Controls</a><a href="#appearance">Themes</a><a href="#apps">Apps</a><a href="#daily">Everyday tools</a><a href="#keys">Shortcuts</a><a href="#core">Updates</a><a href="#next">Try it</a></nav>

<section class="tour-chapter" id="film"><h2>The desktop in 18 seconds</h2><p class="tagline">The whole desktop. One short film.</p>
<video class="tour-film" controls playsinline preload="none" width="3840" height="2160" poster="https://cloudcdn.pro/beonux/v1/images/tour/desktop-800-0.0.1.webp" aria-label="The desktop in 18 seconds">
<source src="https://cloudcdn.pro/beonux/v1/images/tour/beonux-desktop-mobile-0.0.1.mp4" type="video/mp4" media="(max-width: 640px)">
<source src="https://cloudcdn.pro/beonux/v1/images/tour/beonux-desktop-4k-0.0.1.mp4" type="video/mp4">
<track kind="captions" srclang="en" label="English" src="/captions/desktop-en.vtt">
</video>
<details class="capture-disclosure"><summary>Read the six views</summary><ol><li>The Dusk desktop, top bar and dock.</li><li>The launcher shows the available apps.</li><li>The Control Centre groups quick settings.</li><li>The Appearance panel shows Dusk.</li><li>The Appearance panel shows Porcelain.</li><li>The Porcelain desktop, top bar and dock.</li></ol></details>
</section>

<section class="tour-chapter" id="boot"><h2>Startup</h2><p class="tagline">One small b. Then you’re home.</p><p>No scrolling text. A single b waits in the centre of the screen. Curious? Press Esc to read what the system is doing.</p><p>Sign in, and the desktop opens in Dusk. A bar above, a dock below. All the space between is yours.</p></section>

<section class="tour-chapter" id="first"><h2>The dock and the bar</h2><p class="tagline">Your work in the middle. Everything else at the edges.</p><p>The dock holds the apps you use most. The bar has your workspaces on the left, your controls and the time on the right. Its centre stays empty, so your eyes can too.</p><p>Super is the key to everything here. It’s ⌘ on an Apple keyboard and the Windows key on a PC.</p></section>



<section class="tour-chapter" id="launcher"><h2>App launcher</h2><p class="tagline">Think of it. Open it.</p><p>Press Super + Space, type a few letters and press Enter. You never have to remember where an app lives.</p><p>It finds more than apps. Type ? to jump to a setting, or cb to search what you’ve copied. For your files, Super + E opens Yazi, which you drive from the keyboard.</p><details class="capture-disclosure"><summary>Inspect the launcher in 5K</summary><figure class="capture"><a href="https://cloudcdn.pro/beonux-shell/v1/images/launcher-0.0.1.webp" aria-label="The launcher with its search field and list of apps"><img src="https://cloudcdn.pro/beonux/v1/images/tour/launcher-1600-0.0.1.webp" srcset="https://cloudcdn.pro/beonux/v1/images/tour/launcher-800-0.0.1.webp 800w, https://cloudcdn.pro/beonux/v1/images/tour/launcher-1600-0.0.1.webp 1600w, https://cloudcdn.pro/beonux/v1/images/tour/launcher-2560-0.0.1.webp 2560w, https://cloudcdn.pro/beonux/v1/images/tour/launcher-3840-0.0.1.webp 3840w, https://cloudcdn.pro/beonux-shell/v1/images/launcher-0.0.1.webp 5120w" sizes="(max-width: 900px) 96vw, (max-width: 1680px) 90vw, (max-width: 1727px) 1500px, (max-width: 4266px) 90vw, 3840px" width="5120" height="2880" alt="The launcher with its search field and list of apps" loading="lazy" decoding="async"></a><figcaption>The launcher with its search field and list of apps · Open in 5K</figcaption></figure></details>

```mermaid
flowchart TB
    accTitle: Open an app
    keyboard["<b>Press Super + Space</b><br/>Super is ⌘ on a Mac"]:::ingress
    search["<b>Type a few letters</b><br/>Or ? to find a setting"]:::control
    enter["<b>Press Enter</b><br/>The app opens"]:::security
    keyboard --> search --> enter
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
```

Figure 1. Open an app - three steps on the keyboard take you from any window to the app you want.

**Legend:** blue: where you start; amber: what you type; green: the app is open; solid line: the order.

**Terms & units:** Super: the Windows key on a PC, or ⌘ on an Apple keyboard.

</section>

<section class="tour-chapter" id="controls"><h2>Control Centre</h2><p class="tagline">One panel. The whole mood.</p><p>A call is starting. Press Super + A, silence the alerts, turn up the sound and join Wi-Fi without opening Settings. Brightness, Bluetooth and dark mode are there too.</p><p>Missed something? Super + N shows your recent notifications.</p><figure class="capture control-detail"><a href="https://cloudcdn.pro/beonux/v1/images/tour/quick-controls-1816-0.0.1.webp" aria-label="Control centre detail showing Do not disturb, Keep Awake and Dark mode"><img src="https://cloudcdn.pro/beonux/v1/images/tour/quick-controls-800-0.0.1.webp" srcset="https://cloudcdn.pro/beonux/v1/images/tour/quick-controls-800-0.0.1.webp 800w, https://cloudcdn.pro/beonux/v1/images/tour/quick-controls-1816-0.0.1.webp 1816w" sizes="(max-width: 800px) 92vw, 800px" width="1816" height="526" alt="Control centre detail showing Do not disturb, Keep Awake and Dark mode" loading="lazy"></a><figcaption>Control centre detail showing Do not disturb, Keep Awake and Dark mode</figcaption></figure></section>

<section class="tour-chapter" id="appearance"><h2>Dusk and Porcelain</h2><p class="tagline">Dusk falls. Porcelain wakes.</p><p>One switch changes the light in the room. Dusk is deep and calm. Porcelain is warm and bright. Colours, wallpaper and icons move together, while everything stays where it was.</p><p>Need more contrast, less transparency or calmer menus? Each has its own switch in Appearance.</p><details class="capture-disclosure"><summary>Compare both desktop themes in 5K</summary><div class="theme-proofs"><figure class="capture"><a href="https://cloudcdn.pro/beonux-shell/v1/images/desktop-0.0.1.webp" aria-label="Dusk desktop"><img loading="lazy" decoding="async" width="5120" height="2880" src="https://cloudcdn.pro/beonux/v1/images/tour/desktop-800-0.0.1.webp" srcset="https://cloudcdn.pro/beonux/v1/images/tour/desktop-800-0.0.1.webp 800w, https://cloudcdn.pro/beonux/v1/images/tour/desktop-1600-0.0.1.webp 1600w, https://cloudcdn.pro/beonux/v1/images/tour/desktop-2560-0.0.1.webp 2560w, https://cloudcdn.pro/beonux/v1/images/tour/desktop-3840-0.0.1.webp 3840w" sizes="(max-width: 800px) 88vw, 35vw" alt="Dusk desktop"></a><figcaption>Dusk desktop</figcaption></figure><figure class="capture"><a href="https://cloudcdn.pro/beonux-shell/v1/images/light-0.0.1.webp" aria-label="Porcelain desktop"><img loading="lazy" decoding="async" width="5120" height="2880" src="https://cloudcdn.pro/beonux/v1/images/tour/light-800-0.0.1.webp" srcset="https://cloudcdn.pro/beonux/v1/images/tour/light-800-0.0.1.webp 800w, https://cloudcdn.pro/beonux/v1/images/tour/light-1600-0.0.1.webp 1600w, https://cloudcdn.pro/beonux/v1/images/tour/light-2560-0.0.1.webp 2560w, https://cloudcdn.pro/beonux/v1/images/tour/light-3840-0.0.1.webp 3840w" sizes="(max-width: 800px) 88vw, 35vw" alt="Porcelain desktop"></a><figcaption>Porcelain desktop</figcaption></figure></div></details><details><summary>See the contrast and motion settings</summary><figure class="capture"><a href="https://cloudcdn.pro/beonux-shell/v1/images/appearance-0.0.1.webp" aria-label="Contrast, transparency and motion settings"><img src="https://cloudcdn.pro/beonux/v1/images/tour/appearance-1600-0.0.1.webp" srcset="https://cloudcdn.pro/beonux/v1/images/tour/appearance-800-0.0.1.webp 800w, https://cloudcdn.pro/beonux/v1/images/tour/appearance-1600-0.0.1.webp 1600w, https://cloudcdn.pro/beonux/v1/images/tour/appearance-2560-0.0.1.webp 2560w, https://cloudcdn.pro/beonux/v1/images/tour/appearance-3840-0.0.1.webp 3840w, https://cloudcdn.pro/beonux-shell/v1/images/appearance-0.0.1.webp 5120w" sizes="(max-width: 900px) 96vw, (max-width: 1680px) 90vw, (max-width: 1727px) 1500px, (max-width: 4266px) 90vw, 3840px" width="5120" height="2880" alt="Contrast, transparency and motion settings" loading="lazy" decoding="async"></a><figcaption>Contrast, transparency and motion settings · Open in 5K</figcaption></figure></details></section>

<section class="tour-chapter" id="apps"><h2>Apps and tools</h2><p class="tagline">Add anything. Disturb nothing.</p><p>Drop an AppImage into ~/Applications and it’s an app. Open a Distrobox and you have an Arch workspace to fill as you like. The system underneath doesn’t change.</p><p><a href="/solutions/">Plan your apps and files before switching</a></p></section>

<section class="tour-chapter" id="daily"><h2>Clipboard, captures and files</h2><p class="tagline">Small moments. Handled.</p><p>Copied something an hour ago? Super + V remembers your last 100 copies, pictures included.</p><p>Print captures part of the screen. Ctrl + Print takes all of it, and Alt + Print takes one window. Find them in Pictures, under Screenshots.</p><p>Super + Enter opens a terminal, right beside your work.</p></section>

<section class="tour-chapter" id="keys"><h2>Keyboard shortcuts</h2><p class="tagline">Learn five. Fly.</p><p>Super + H and Super + L move you along the row. Super + Tab steps back to show everything. Super + R changes a window’s width, and Super + F gives it the full width.</p><p>Keep writing on workspace one and research on workspace two. Hold <kbd>Super</kbd> and press <kbd>1</kbd> or <kbd>2</kbd> to change places. Add Shift to H or L to take a window along the row.</p><p><a href="https://github.com/beonux/beonux-settings/blob/main/usr/share/beonux/niri/config.kdl">Read the complete default key bindings</a></p></section>

<section class="tour-chapter" id="core"><h2>Your files after an update</h2><p class="tagline">The system changes. Your work doesn’t.</p><p>Updates and documents live in separate places. A new version arrives beside the one you use, ready for you to try once and decide.</p><p>Want to see for yourself? On a test machine, save a file, start the update, then go back. Your file should be waiting.</p><p>The <a href="/platform/">system guide</a> explains what is protected, what isn’t and what we still have to prove.</p></section>

<section class="tour-chapter" id="next"><h2>Your own hardware</h2><p class="tagline">You’ve seen it. Now feel it.</p><p>A picture can’t tell you how a trackpad glides or how your speakers sound. When the first signed image arrives, start it from a USB stick. Your own system stays where it is.</p><a class="btn btn-primary" href="/live-usb/">Plan my first boot</a></section>
