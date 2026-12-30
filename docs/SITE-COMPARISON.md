# How beonux.com compares

Measured on 27 December 2026 by Claude, who also did much of the work on this site. Each site is judged on its operating system page: the [Beonux preview](https://beonux-website-preview.team-rousseau-account.workers.dev/) at `39b7d37`, [macOS](https://www.apple.com/os/macos/), [ChromeOS Flex](https://chromeos.google/products/chromeos-flex/), [Ubuntu Desktop](https://ubuntu.com/desktop) and [CachyOS](https://cachyos.org/). One page says little about a whole site, and nothing about the system behind it.

## Scores

| Category | Beonux | Apple | Google | Ubuntu | CachyOS | How it is scored |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Accessibility | 10 | 2 | 4 | 10 | 6 | Five checks |
| Search signals | 10 | 9 | 9 | 8 | 5 | Ten checks |
| Privacy and security | 10 | 7.1 | 2.9 | 5.7 | 7.1 | Seven checks |
| Works for everyone | 10 | 6.7 | 3.3 | 0 | 3.3 | Three checks |
| Speed | 10 | 7.4 | 9.6 | 6.8 | 9.8 | Median of three runs, out of ten; ours was measured again, see below |
| Content | 8.8 | 9.0 | 9.4 | 9.2 | 8.6 | Judgement, from [the content scorecard](CONTENT-SCORECARD.md) |
| Design | 8 | 9 | 8 | 7 | 8 | Judgement; ours stops at 8 until outside readers confirm it |
| Ready to use | 2 | 10 | 10 | 10 | 10 | Can a visitor reach the site at its address and get the system today? |

The Beonux speed score is not measured like the other four. On 27 December, from the same computer as the others, Beonux scored 9.7. That run led to a fix. On 28 December GitHub measured the deployed preview at `df394a0`: 100, 100 and 100 on the English homepage. GitHub's network is closer to the servers. The other sites were not measured again, so 10 against 9.8 does not show that Beonux is faster than CachyOS.

Ready to use gives Beonux 2 for its working preview. The site has no public address until launch, and launch waits for a signed image. None exists yet.

## What was measured

| Measure | Beonux | Apple | Google | Ubuntu | CachyOS |
| --- | ---: | ---: | ---: | ---: | ---: |
| Lighthouse speed, three runs on 27 December | 96, 97, 99 | 73, 75, 74 | 96, 97, 94 | 68, 67, 91 | 98, 96, 98 |
| Largest picture or text, median | 2.46 s | 4.21 s | 1.48 s | 4.71 s | 1.67 s |
| Downloaded, median | 267 KB | 1,782 KB | 1,048 KB | 624 KB | 521 KB |
| Kinds of axe fault, WCAG 2.2 AA | 0 | 4 | 2 | 0 | 0 |
| Lighthouse accessibility | 100 | 91 | 93 | 100 | 100 |
| Sideways scroll at 320 pixels | 0 | 0 | 0 | 0 | 49 px |
| Buttons and links under 24 pixels high | 0 | 6 | 0 | 0 | 1 |
| Cookies on a first visit | 0 | 6 | 5 | 4 | 0 |
| Main headings | 1 | 1 | 32 | 1 | 1 |
| Words shown without JavaScript | 100 % | 99 % | 38 % | 85 % | 100 % |

## The checks

- **Accessibility:** no axe fault in the light setting, none in the dark one, Lighthouse accessibility at 100, no sideways scroll at 320 pixels, no small target.
- **Search signals:** Lighthouse SEO at 100, title up to 60 characters, description of 120 to 160, one main heading, canonical address, language alternates, structured data, sharing tags, a real 404 and an XML sitemap. The preview hides itself from search on purpose, so Beonux takes its Lighthouse figure from the release check.
- **Privacy and security:** no cookie on a first visit, no outside analytics or advertising host, a script policy without `unsafe-inline`, HTTPS-only rule, `nosniff`, a referrer policy and a `security.txt`. The HTTPS-only rule for Beonux is read at beonux.com. The rule for Google is the browsers' built-in list for `.google`.
- **Works for everyone:** at least 95 % of the words without JavaScript, colours that follow the visitor's light or dark setting, and two or more languages. Apple lists about 90 language versions and Beonux has two.

## How it was measured

Lighthouse 13.9.0 loaded each page as a phone three times, taking the sites in turn, in a clean Chromium. This computer adds about 254 KB of script to most sites in ordinary Chrome, so runs made there were thrown away. The nearest Cloudflare servers were about 0.15 seconds away, which slows a site that uses two hosts. Three runs on one line are a sample. Results differ elsewhere: from GitHub, all 78 local runs of Beonux scored 99 or 100.

## What the comparison changed

- The theme script stood above the security policy and held up the picture and the styles by a full round trip. It now comes after them.
- The release check measured a copy on the same machine. A new step measures the deployed preview from GitHub with the same rule. Its first load on a new machine is a warm-up, which is shown but not judged. On 28 December that load scored 77, and the 12 judged loads scored 99 or 100.
- The generator left 92 robots, feed and sitemap copies in page folders. They are gone.

## What still stands between Beonux and 10

| Category | What 10 takes | Who or what it needs |
| --- | --- | --- |
| Content | A signed image, results on named machines, and four of five readers who can explain the difference | P1.1, P1.2, P1.11 |
| Design | Outside readers who confirm it | P1.11 |
| Ready to use | A signed image, then the launch | P1.1, P0.5 |

Accessibility holds its 10 on automated checks and a VoiceOver test. Nobody has tested NVDA on Windows yet (P0.7).
