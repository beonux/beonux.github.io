# beonux.github.io · verification notes

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Desktop tour | 3840 × 2160 GIF | Six views of Beonux Shell |

Run `make check` and inspect the generated home page, press page, sitemap and robots file. The [desktop recording notes](https://github.com/beonux/beonux-shell/blob/feat/v0.0.1/docs/DEMO.md) describe the capture. Check resolution with `magick identify` on the downloaded GIF. It measures image dimensions, not interactive frame rate.

Record the commit with `git rev-parse HEAD`, the environment and the complete output. A successful source check cannot establish desktop speed, hardware compatibility or recovery after a power loss.

## Website release candidate, 25 December 2026

These results cover the local v0.0.1 website candidate based on `d3f59f4` and its working-tree changes. Lighthouse CI 0.18.0 ran Lighthouse 13.9.0 with mobile throttling and a fresh browser context for each run. Each page had three runs.

| Page | Performance | Accessibility | Best practices | SEO | Median largest contentful paint |
| --- | ---: | ---: | ---: | ---: | ---: |
| English homepage | 100 | 100 | 100 | 100 | 1.65 s |
| French homepage | 100 | 100 | 100 | 100 | 1.65 s |
| Desktop tour | 100 | 100 | 100 | 100 | 1.05 s |
| Live USB guide | 100 | 100 | 100 | 100 | 1.05 s |

Each score is the lowest of its three runs. The accessibility scan covered 24 English and French routes in each of the two themes and reported zero automated WCAG violations. The 26-route layout and readability suite included the two former pricing addresses. Keyboard checks covered the search results, empty state and focus after Escape.

The desktop film played at 3840 × 2160 and the mobile film at 1280 × 720. Both played for 17.6 seconds. Neither transferred video before play. The homepage Reader View retained all 42 checked paragraphs and headings in each language.

Run the [release workflow checks](RUNBOOK.md#website-launch-on-beonuxcom) to repeat the mobile measurements. Public search indexing, field Web Vitals and testing with people who rely on assistive technology require separate evidence.

## Whole-site Lean release gate, 26 December 2026

The Lean kernel accepted 189 concrete propositions for the local v0.0.1 candidate. The certificate covers 26 measured routes, 29 built HTML files and eight permanent redirect rules. The public build fingerprint is `75cde2cfafbddb4fab67889fd6286ec50d95e991c594939be3ae81f237bcbcb9`.

All 78 mobile Lighthouse runs scored 100 for performance, accessibility and best practices. All 22 indexable routes scored 100 for SEO in every run. Two error routes and two retired routes carried their intended noindex instruction. The slowest LCP was 1.655 seconds and the largest CLS was 0.053052.

The 104 axe scans reported zero automated violations. Scrolling the homepage captions into view produced 64 additional contrast and visibility observations. The lowest caption contrast was 14.578 to 1. Negative-control copies with a missing French HTML file or altered body leading were rejected by Lean.

The [verification guide](WEBSITE-VERIFICATION.md) describes how to reproduce the release gate and replay its certificates.
