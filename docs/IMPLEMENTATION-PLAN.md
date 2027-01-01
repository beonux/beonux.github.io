# beonux.github.io - Plan

**The website is well built, and visitors see only a small page in its place: launch, proof from real machines and a business decision stand between it and 10, not more polish.**

This plan covers `beonux/beonux.github.io` on `feat/v0.0.1` and the night branch on top of it, as they stood on 2027-01-01. It averages 7.0 on the five engineering categories, 6.4 on the Repository Standard and 7.7 on the 15 website categories. Every category has a route to 10 below. Some points need a person, a machine or a decision, and each of those is marked.

| Field | Value |
| --- | --- |
| Status | Draft, for the owner's review |
| As of | 2027-01-01 |
| Baseline | `beonux/beonux.github.io` at `bbe4a8a` on `feat/v0.0.1`; no release |
| Family | Beonux; this plan covers the website only (D1) |
| Owner | Sebastien Rousseau |
| Next review | 2027-01-03 |
| Plan version | 1 (history in section 14) |
| View | https://claude.ai/artifact/FswQFC6UxeSqM7g27qokeT |

**Key Figures:**

| Figure | Value | Source |
| --- | --- | --- |
| Website average | 7.7 / 10 | section 5, 15 categories, scored 2026-12-27 |
| Pages of the website at beonux.com | 0 of 68; one small page in two languages stands there | `curl -q -s`, 2027-01-01, 00:00 |
| Lowest Lighthouse performance score | 99 | 204 reports, GitHub run 53034093450 on `9ce575c`, 2026-12-31 |

**Engineering Scorecard:**

| Category | Score | Gap to 10 |
| --- | --- | --- |
| Architecture and Features | 8 | 2 |
| Performance and Resources | 8 | 2 |
| Security and Supply Chain | 7 | 3 |
| Verification and Reliability | 8 | 2 |
| Product, DX and Observability | 4 | 6 |
| **Average** | **7.0** |  |

Scored by Claude on 2026-12-26, who also did much of the work being scored. Not re-scored by the maintainer. A score that rests on a check nobody is forced to pass stops at 8.

## 1. Status

### Status on 2027-01-01

The site is written in English and French and signed on `feat/v0.0.1`. The whole release check passed on GitHub on 2026-12-31, on all 68 pages, and now runs on every push to a night branch. The site is not live. Since 2026-12-31, 23:56, beonux.com shows the small page of D25 in English and French: the owner switched the redirect off, and a check at 00:00 found no fault. From now on a production deployment is public at once. The preview answers 404. The launch waits for the signed image and has no date (D3, 2026-12-28).

In the night every drawn window left the site. The opening, "Your windows", the film, the tour, the share picture and the press room now show pictures of the real desktop, in English and French. The handbook and the press room carry the same opening. The owner approved the opening and every new sentence. Since 2027-01-01 every picture and both films come from one image, `beonux-core` `98af67d`, run 53045080238. They wait for the owner's yes to be published. This work is on `night/2026-12-31`, unsigned.

**NVIDIA cards are not supported in 0.0.1**, and every page that names a computer says so, in both languages (D26). The release day was read through as a stranger on 2027-01-01. It takes about seven hours, and `docs/LAUNCH-DAY.md` was corrected. One blocker came out and is solved: three statements about updates asked for a newer version, and they wait for 0.0.2 (D28).

The first hour was walked through as a stranger too, from the download to the installed computer: 19 steps, of which the USB guide named 12 and now names 18. **The image is published as `.raw.xz`, not `.raw.zst`.** Fedora Media Writer 5.3.2 and balenaEtcher 2.1.12 do not unpack `.zst`, as their source shows, so the USB guide could not have worked. No real stick has been written yet. A keyboard choice at the sign-in of the stick waits for 0.0.2.

**0.0.1 is one file.** The pages offered a second one for Zen 4 that the release does not hold. A reader found it on 2026-12-31, and a test keeps it out.

Every text now has a contrast of 7 to 1, light and dark, on the screen and on paper (WCAG AAA). The lowest value was 5.5 before. The owner approved the darker accent and grey on 2026-12-31.

The Architecture page now says which parts of Beonux are written in Rust, and which are not.

During the day the site became a part of the system it describes:

- **Search is the launcher.** It looks and behaves like the one on the desktop. It finds pages, apps and every part of Beonux.
- **What Beonux is made of** lists each part with its licence and source. The list comes from the image itself. A new repository, `beonux-inventory`, holds the search, and the desktop will use the same one.
- **Fifteen pages more** describe the apps and parts we make.
- **The opening is one row of ten windows** that glides through a laptop and a display and back. New windows open with a small pop. The owner chose the movement on 2026-12-31; `scripts/make_opening.py` holds its numbers, and beonux-core builds the same into the system. It goes online only when Beonux does this on two real screens. The system can do it since `beonux-makiniri` `cb5a60a`, tried on two simulated screens only.
- **The fold wallpaper left the pages**, and the pictures of both computers.
- **The full parts list was rehearsed.** All 932 parts of image dev.283 load in 76 KB, and a search answers within 4 ms on this Mac. The site keeps its small test list until a release brings the real one.
- **The text stands still while a page loads.** The first release check of the new pages found 14 whose text jumped (run 53004051881). Each picture and the search now have their room from the start, and a test compares the sizes with the files.
- **The pages have the darker indigo and the lighter grey of the desktop**, as beonux-core image `96bdd56` shows them.
- **A release is rehearsed.** `make release` makes every file twice and compares. It publishes nothing.
- **216 packages instead of 374.** Our own script starts Lighthouse, so Lighthouse CI is gone.

- **The JavaScript has limits too.** `scripts/check_js.py` holds it to the same complexity as the Python code. The page scripts were split, and gave the same results before and after.
- **The tests run on a Mac too.** Until now CI had only Ubuntu.

The handbook will live at docs.beonux.com and has 13 manuals of our apps and parts. The owner approved their names and lead lines, and they go online with the release.

| Measure | Value | How It Was Measured |
| --- | --- | --- |
| Release | None | `git tag`; `gh release list` |
| Default branch | `main` holds one empty commit, `07c5b44`, since it was reset on 2026-12-24. The site is on pull request 7 only | `gh api repos/beonux/beonux.github.io/activity?ref=refs/heads/main`, 2026-12-30 |
| Release branch CI | Green at `c70074e`: 11 checks pass, the deployment is skipped | `gh pr checks 7`, 2026-12-30 |
| Open alerts | 0 Dependabot, 0 secret scanning, 5 code scanning: token permissions, branch protection, code review, maintained, best-practices badge | `gh api .../alerts?state=open` |
| Open issues and PRs | 0 and 1 (#7, release) | `gh issue list`, `gh pr list` |
| OpenSSF Scorecard | 6.9 on 2026-12-23 | api.securityscorecards.dev |
| Script coverage | Tests run every counted line of the Python scripts (4,661) and of the browser JavaScript (631). Shell scripts are not measured | `make coverage`, 2026-12-31 |
| Lighthouse, 68 pages, 204 runs | Performance 99 in 18 runs and 100 in 186, with 130 pictures still missing. The slowest largest paint is 2.1 s | GitHub run 53034093450 on `9ce575c` |
| Accessibility | 272 axe runs without a violation, light and dark, with the rule for a contrast of 7 to 1 | The same run |
| Contrast of text | 7 to 1 or more on every page in both looks, measured in the browser on this Mac. The axe rule for it passes on GitHub | `tests/test_controls.py`, `tests/test_print.py`, `scripts/browser/accessibility.js`, 2026-12-31 |
| Search titles and descriptions | 64 pages: titles up to 57 characters, descriptions up to 160 | Built pages in `public/` |
| Domain | 200, the small page; `www`, `http` and `/index.html` lead there with a 301; DNSSEC valid; SPF and DMARC set; Google mail in use; three Google verification records | `curl`, `dig` |
| Images | 130 files are planned for launch day and not on cloudcdn.pro yet | `data/launch-images.txt`, 2026-12-31 |

| Item | State | Evidence | What Is Left |
| --- | --- | --- | --- |
| P0.1 Publish the images on cloudcdn.pro | Partial | `data/launch-images.txt`: 130 files wait, 2026-12-31 (F2) | The final pictures and films from the release image, then the owner's yes to publish them |
| P0.2 Pass the whole release check on the final site | Partial | GitHub run 53034093450 on `9ce575c` passed, 2026-12-31 (F3) | The same run with every picture live, once P0.1 is done |
| P0.3 Commit and push the finished work | Done | `gh pr checks 7`: all 12 pass on `12b1109`, 2026-12-26; its description is current (F4) | Nothing |
| P0.4 Turn on the preview deployment | Partial | The preview answered 200 on 2026-12-26 and answers 404 since 2026-12-29, Cloudflare error 1042: no such Worker (F5) | The last deployment was on 2026-12-28. Who or what removed the Worker is not known. The next deployment creates it again and needs P0.1 |
| P0.5 Point beonux.com at the site | Blocked | `curl -q -s https://beonux.com/`: 200, the small page; `/tour/` answers 404, 2027-01-01 (F1) | The website in place of the small page; waits for the signed image (P1.1, D3) |
| P0.6 Review both languages and sign off | Done | `docs/CONTENT-SCORECARD.md`: Sebastien Rousseau, both languages, 2026-12-28; `TestEditorialSignOff` (F8) | Nothing |
| P0.7 Test with a screen reader and a real reading mode | Partial | `docs/ACCESSIBILITY-RECORD.md`: six tasks pass in both languages with VoiceOver and Safari, 2026-12-27 (F9) | NVDA with Firefox, and Firefox Reader View; after launch (D18) |
| P0.8 Offer one way to hear about the first image | Done | `TestReleaseNotice` in `tests/test_page_contract.py`, 2026-12-27 (F10) | Nothing |
| P0.9 Make the checks compulsory on main | Done | `gh api .../rulesets/30911413`: active, 10 required checks, signed commits, a pull request, no force-push, 2026-12-31 (F13) | Read the Branch-Protection check of Scorecard after the merge |
| P0.10 Publish the first tagged release | Open | `git tag` is empty; `main` is an empty commit until the launch merge (F16) | The whole item; needs P0.5 |
| P0.11 Register the site with Google, Bing and Ahrefs | Open | `dig TXT beonux.com`, 2026-12-26 (F17) | The whole item; needs P0.5 |
| P2.1 Keep every claim tied to its source | Done | `python3 scripts/check-claims.py`: 17 statements, 2026-12-30 (F26) | Read each source again within 90 days |

The pages are written for launch day. `data/launch-proof.toml` lists the 32 statements that still wait for evidence, and the production build stops until each has it (P1.1, P1.2).

**Next:** the signed image (P1.1), then release 0.0.1 when the signed image is ready, following `docs/LAUNCH-DAY.md`. The Windows screen reader test (P0.7) follows the launch (D18).

### Earlier Status

- 2026-12-30: the whole release check passed again on GitHub, the drawn windows left the site, and the owner approved the new opening.
- 2026-12-29: six decisions made, the diagrams went live, and the site build stopped at the missing pictures.
- 2026-12-28: the site was finished, signed off and shown on a working preview, with every picture live. The homepage was then rewritten and got new pictures.
- 2026-12-26, evening: the rewrite was finished and the images were live; the work was not yet committed.
- 2026-12-26, morning: first audit. It stated 6.6, but its 15 scores average 6.3.

## 2. Decisions

### Open

| ID | Question | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| None | | | | |

### Made

| ID | Decision | Date | Effect on the Plan |
| --- | --- | --- | --- |
| D2 | All work stays on `feat/v0.0.1` until launch. The first date, 2027-01-01, was dropped by D3 | Recorded in `AGENTS.md`, read 2026-12-26 | P0.5 waits for launch day |
| D12 | Images are served only from cloudcdn.pro, and a published name never changes | Portfolio rule, read 2026-12-26 | P0.1 comes first |
| D13 | The site runs on Cloudflare Workers static assets | Portfolio rule, read 2026-12-26 | P0.4, P0.5 |
| D14 | Structure and tone follow Apple's product pages, in our own words | 2026-12-26 | Shipped in the rewrite; sign-off is P0.6 |
| D15 | The comparison leads with what Beonux does differently | 2026-12-26 | Shipped; P2.1 keeps it accurate |
| D16 | Every category aims at 10 | 2026-12-26 | Sets this plan's scope |
| D17 | The speed rule accepts 99 in two of three runs; the other limits stay | 2026-12-26 | P0.2 can pass; `docs/adr/0006-accept-99-for-speed.md` |
| D4 | Readers hear about the image through the release feed and GitHub notifications | 2026-12-27 | P0.8 is done; `docs/adr/0008-release-feed-and-github-notices.md` |
| D18 | Launch without the NVDA test and do it afterwards | 2026-12-27 | P0.7 no longer holds the launch; `docs/adr/0007-launch-before-the-windows-screen-reader-test.md` |
| D19 | Large titles show the cut x; text shows a whole one | 2026-12-27 | Shipped; `docs/adr/0009-cut-x-in-large-titles.md` |
| D20 | All diagrams meet DIAGRAM-STANDARD.md before launch, not after | 2026-12-27 | Shipped in 0.0.1; `docs/adr/0010-draw-diagrams-before-publishing.md` |
| D21 | Take the old GitHub Pages site offline before launch | 2026-12-27 | Unpublished on 2026-12-27; `docs/adr/0003-workers-static-assets.md` |
| D3 | Hold the launch until the signed image is ready, with no date | 2026-12-28 | P1.1 comes before P0.5 and joins 0.0.1; `docs/adr/0011-hold-the-launch-for-the-signed-image.md` |
| D6 | The first picture keeps the plain laptop behind the row of windows | 2026-12-28 | P1.10 waits only for the reader test; `docs/adr/0012-keep-the-laptop-in-the-first-picture.md` |
| D7 | The owner signs off both English and French | 2026-12-27 | `docs/CONTENT-SCORECARD.md` |
| D1 | The website plan joins the family plan after launch | 2026-12-29 | P2.4 waits for the launch; `docs/adr/0017-join-the-family-plan-after-launch.md` |
| D5 | Sponsorship pays for the project | 2026-12-29 | P1.3 can start; the owner reads the page before anything goes online; `docs/adr/0016-sponsorship.md` |
| D8 | After launch, checks must pass on `main`; no second review, no force-push, no deletion | 2026-12-29 | P0.9 waits only for the launch; `docs/adr/0014-protect-main-after-launch.md` |
| D9 | Visits are measured without a script | 2026-12-29 | P1.9 needs no change to the privacy page; `docs/adr/0015-measure-without-a-script.md` |
| D10 | The first release is 0.0.1 | 2026-12-29 | P0.10 has its number; `docs/adr/0018-launch-as-0-0-1.md` |
| D11 | Security headers are set in the repository | 2026-12-29 | P1.5 keeps `_headers`; a change to the standard is proposed; `docs/adr/0013-headers-in-the-repository.md` |
| D23 | wrangler 4.173.1, with a lock file, publishes the handbook and the press room | 2026-12-29 | Both have their hosting files; `docs/adr/0001-publish-on-cloudflare.md` in each repository |
| D24 | Pages of one app or part need 100 words, and the list of all parts four paragraphs | 2026-12-31 | P0.2 can pass with the new pages; `docs/adr/0020-short-pages-for-apps.md` |
| D25 | One quiet page may stand on beonux.com before the launch | 2026-12-31 | An exception to D3 for this page only; `docs/adr/0021-a-quiet-page-before-launch.md` |
| D26 | 0.0.1 has no NVIDIA driver, and the site and the list of computers say so | 2027-01-01 | Done on all four sites; `tests/` holds the sentence |
| D27 | Every known fault is repaired in 0.0.1, and no new feature comes in. The image is frozen when the repairs pass | 2027-01-01 | The pictures that change are taken again (P0.1) |
| D28 | No text of 0.0.1 says that an update can be taken back. The sentences wait for 0.0.2 | 2027-01-01 | They are out of all four sites, and so are the three statements that asked for a newer version (P0.5) |
| D29 | The image for the USB stick is called `beonux-v0.0.1.raw.xz` | 2027-01-01 | All four sites and the count of downloads use the name (P0.5) |
| D30 | The handbook has no list of what Beonux cannot do yet. The website does not say that only virtual computers ran it | 2027-01-01 | The list is out; each page keeps its own limits |
| D22 | Sponsors cover the yearly running costs within six months of launch | 2026-12-30 | P1.3 has its target; the owner adds up the costs, then the amount goes here; `docs/adr/0016-sponsorship.md` |

## 3. Snapshot

**What it does.** The site explains Beonux, a Linux desktop for Intel and AMD computers, in English and French. It has a homepage and guides for the desktop, compatibility, USB trials, Intel Macs, system design and release status. It works without JavaScript and sets no tracking script.

**Stack.** `ssg` builds Markdown and templates; Python scripts from the standard library finish the pages; Lighthouse, axe and Lean check them; Cloudflare Workers will serve them. The tree has 34 content files, 138 source images (21 MB), 271 unit tests, two Lean files and seven workflows.

**Family.** The operating system lives in `beonux-core` and its sibling repositories. Section 12 lists them.

**The plan.** This is the first plan for the website. It replaces the list of ten priority items from the first audit.

### Drift Between the Plan and the Code

| Plan Says | Code or Repository Says | Action |
| --- | --- | --- |
| First audit: beonux.com serves a copy of the personal site | It answered 302; there is no duplicate page | Resolved: corrected in F1 |
| First audit: about 290 self-hosted images | 52 image tags in the source; none left | Resolved: addresses now use cloudcdn.pro |
| First audit: no motion or video | A film existed and is now on the homepage | Resolved |
| First audit: add software and FAQ markup | The software type needs a rating or price | Resolved: wrong premise, F30 |
| `AGENTS.md`: the launch version is 0.0.1 | A branch named `feat/v0.0.2` was merged on 2026-12-24; `main` was reset the same day | Resolved: 0.0.1 (D10) |
| This plan, until 2026-12-30: `main` keeps the old stylesheet and the merge of `feat/v0.0.2` | `main` holds no file | Resolved: F12, F14, F16 and F20 corrected |
| Family plan: four members | At least 11 public system repositories | P2.4 |

## 4. Commercial Lens

| Pillar | Answer |
| --- | --- |
| What | A desktop with scrolling windows on a read-only system. The site's job is to let a PC or Mac owner decide whether to try it. No paid tier is defined. |
| Why us | The desktop, its typeface, icons and release checks are built together, and the site can prove its own measurements. Few projects publish that. |
| Why now | Windows 10 left standard support on 2025-10-14, so many working PCs need a decision. The launch follows the signed image. |
| Why this investment | The site is ahead of the product. From here, a day spent on a signed image or a hardware test raises more scores than a day spent on design. |
| Expected returns | Sponsorship (D5). First target: sponsors cover the yearly running costs within six months of launch (D22). The amount is not added up yet. First measures: pages indexed, completed USB trials, outside hardware reports. No revenue figure is assumed here. |

**Not in scope commercially:** selling reader data, advertising, paid placement in the comparison, and any claim of support that nobody staffs.

### The 2027 Horizon

- **Answers from AI assistants.** More people read a summary instead of the page. Short sections, dated facts and one address per topic help either way. The site already publishes `llms.txt`.
- **Read-only desktops.** Fedora Silverblue and Bazzite have made this idea familiar. It no longer sets Beonux apart alone; the combination with scrolling windows does.
- **Proof over promises.** Signed downloads, build records and hardware lists are what a careful reader checks first.

### Competitors

Editorial grades come from `docs/CONTENT-SCORECARD.md`, reviewed on 2026-12-26 by Claude. Adoption was not measured.

| Tool | Adoption | Best At | Where beonux.github.io Stands |
| --- | --- | --- | --- |
| ChromeOS Flex | Not measured | Grade 9.4: certified machines and a clear trial | Behind: no hardware list (P1.2) |
| Ubuntu Desktop | Not measured | Grade 9.2: size, support and requirements beside the download | Behind: no download (P1.1) |
| Bazzite | Not measured | Grade 9.0: choose your device, get the right image | Behind on download; clearer about limits |
| Zorin OS | Not measured | Grade 9.0: made for people leaving Windows | Behind on reassurance and proof |
| Fedora Silverblue | Not measured | Grade 9.0: closest system idea | Level on explanation; behind on release |
| Beonux preview | 0 stars, 2026-12-26 | Grade 8.8, before the rewrite: honest limits and tests | Leads on stated limits and checked pages |

**Table stakes beonux.github.io lacks:** a signed download, a tested-machine list, a community home and a live address.

**Advantages beonux.github.io can own:** a dated source for each claim (P2.1), a daily proof of the live site (P2.2), and plain statements about what is not tested.

### Research Baseline

| Work | Idea | Use in beonux.github.io | Mark |
| --- | --- | --- | --- |
| Lean 4 theorem prover | A small kernel checks each proof | Page, search and crawler rules; live rules next | Kept, P2.2 |
| WCAG 2.2, W3C | Testable accessibility criteria | Automated, and tested by a person with VoiceOver | Kept, P0.7 |
| Google helpful-content guidance | Judge a page by its use and evidence | Reader test and claims register | Added, P1.11, P2.1 |
| Core Web Vitals, Google | Speed as visitors experience it | Lab limits today; field report next | Kept, P1.9 |

## 5. Scored Audit

### Engineering Scorecard

| Category | Score | Primary Bottleneck | Key Unlock to 10 |
| --- | --- | --- | --- |
| Architecture and Features | 8/10 | No live images | P0.1, P1.4 |
| Performance and Resources | 8/10 | Lab figures only, with local images | P0.2, P1.9 |
| Security and Supply Chain | 7/10 | The token's right to use beonux.com is untested | P0.4 |
| Verification and Reliability | 8/10 | No whole check with every picture live | P0.2 |
| Product, DX and Observability | 4/10 | Not live, no image, no outside proof, no business model | P0.5, P1.1, P1.2, P1.3 |

#### Architecture and Features: 8 to 10

**Strong.** 34 content files build to 34 pages in two languages from one generator; text lives in tested catalogues; no function in `scripts/` exceeds 60 lines or a complexity of 10.

**Blockers.**

- The final pictures are not on cloudcdn.pro yet (F2).
- The place of the security headers differs from the standard (F15, D11).

**Plan blind spots.** The first audit counted about 290 self-hosted images. The source had 52 image tags; the larger figure counted built pages.

**The 10/10 bar.**

1. `make verify-images` passes for every image.
2. No source file over 500 lines.
3. One hosting file, and each security header set once.
4. Every made decision has a record.

**Gate:** `Build and publish Beonux website`, required on `main` (P0.9).

#### Performance and Resources: 8 to 10

**Strong.** With live images on GitHub, Lighthouse scored 99 or 100 in all 78 runs. The slowest largest paint was 2.20 s. With local images, the largest layout shift 0.036 and the longest blocking time 24 ms.

**Blockers.**

- No field data exists (F21).

**Plan blind spots.** Lab scores cannot show the cost of a second image host. On GitHub it keeps the four pages with a large opening picture between 99 and 100.

**The 10/10 bar.**

1. Lighthouse 99 or more in two of three runs on every page with live images (D17).
2. Every page under 700 KB on first load.
3. Two 28-day field reports in Google's good range.

**Gate:** Limits inside the Lean certificate; dated field report.

#### Security and Supply Chain: 7 to 10

**Strong.** Actions are pinned to full commits. Dependabot and secret scanning report nothing open. DNSSEC validates, DMARC rejects forged mail, and the content policy allows no inline script.

**Blockers.**

- Deployment environments and tokens are missing (F5).
- The locked audit and deploy tools are not merged (F18).
- The token-permission alert stays open until Scorecard runs on `main` again, after the launch merge (F14).

**Plan blind spots.** The build proves its own files, while a zone rule on the same domain sent every visitor elsewhere (F1).

**The 10/10 bar.**

1. Tokens limited to one Worker, held in protected environments.
2. No `npx --yes` in any build path.
3. No open alert that code can fix.
4. Live headers match the repository every day.

**Gate:** Scorecard, CodeQL and the daily live check.

#### Verification and Reliability: 8 to 10

**Strong.** Each release is measured in a real browser and checked by Lean: 264 theorems about 26 pages, plus 26 general ones. 269 unit tests pass, and no Lean file uses `sorry`.

**Blockers.**

- No complete run on the final content (F3).
- No human accessibility test (F9).
- The proof stops at the build (F27).

**Plan blind spots.** Lean shows that measured values meet the rules. It does not show that a sentence is true, well written or persuasive, and it cannot promise a ranking.

**The 10/10 bar.**

1. `make verify-website` exits 0 on the real tree and in CI.
2. All checks required on `main`.
3. A dated screen-reader record under 90 days old.
4. A daily certificate for the live site.

**Gate:** `Kernel-check the rendered release`, required.

#### Product, DX and Observability: 4 to 10

**Strong.** The site says what Beonux does differently, admits what is untested, and tells readers when another system suits them better.

**Blockers.**

- The domain redirects (F1) and nothing reported it (F20).
- No image or hardware result (F6, F7).
- No page about sponsorship, and the amount to reach is not added up (F11, D22).
- No reviewed copy and no observed reader (F8, F23).

**Plan blind spots.** The site was treated as the product. Readers come for a system they can run.

**The 10/10 bar.**

1. 30 pages answer 200 at beonux.com.
2. A signed image with matching checksum on the page.
3. Three machines and five outside reports published.
4. Four of five readers explain the difference.
5. The business target for the period is met.

**Gate:** Daily live check; hardware and claims tests; reader-test record.

### Website Scorecard

These are the 15 categories of the website audit. A score moves to 10 when the listed items meet their "done when" test, and not before.

| No. | Category | Now | What 10 Takes | Items | Outside Our Control |
| --- | --- | --- | --- | --- | --- |
| 1 | Performance | 9.5 | Field data from real visitors; two lighter pages | P0.1, P1.7, P1.9 | Needs enough visits for Google to report speed |
| 2 | Accessibility | 9 | A person completes six tasks with each screen reader | P0.7 | Done with VoiceOver; NVDA needs a Windows PC |
| 3 | Testing and Lean | 9 | One clean full run, compulsory checks, then proof of the live site | P0.2, P0.9, P2.2 | None |
| 4 | Security and privacy | 9 | Locked tools, live headers verified, token fix merged | P0.3, P0.4, P1.5, P1.6 | None |
| 5 | Copy and messaging | 9 | Signed off; four of five readers can explain the difference | P1.10, P1.11 | Needs people |
| 6 | Content depth | 8.5 | Hardware results and a dated source for every claim | P1.1, P1.2, P2.1 | Needs machines |
| 7 | Design and brand | 8 | Readers confirm that the opening, now real windows, explains Beonux | P1.10, P1.11 | Needs people |
| 8 | User journey | 5.5 | A real download and a way to be told about it | P0.8, P1.1, P1.11 | Needs a signed image |
| 9 | SEO | 8 | Live, registered, and error-free in three consoles | P0.5, P0.11, P1.9 | Ranking is Google's decision |
| 10 | English and French | 10 | Named reviewer for each language, held by a test | P0.6 | Done on 2026-12-27 |
| 11 | Trust and proof | 5 | Signed image, three machines, five outside reports | P1.1, P1.2, P2.1, P2.3 | Earned over time |
| 12 | Launch readiness | 7 | New pictures, the preview, the cutover and the release remain | P0.1, P0.4, P0.5, P0.10, P1.8 | Needs the owner's accounts |
| 13 | Code quality | 8 | Every source file within limits; tools locked | P0.3, P1.4, P1.6 | None |
| 14 | Own standards | 7.5 | All standard files, runbook, protection and one family plan | P0.9, P1.5, P1.12, P1.13, P2.4 | Code review needs a second maintainer |
| 15 | Business | 2 | A chosen model with a first target that is met | P1.3, P2.3 | Needs the sum of the costs, then sponsors |

The average is 7.7. `docs/SITE-COMPARISON.md` compares the site with Apple, Google, Ubuntu and CachyOS. Completing P0 fixes most of launch readiness and SEO. User journey, trust and business move only with P1 and P2.

### Repository Standard

| # | Category | Score | Evidence | Gate That Holds It |
| --- | --- | --- | --- | --- |
| C1 | Identity and README | 7 | README, badges and licence checked; no website demo recipe or published release to point to | `check-readme.py` |
| C2 | Documentation | 8 | Architecture, threat model, runbook, verification guide and 18 decision records (F24) | `make check`, partly |
| C3 | Build and Install UX | 8 | One Makefile and a mise pin; the full check needs Chrome and Lean installed | `pages.yml` |
| C4 | Releases and Pre-built Binaries | 2 | No tag or release (F16) | None |
| C5 | Packaging and Distribution | n/a | Does not apply: a website has no package | None |
| C6 | Quality Gates in CI | 8 | Broad checks, 10 of them required on `main` (F13) | `.../rulesets/30911413` |
| C7 | Supply Chain and Security | 7 | Pinned actions, SBOM, fuzzing, locked tools (F18); five open alerts that need the launch or a second person; Scorecard 6.9 | `scorecard.yml` |
| C8 | Community and Governance | 5 | All community files present; one maintainer and no outside contributor (F28) | None |
|  | **Average** | **6.4** | Seven scored categories |  |

**The 10/10 bar per category:**

- **C1:** the README shows a current demo from a committed recipe and links a real release (P0.10).
- **C2:** decision records and the website runbook exist, and links are checked daily (P1.8, P1.12).
- **C3:** a fresh clone reaches a passing check with documented commands and locked tools (P1.6).
- **C4:** each version has a signed tag, checksums, SBOM and certificate (P0.10).
- **C6:** the whole release check is required on `main` too (P0.2).
- **C7:** no unlocked tool, no open alert that code can fix, Scorecard at the highest score one maintainer can reach (P1.6, P1.13).
- **C8:** a second maintainer reviews changes, and outside reports have a clear route (P2.3).

### Score History

| Date | Engineering | Repository | Change and Reason |
| --- | --- | --- | --- |
| 2026-12-30, night | 7.0 | 6.4 | No score moved. Real pictures replace the drawings, but no reader has seen them and nothing is live |
| 2026-12-30 | 7.0 | 6.4 | Documentation from 7 to 8: the decision records exist. Nothing else moved, because the site is not live. Website average stays 7.7 |
| 2026-12-26, evening | 7.0 | 6.3 | First plan. Website average 7.3 after the rewrite, catalogue, search and Lean work |
| 2026-12-27 | 7.0 | 6.3 | Not re-scored. Website average 7.7 after the sign-off and the live preview |
| 2026-12-26, morning | n/a | n/a | First audit, website categories only: 6.3 on average |

### Ceilings Code Cannot Lift

| Item | Today | Ceiling Now | What Lifts It |
| --- | --- | --- | --- |
| Trust and proof | 5 | About 7 with documents alone | A signed image and results from people outside the project |
| User journey | 5.5 | About 7 without a download | P1.1 |
| Business | 2 | 2 without a public page and a target | The amount (D22), then a target that is met |
| Search ranking | Not indexed | Not ours to set | Live pages, useful content, links from others and time |
| Field speed | None | Unmeasured until visits are high enough | Visitors |
| Scorecard Code-Review and Contributors | 0 and 0 | 0 with one maintainer | A second maintainer |
| Scorecard Maintained | 0 | 0 until the repository is 90 days old | Time: created 2026-12-20 |
| Copy and design | 8.5 and 8 | 8.5 on our own judgement | Sign-off and five observed readers |

## 6. Findings

| ID | Severity | Category | Finding | Evidence | Provenance | Fixed By |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Critical | Product, DX and Observability | beonux.com shows one small page and not the website, so the site cannot be visited or indexed at its own domain. | `curl -q -s -o /dev/null -w '%{http_code}' https://beonux.com/tour/`: 404, 2027-01-01 | Verified | P0.5 |
| F2 | High | Architecture and Features | No website image was live at the first audit. The first 56 went live on 2026-12-26; 130 newer files, made from the real desktop, wait for the release image. | `data/launch-images.txt`, 2026-12-31 | Verified | P0.1 |
| F3 | High | Verification and Reliability | No single run of the release check had passed on the final content. One passed on 2026-12-26; the content has changed since. | GitHub run 52001593603 on `12b1109`, 2026-12-26: passed | Verified | P0.2 |
| F4 | High | Verification and Reliability | The finished site was uncommitted; it is now pushed and passes every check on pull request 7. | `gh pr checks 7`, 2026-12-26 | Verified | P0.3 |
| F5 | High | Security and Supply Chain | The environments that the deploy job needs did not exist; `preview` and `production` now do. | `gh api .../environments`, 2026-12-27 | Verified | P0.4 |
| F6 | High | Product, DX and Observability | There is no signed image to download. | `gh api repos/beonux/beonux-core/releases`: 0 | Verified | P1.1 |
| F7 | High | Product, DX and Observability | No result from a physical machine is published. | `content/press.md` says that the captures come from a virtual computer; no hardware record in the repository | Read | P1.2 |
| F8 | High | Product, DX and Observability | No person has signed off the copy in either language. | `content/press.md` and `content/fr/press.md` | Read | P0.6 |
| F9 | Medium | Verification and Reliability | No Windows screen reader and no Firefox reading mode has been used. VoiceOver with Safari passes. | `docs/ACCESSIBILITY-RECORD.md`, 2026-12-27 | Read | P0.7 |
| F10 | Medium | Product, DX and Observability | An interested reader had no way to be told when an image is ready. Fixed on 2026-12-27. | Opening, release and USB pages in `public/` | Read | P0.8 |
| F11 | High | Product, DX and Observability | No page says how the project is paid for. Sponsorship was chosen on 2026-12-29 (D5). | No sponsor, support or partner route in `content/` or `_layouts/` | Read | P1.3 |
| F12 | Medium | Architecture and Features | The stylesheet had 2,106 lines, four times the size limit. Ten files replace it, the longest with 318 lines. | `wc -l styles/*.css`, 2026-12-30 | Verified | P1.4 |
| F13 | High | Verification and Reliability | `main` asked for a check that no workflow makes, so no pull request could be merged. Fixed on 2026-12-31. | `gh api .../rulesets/30911413`, 2026-12-31 | Verified | P0.9 |
| F14 | Medium | Security and Supply Chain | A workflow token has broader permission than it needs; the fix is on `feat/v0.0.1` but not merged. | Code-scanning alert `TokenPermissionsID`; `cflite-pr.yml` | Verified | P0.3 |
| F15 | Low | Architecture and Features | Headers are set in the repository, where the website standard asks for a zone rule. `wrangler.jsonc` replaced `wrangler.toml`. | `assets/worker-headers`, against `WEBSITE-STANDARD.md` sections 1 to 3 | Read | P1.5 |
| F16 | Medium | Product, DX and Observability | There is no tag or release, and `main` is an empty commit. | `git tag` is empty; `gh api repos/beonux/beonux.github.io/commits/main`: `07c5b44`, 2026-12-30 | Verified | P0.10 |
| F17 | Low | Product, DX and Observability | Search registration is unfinished. Three Google verification records exist; which accounts own them was not checked. | `dig TXT beonux.com`, 2026-12-26 | Verified | P0.11 |
| F18 | Medium | Security and Supply Chain | Audit and deploy tools were not locked beyond their top-level version. They are now. | `tools/package-lock.json`; `npm ci` in `pages.yml` and `Makefile`; `npm audit`: 0 vulnerabilities, 2026-12-30 | Verified | P1.6 |
| F19 | Low | Performance and Resources | Two typeface pages are much heavier than the rest. | Lighthouse: 1,184,183 bytes against a median of 448,334 | Verified | P1.7 |
| F20 | High | Product, DX and Observability | Nothing watches the live domain yet. The daily check exists, but GitHub runs scheduled jobs from `main` only, so it starts with the launch merge. | `.github/workflows/live.yml` on `feat/v0.0.1`; `main` holds no file, 2026-12-30 | Verified | P1.8 |
| F21 | Medium | Performance and Resources | There is no speed or search data from real visitors. | The site is not live at its domain (F1) | Verified | P1.9 |
| F22 | Medium | Product, DX and Observability | The opening showed an ageing niche machine, then drawn windows. Since 2026-12-30 it shows pictures of the real desktop. Whether readers understand it is not tested. | `_layouts/index.html`, `images/home/CREDITS.md` | Read | P1.10 |
| F23 | Medium | Product, DX and Observability | No outside reader has been observed. | No record in `docs/` | Read | P1.11 |
| F24 | Low | Architecture and Features | Decision records, tier declaration and the standard runbook were missing. They exist on `feat/v0.0.1`. | `ls docs/adr .compliance.yml docs/WEBSITE-RUNBOOK.md`, 2026-12-29 | Verified | P1.12 |
| F25 | Low | Security and Supply Chain | The OpenSSF passing badge is not held. | Scorecard 6.9 on 2026-12-23: CII-Best-Practices 0 | Verified | P1.13 |
| F26 | Medium | Product, DX and Observability | Statements about other systems carried no checked date. Fixed on 2026-12-28. | `data/claims.toml`, 16 records | Read | P2.1 |
| F27 | Medium | Verification and Reliability | Lean proves the build, not the site visitors receive. | `proofs/BeonuxSiteProofs/Website.lean`; `scripts/verify-website.py` | Read | P2.2 |
| F28 | Medium | Product, DX and Observability | There is no outside evidence of use. | GitHub: 0 stars, 0 forks, 2026-12-26 | Verified | P2.3 |
| F29 | Low | Architecture and Features | Two plans now exist for one product family. | `beonux-core/docs/IMPLEMENTATION-PLAN.md`, 2026-12-19 | Verified | P2.4 |
| F30 | Low | Product, DX and Observability | The first audit asked for software and FAQ markup to win rich results. The software type needs a rating or price that Beonux does not have. | First audit, 2026-12-26; `_layouts/base.html` now uses `SoftwareSourceCode` | Read | wrong premise: no item |

## 7. The Plan

Every item is Added, because this is the first website plan. The Partial items in P1 are written and in the working tree; each still waits for part of its "Done when". Each phase can ship on its own.

### P0: Critical Fixes and Live Obligations (0.0.1, launch)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P0.1 Publish the images on cloudcdn.pro | Modified | Partial | Merge cloudcdn.pro pull request 316, wait for its deploy, then compare every file with its source | `make verify-images` prints `[cdn] 56 images: verify passed.` |
| P0.2 Pass the whole release check on the final site | Modified | Partial | Run `make verify-website` on the real tree, with real image addresses, from start to finish | Exit 0, with `result.json` showing 68 routes, 204 browser layouts, 272 accessibility runs and 204 Lighthouse runs |
| P0.3 Commit and push the finished work | Added | Done | Split the working tree into reviewable signed commits on `feat/v0.0.1` and update pull request 7 | `git status --short` is empty, every new commit shows `G` for `%G?`, and all checks on pull request 7 pass |
| P0.4 Turn on the preview deployment | Modified | Partial | Create the `preview` and `production` environments, each with a scoped token and the account ID | Pull request 7 publishes a `workers.dev` preview that answers 200 and carries `X-Robots-Tag: noindex, nofollow` |
| P0.5 Point beonux.com at the site | Added | Blocked | On launch day, merge pull request 7, deploy the production Worker and remove the redirect that catches every path | Every check in section 7 of `WEBSITE-STANDARD.md` passes on the live domain: 200 on all 64 public pages, one-hop 301s, a real 404, HSTS, and files identical to the tested package |
| P0.6 Review both languages and sign off | Added | Done | A person reads all 24 content files, corrects them and records the result; then the pending sentence comes out | `docs/CONTENT-SCORECARD.md` names the reviewer and date for English and for French, and the sentence is gone from both pages |
| P0.7 Test with a screen reader and a real reading mode | Added | Partial | Follow a short written script in VoiceOver with Safari, NVDA with Firefox, Safari Reader and Firefox Reader View | Six tasks pass in each tool in both languages: find the release status, search, change theme, use the window demo, read the comparison table, open a page in reading mode |
| P0.8 Offer one way to hear about the first image | Added | Done | Add a "Tell me when it is ready" action to the opening, release and USB pages | The action is on all six pages, works without JavaScript, and announces the image within a day of its release |
| P0.9 Make the checks compulsory on main | Added | Done | Protect `main`: the site build, CI, Lean and CodeQL must pass; no force-push or deletion | The command lists the required checks, and Scorecard's Branch-Protection check rises above 0 |
| P0.10 Publish the first tagged release | Added | Open | Tag `v0.0.1` on the launch commit, with the tested package, its checksum, the SBOM and the Lean certificate attached | The release lists the package, checksum, SBOM and certificate; the live files match the package |
| P0.11 Register the site with Google, Bing and Ahrefs | Added | Open | Confirm the domain property, submit one sitemap to each console and run the first Ahrefs audit | Google and Bing report the sitemap read with 28 pages and no error; Ahrefs reports no error; counts are in the runbook |

### P1: Core Architecture and Performance (0.0.2 and 0.0.3)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P1.1 Offer a signed image | Added | Blocked | Replace the status note with a real download once `beonux-core` publishes one: size, version, checksum, signature and instructions | A person on macOS and one on Windows each follow the page from download to a verified USB stick without help |
| P1.2 Publish results from real machines | Added | Blocked | Test at least three machines and show what worked, what did not and on which build | Three machines, one of them an Intel Mac, each with ten checks, a build number, a date and a tester |
| P1.3 State how the project pays its way | Added | Partial | Write the chosen model into the plan and, if public, one plain page | The model, its first measurable target and its date are in section 4, and any public offer has a working next step |
| P1.4 Split the stylesheet and remove dead rules | Added | Done | Divide `styles.css` by purpose into files of at most 500 lines, joined at build time, and delete rules no page uses | Every source file is within 500 lines, and screenshots of 26 pages at three sizes match those taken before |
| P1.5 Use one hosting file and one source of headers | Added | Partial | Move `wrangler.toml` to `wrangler.jsonc`, and keep security headers in one agreed place | A dry run lists the same routes and assets as before, and each security header appears exactly once on the live site |
| P1.6 Lock the audit tools | Added | Done | Give Lighthouse, axe and Wrangler a committed lockfile and install from it | No `npx --yes` remains, installs use the lockfile, and `npm audit` is clean |
| P1.7 Make the typeface pages lighter | Added | Done | Load the full font files only when a reader uses the specimen | Every page is under 700 KB on first load and the specimen still shows every style |
| P1.8 Check the live site every day | Added | Partial | A scheduled job reads the live pages, headers, redirects, certificate, sitemap, images and outbound links | It passes for 28 days, and a deliberate fault on the preview opens one issue |
| P1.9 Report real speed and search results every 28 days | Added | Open | Record field Core Web Vitals, clicks, impressions and indexed pages in one dated table | Two reports in a row show all measured pages in Google's good range and no indexing error, or say plainly that traffic is too low to measure |
| P1.10 Put the product, not an old laptop, first | Added | Partial | Replace the 2019 MacBook Air in the opening with real Beonux windows on a plain laptop | The opening shows a real capture, the main text loads within 1.7 s in the lab, and four of five readers in P1.11 can say what Beonux is |
| P1.11 Watch five people use the site | Added | Open | Ask five PC or Mac owners to decide whether Beonux is for them, without help | Four of five can explain what is different about Beonux, find the release status in under a minute and name their next step. Each failure becomes a finding |
| P1.12 Record decisions and the site runbook | Added | Partial | Add decision records, `.compliance.yml` and the standard's website runbook | Each made decision in section 2 has a record, and every runbook tick cites a command and its result |
| P1.13 Earn the OpenSSF passing badge | Added | Open | Complete the public questionnaire from repository evidence | The badge shows passing and the alert closes on the next scan |

### P2: Differentiators Backed by Research (0.0.4)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P2.1 Keep every claim tied to its source | Added | Done | List each factual claim with its source and date, and fail the build when one is too old | All comparison rows and hardware statements have a source and date, and an expired one stops the build |
| P2.2 Prove the live site, not only the build | Added | Open | Feed the daily live observations into a Lean certificate | The certificate covers status, headers, redirects and file identity for every public page, and a changed byte on the preview makes it fail |
| P2.3 Show who uses it and where to talk | Added | Open | Choose one community home, publish named accounts with permission, and list contributors | Five people outside the project have reported results that anyone can open |
| P2.4 Join the family plan | Added | Open | Move this plan into `beonux - Plan` as its website part, and refresh that plan's members | One plan covers the family, this one links to it, and the index lists it |

### Item Detail

#### P0.1. Publish the images on cloudcdn.pro

- **Problem:** F2. At the first audit every image address answered 404. Pull request 316 fixed this on 2026-12-26.
- **Change:** Merge cloudcdn.pro pull request 316, wait for its deploy, then compare every file with its source.
- **Files:** `clients/beonux/v1/images/` in `sebastienrousseau/cloudcdn.pro`; `scripts/cdn_assets.py`.
- **Interface:** 53 new public addresses under `https://cloudcdn.pro/beonux/v1/images/`. A published name never changes content.
- **Test first:** `cdn_assets.py verify` fails today with 404 for each file.
- **Done when:** `make verify-images` prints `[cdn] 56 images: verify passed.`.
- **Gate:** `Compare published images with their sources` step in `pages.yml`.
- **Breaking:** None.
- **Rollback:** Revert the merge on cloudcdn.pro before the site refers to the files in production; after that, publish a new version name.
- **Website categories lifted:** Performance; Launch readiness; Standards.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau (merge), Claude (check)

```sh
make verify-images
```

#### P0.2. Pass the whole release check on the final site

- **Problem:** F3. The first GitHub runs failed on speed. Text moved while the fonts loaded, the fonts and phone pictures were larger than needed, and three pages scored 99 where the rule asked for 100. The first two are fixed, and D17 changes the rule.
- **Change:** Run `make verify-website` on the real tree, with real image addresses, from start to finish.
- **Files:** `scripts/verify-website.py`, `proofs/BeonuxSiteProofs/Website.lean`.
- **Interface:** None.
- **Test first:** Lean refuses the certificate of run 51997343222 under the old rule, accepts it under D17, and refuses it again when every 99 is lowered to 98.
- **Done when:** Exit 0, with `result.json` showing 68 routes, 204 browser layouts, 272 accessibility runs and 204 Lighthouse runs.
- **Gate:** `Kernel-check the rendered release` step in `pages.yml`.
- **Breaking:** None.
- **Rollback:** Not needed: the check changes nothing.
- **Website categories lifted:** Testing and Lean; Performance; Accessibility.
- **Effort:** S · **Depends on:** P0.1 · **Owner:** Claude

```sh
make verify-website
```

#### P0.3. Commit and push the finished work

- **Problem:** F4 and F14. The work is signed and pushed, and `build` on pull request 7 passes (run 52792383833 on `c70074e`). The token-permission fix for the code-scanning alert reaches `main` with the launch merge.
- **Change:** Split the working tree into reviewable signed commits on `feat/v0.0.1` and update pull request 7.
- **Files:** The whole working tree; one script at `/tmp/beonux.github.io/`.
- **Interface:** None.
- **Test first:** `git status --short` listed 114 paths on 2026-12-26, before the first commit.
- **Done when:** `git status --short` is empty, every new commit shows `G` for `%G?`, and all checks on pull request 7 pass.
- **Gate:** All pull request workflows.
- **Breaking:** None.
- **Rollback:** `git revert` of a named commit.
- **Website categories lifted:** Code quality; Security; Standards.
- **Effort:** M · **Depends on:** P0.1, P0.2 · **Owner:** Claude (script), Sebastien Rousseau (signature)

```sh
zsh /tmp/beonux.github.io/commit-website-0.0.1.sh
```

#### P0.4. Turn on the preview deployment

- **Problem:** F5. `pages.yml` deploys to environments that do not exist, so the deploy job cannot publish. Only `github-pages` is configured.
- **Change:** Create the `preview` and `production` environments, each with a scoped token and the account ID.
- **Files:** GitHub repository settings; `.github/workflows/pages.yml`.
- **Interface:** Secret `CLOUDFLARE_API_TOKEN`, variable `CLOUDFLARE_ACCOUNT_ID`, in each environment.
- **Test first:** The command lists only `github-pages`.
- **Done when:** Pull request 7 publishes a `workers.dev` preview that answers 200 and carries `X-Robots-Tag: noindex, nofollow`.
- **Gate:** `deploy` job in `pages.yml`.
- **Breaking:** None.
- **Rollback:** Delete the preview Worker and revoke its token.
- **Website categories lifted:** Launch readiness; Security.
- **Effort:** S · **Depends on:** P0.1, P0.3 · **Owner:** Sebastien Rousseau

```sh
gh api repos/beonux/beonux.github.io/environments --jq '[.environments[].name]'
```

#### P0.5. Point beonux.com at the site

- **Problem:** F1. `https://beonux.com/` shows one small page, and the paths of the website answer 404 (2027-01-01). Nothing on this site can be crawled, ranked or visited at its own address.
- **Change:** On launch day, once the signed image is offered (P1.1), merge pull request 7, deploy the production Worker and turn off the redirect that catches every path. `docs/LAUNCH-DAY.md` gives the order.
- **Files:** Cloudflare zone rules for beonux.com; `docs/RUNBOOK.md`; `wrangler` production route.
- **Interface:** `https://beonux.com/*` starts to serve the site. `www` moves to the apex in one 301.
- **Test first:** Answers `404` today, as only the small page is there.
- **Done when:** Every check in section 7 of `WEBSITE-STANDARD.md` passes on the live domain: 200 on all 64 public pages, one-hop 301s, a real 404, HSTS, and files identical to the tested package.
- **Gate:** P1.8 live check, daily.
- **Breaking:** Yes: visitors who used beonux.com to reach the personal site stop being redirected.
- **Rollback:** Restore the redirect rule; the previous state returns at once.
- **Website categories lifted:** Launch readiness; SEO; Security.
- **Effort:** M · **Depends on:** P0.2, P0.4, P0.6, P1.1 · **Owner:** Sebastien Rousseau (zone, merge), Claude (checks)

```sh
curl -q -sI --max-redirs 0 https://beonux.com/tour/
```

#### P0.6. Review both languages and sign off

- **Problem:** F8. Both press pages say "Human editorial review of this revision is pending before publication". It is true today, and it should stay until it is not.
- **Change:** A person reads all 24 content files, corrects them and records the result; then the pending sentence comes out.
- **Files:** `content/press.md`, `content/fr/press.md`, `docs/CONTENT-SCORECARD.md`.
- **Interface:** None.
- **Test first:** The command finds the sentence.
- **Done when:** `docs/CONTENT-SCORECARD.md` names the reviewer and date for English and for French, and the sentence is gone from both pages.
- **Gate:** A test that fails when the sentence is absent and no reviewer is recorded.
- **Breaking:** None.
- **Rollback:** Restore the sentence.
- **Website categories lifted:** Copy; English and French; Trust.
- **Effort:** M · **Depends on:** D7 · **Owner:** Sebastien Rousseau or a named reviewer

```sh
grep -rn 'review of this revision is pending' content
```

#### P0.7. Test with a screen reader and a real reading mode

- **Problem:** F9. Automated tools report no violations, and the Lean reader rules model Firefox's published behaviour. Neither shows that a person can finish a task.
- **Change:** Follow a short written script in VoiceOver with Safari, NVDA with Firefox, Safari Reader and Firefox Reader View.
- **Files:** New `docs/ACCESSIBILITY-RECORD.md`; `docs/WEBSITE-VERIFICATION.md`.
- **Interface:** None.
- **Test first:** A test that requires a dated record under 90 days old fails, because no record exists.
- **Done when:** Six tasks pass in each tool in both languages: find the release status, search, change theme, use the window demo, read the comparison table, open a page in reading mode.
- **Gate:** Unit test on the age of the record.
- **Breaking:** None.
- **Rollback:** None needed.
- **Website categories lifted:** Accessibility; Testing.
- **Effort:** M · **Depends on:** none · **Owner:** Sebastien Rousseau or a tester

```sh
python3 -m unittest tests.test_page_contract
```

#### P0.8. Offer one way to hear about the first image

- **Problem:** F10. The site says there is no signed download, then gives an interested reader nothing to do next.
- **Change:** Add a "Tell me when it is ready" action to the opening, release and USB pages.
- **Files:** `_layouts/index.html`, `content/release.md`, `content/live-usb.md` and the French files; `i18n/*.toml`.
- **Interface:** Links to the existing release feed and to GitHub release notifications. No form and no personal data under option A of D4.
- **Test first:** A page-contract test that looks for the action on six pages fails.
- **Done when:** The action is on all six pages, works without JavaScript, and announces the image within a day of its release.
- **Gate:** `tests/test_page_contract.py`.
- **Breaking:** None.
- **Rollback:** Remove the link.
- **Website categories lifted:** User journey; Business.
- **Effort:** S · **Depends on:** D4 · **Owner:** Claude

```sh
rg -n 'releases.atom' public/index.html public/release/index.html
```

#### P0.9. Make the checks compulsory on main

- **Problem:** F13. A ruleset protects `main` since 2026-12-30. It asked for "Verify Lean 4 Proofs (beonux.github.io)", which no workflow makes, so nothing could be merged.
- **Change:** The owner took that name off the list and added four others on 2026-12-31. The proofs run in "build" and in "The whole release check".
- **Files:** GitHub repository settings.
- **Interface:** Direct pushes to `main` are refused.
- **Test first:** The list named a check that no job makes.
- **Done when:** Each name on the list is the name of a job, and Scorecard's Branch-Protection check rises above 0.
- **Gate:** OpenSSF Scorecard, weekly.
- **Breaking:** Yes: no direct push to `main`.
- **Rollback:** Remove the rule.
- **Website categories lifted:** Testing; Security; Standards.
- **Effort:** S · **Depends on:** D8 · **Owner:** Sebastien Rousseau

```sh
gh api repos/beonux/beonux.github.io/rulesets/30911413
```

#### P0.10. Publish the first tagged release

- **Problem:** F16. The repository has no tag and no release. `main` is an empty commit; the launch merge fills it, and `AGENTS.md` sets the launch at 0.0.1.
- **Change:** Tag `v0.0.1` on the launch commit, with the tested package, its checksum, the SBOM and the Lean certificate attached.
- **Files:** `CHANGELOG.md`, `scripts/sbom.py`, `.github/workflows/pages.yml`.
- **Interface:** Signed tag `v0.0.1`; release title `beonux.github.io 0.0.1`.
- **Test first:** Answers `release not found`.
- **Done when:** The release lists the package, checksum, SBOM and certificate; the live files match the package.
- **Gate:** A release step that refuses an unsigned tag or a mismatched checksum.
- **Breaking:** None.
- **Rollback:** Publish 0.0.2; a published tag is never rewritten.
- **Website categories lifted:** Launch readiness; Standards.
- **Effort:** M · **Depends on:** D10, P0.5 · **Owner:** Claude (prepare), Sebastien Rousseau (sign, publish)

```sh
gh release view v0.0.1 -R beonux/beonux.github.io --json name,assets
```

#### P0.11. Register the site with Google, Bing and Ahrefs

- **Problem:** F1 blocks this until launch. Three Google verification records already exist on the domain, so Search Console may only need the sitemap (F17).
- **Change:** Confirm the domain property, submit one sitemap to each console and run the first Ahrefs audit.
- **Files:** `docs/RUNBOOK.md`; the three consoles.
- **Interface:** One submitted address: `https://beonux.com/sitemap.xml`.
- **Test first:** No console has a sitemap for this site that can be fetched: the address redirects.
- **Done when:** Google and Bing report the sitemap read with 64 pages and no error; Ahrefs reports no error; counts are in the runbook.
- **Gate:** Counts re-read at each release and logged in the runbook.
- **Breaking:** None.
- **Rollback:** Remove the sitemap from the console.
- **Website categories lifted:** SEO; Launch readiness.
- **Effort:** S · **Depends on:** P0.5 · **Owner:** Sebastien Rousseau (accounts), Claude (steps, analysis)

```sh
dig +short TXT beonux.com @1.1.1.1
```

#### P1.1. Offer a signed image

- **Problem:** F6. `beonux-core` has no release. The main journey, download then check then boot, has no first step.
- **Change:** Replace the status note with a real download once `beonux-core` publishes one: size, version, checksum, signature and instructions.
- **Files:** `content/release.md`, `content/live-usb.md`, French files, `_layouts/index.html`, `scripts/page_rewrites.py`.
- **Interface:** One download action; figures read from the release, never typed by hand.
- **Test first:** The command prints `0`.
- **Done when:** A person on macOS and one on Windows each follow the page from download to a verified USB stick without help.
- **Gate:** A test that compares the page's size and checksum with the release.
- **Breaking:** None.
- **Rollback:** Return to the status note and withdraw the release.
- **Website categories lifted:** User journey; Trust; Content.
- **Effort:** L · **Depends on:** the image work in `beonux-core` · **Owner:** Sebastien Rousseau (image, signing), Claude (pages)

```sh
gh api repos/beonux/beonux-core/releases --jq length
```

#### P1.2. Publish results from real machines

- **Problem:** F7. The captures come from a virtual machine. The page tells readers to test Wi-Fi, sleep and sound themselves, and shows no result of ours.
- **Change:** Test at least three machines and show what worked, what did not and on which build.
- **Files:** New `data/hardware.toml`, `content/intel-mac.md`, `content/live-usb.md`, French files.
- **Interface:** New address `/hardware/` and `/fr/hardware/`.
- **Test first:** A test that requires a build, date and tester for every published result fails on an empty file.
- **Done when:** Three machines, one of them an Intel Mac, each with ten checks, a build number, a date and a tester.
- **Gate:** Schema test on `data/hardware.toml`; Lean rule that no result appears without a build and date.
- **Breaking:** None.
- **Rollback:** Mark a result withdrawn, with the reason.
- **Website categories lifted:** Trust; Content; User journey.
- **Effort:** L · **Depends on:** P1.1 · **Owner:** Sebastien Rousseau (machines), Claude (pages, checks)

```sh
make check
```

#### P1.3. State how the project pays its way

- **Problem:** F11. No sponsorship, support or partner route exists, and no document names a model. The business score cannot move without a decision.
- **Change:** Write the chosen model into the plan and, if public, one plain page.
- **Files:** Section 4 of this plan; possibly `content/support.md` and its French version.
- **Interface:** Possibly `/support/` and `/fr/support/`.
- **Test first:** Section 4 has no target and no date.
- **Done when:** The model, its first measurable target and its date are in section 4, and any public offer has a working next step.
- **Gate:** Quarterly review of the target.
- **Breaking:** None.
- **Rollback:** Remove the page.
- **Website categories lifted:** Business.
- **Effort:** M · **Depends on:** the yearly costs (D22) · **Owner:** Sebastien Rousseau (page, costs), Claude (draft)

```sh
make check
```

#### P1.4. Split the stylesheet and remove dead rules

- **Problem:** F12. `_layouts/styles.css` has 2,106 lines against a limit of 500. Later rules override earlier ones, which already caused one wrong heading size on 2026-12-26.
- **Change:** Divide `styles.css` by purpose into files of at most 500 lines, joined at build time, and delete rules no page uses.
- **Files:** `_layouts/styles.css`, new `_layouts/styles/*.css`, `Makefile`, `tests/test_site_build.py`.
- **Interface:** None for visitors.
- **Test first:** A test that caps each source file at 500 lines fails at 2,106.
- **Done when:** Every source file is within 500 lines, and screenshots of 26 pages at three sizes match those taken before.
- **Done on 2026-12-31:** Ten files, none over 500 lines. `scripts/check_styles.py` names a rule, a variable or a movement that no page uses, and is part of `make check`. Every computed style of 72 pages at two sizes was compared before and after; what differed also differed between two runs of the old pages.
- **Gate:** Line-limit test; `scripts/check_styles.py`.
- **Breaking:** None.
- **Rollback:** Revert the commit.
- **Website categories lifted:** Code quality; Performance.
- **Effort:** L · **Depends on:** P0.3 · **Owner:** Claude

```sh
wc -l _layouts/styles/*.css
```

#### P1.5. Use one hosting file and one source of headers

- **Problem:** F15. The website standard names `wrangler.jsonc` and lets only the Cloudflare zone set headers. The site ships `wrangler.toml` and a `_headers` file.
- **Change:** Move `wrangler.toml` to `wrangler.jsonc`, and keep security headers in one agreed place.
- **Files:** `wrangler.toml`, `assets/worker-headers`, `.github/workflows/pages.yml`, `docs/ARCHITECTURE.md`.
- **Interface:** None for visitors.
- **Test first:** A test that looks for `wrangler.jsonc` fails.
- **Done when:** A dry run lists the same routes and assets as before, and each security header appears exactly once on the live site.
- **Gate:** `tests/test_site_build.py`; P1.8.
- **Breaking:** None.
- **Rollback:** Restore `wrangler.toml`.
- **Website categories lifted:** Standards; Security.
- **Effort:** S · **Depends on:** D11 · **Owner:** Claude; Sebastien Rousseau for a zone rule

```sh
npx --yes wrangler@4.173.1 deploy --dry-run --env production
```

#### P1.6. Lock the audit tools

- **Problem:** F18. The build runs `npx --yes` with exact top-level versions, but their own dependencies are chosen afresh on each run. The deploy step does this while it holds a Cloudflare token.
- **Change:** Give Lighthouse, axe and Wrangler a committed lockfile and install from it.
- **Files:** New `tools/package.json` and `tools/package-lock.json`; `Makefile`; `pages.yml`; `dependabot.yml`.
- **Interface:** None.
- **Test first:** A test that rejects `npx --yes` in the Makefile and workflows fails.
- **Done when:** No `npx --yes` remains, installs use the lockfile, and `npm audit` is clean.
- **Gate:** New test; Dependabot on `tools/`.
- **Breaking:** None.
- **Rollback:** Revert the commit.
- **Website categories lifted:** Security; Code quality.
- **Effort:** M · **Depends on:** P0.3; no new tool, the same three · **Owner:** Claude

```sh
npm ci --prefix tools --ignore-scripts
```

#### P1.7. Make the typeface pages lighter

- **Problem:** F19. `/typeface/` and `/fr/typeface/` transfer 1.18 MB against a median of 0.45 MB. All other pages stay under 1 MB.
- **Change:** Load the full font files only when a reader uses the specimen.
- **Files:** `fonts/specimen*.html`, `fonts/specimen.js`, `content/typeface.md`, `scripts/page_rewrites.py`.
- **Interface:** None.
- **Test first:** A page-weight limit of 700 KB fails on two pages.
- **Done when:** Every page is under 700 KB on first load and the specimen still shows every style.
- **Gate:** `scripts/check_weight.py` in `make check` opens every page in Chrome and fails above 700 KB.
- **Result (2026-12-30):** 36 pages, none above 700 KB; the heaviest is `/fr/` with 589 KB. Counted at 1440 by 900 on a sharp screen, before scrolling, text compressed. The film of the opening loads once its window is in view, and is not in that number.
- **Breaking:** None.
- **Rollback:** Revert the commit.
- **Website categories lifted:** Performance.
- **Effort:** S · **Depends on:** P0.2 · **Owner:** Claude

```sh
make verify-website
```

#### P1.8. Check the live site every day

- **Problem:** F20. Nothing watches the domain. A redirect replaced the whole site and no check in this repository reported it.
- **Change:** `scripts/check_live.py` compares the live files, redirects and headers with the tested build; `scripts/check_links.py` reads the certificate and outbound links. `.github/workflows/live.yml` runs both and the image check every day, and starts by itself when it reaches `main`. Still to do after launch: a deliberate fault, and 28 days without one.
- **Files:** `scripts/check_live.py`, `scripts/check_links.py`, `.github/workflows/live.yml`, `docs/RUNBOOK.md`.
- **Interface:** None.
- **Test first:** The script reports every page but the first as missing today.
- **Done when:** It passes for 28 days, and a deliberate fault on the preview opens one issue.
- **Gate:** The scheduled workflow itself, with one issue per fault.
- **Breaking:** None.
- **Rollback:** Disable the workflow.
- **Website categories lifted:** Launch readiness; Testing; SEO.
- **Effort:** M · **Depends on:** P0.5 · **Owner:** Claude

```sh
python3 scripts/check_live.py --origin https://beonux.com
```

#### P1.9. Report real speed and search results every 28 days

- **Problem:** F21. All speed figures come from a test machine. Rankings and visits do not exist yet.
- **Change:** Record field Core Web Vitals, clicks, impressions and indexed pages in one dated table.
- **Files:** New `docs/SEARCH-AND-SPEED.md`; Search Console exports.
- **Interface:** None: no tracking script is added (D9).
- **Test first:** A test for a table row under 35 days old fails.
- **Done when:** Two reports in a row show all measured pages in Google's good range and no indexing error, or say plainly that traffic is too low to measure.
- **Gate:** Unit test on the age of the latest row.
- **Breaking:** None.
- **Rollback:** None needed.
- **Website categories lifted:** Performance; SEO.
- **Effort:** S · **Depends on:** P0.11, D9 · **Owner:** Sebastien Rousseau (exports), Claude (report)

```sh
make check
```

#### P1.10. Put the product, not an old laptop, first

- **Problem:** F22. The first picture was an illustrated 2019 Intel MacBook Air. It suggested a project for old Macs, while the main audience owns a PC. A row of drawn windows replaced it on 2026-12-26, and pictures of the real desktop replaced those on 2026-12-30. The reader test is left.
- **Change:** Replace the 2019 MacBook Air in the opening with real Beonux windows on a plain laptop.
- **Files:** `_layouts/index.html`, `_layouts/partials/device-scene.html`, `images/`, `_layouts/styles/`.
- **Interface:** New versioned image names on cloudcdn.pro.
- **Test first:** The page-contract test for the new opening picture fails.
- **Done when:** The opening shows a real capture, the main text loads within 1.7 s in the lab, and four of five readers in P1.11 can say what Beonux is.
- **Gate:** Lighthouse limits; P1.11.
- **Breaking:** None.
- **Rollback:** Restore the previous image, which stays published.
- **Website categories lifted:** Design; Copy.
- **Effort:** M · **Depends on:** D6, P1.4 · **Owner:** Claude (options), Sebastien Rousseau (choice)

```sh
make verify-website
```

#### P1.11. Watch five people use the site

- **Problem:** F23. No one outside the project has been observed using the site. Design, copy and journey scores are opinions until then.
- **Change:** Ask five PC or Mac owners to decide whether Beonux is for them, without help.
- **Files:** New `docs/READER-TEST.md`.
- **Interface:** None.
- **Test first:** No record exists.
- **Done when:** Four of five can explain what is different about Beonux, find the release status in under a minute and name their next step. Each failure becomes a finding.
- **Gate:** Repeat before each change to the opening.
- **Breaking:** None.
- **Rollback:** None needed.
- **Website categories lifted:** Design; Copy; User journey.
- **Effort:** M · **Depends on:** P0.5 · **Owner:** Sebastien Rousseau (people), Claude (script, analysis)

```sh
make check
```

#### P1.12. Record decisions and the site runbook

- **Problem:** F24. There is no decision record, no declared tier, and `docs/RUNBOOK.md` does not follow the standard's form.
- **Change:** Add decision records, `.compliance.yml` and the standard's website runbook.
- **Files:** New `docs/adr/`, `.compliance.yml`, `docs/WEBSITE-RUNBOOK.md`.
- **Interface:** None.
- **Test first:** The three files are missing.
- **Done when:** Each made decision in section 2 has a record, and every runbook tick cites a command and its result.
- **Gate:** `check_plan.py` in `make check`.
- **Breaking:** None.
- **Rollback:** Revert the commit.
- **Website categories lifted:** Standards.
- **Effort:** S · **Depends on:** P0.5 · **Owner:** Claude

```sh
python3 ~/Code/Public/Python/standards/scripts/check_plan.py docs/IMPLEMENTATION-PLAN.md
```

#### P1.13. Earn the OpenSSF passing badge

- **Problem:** F25. Scorecard gives 0 for CII-Best-Practices, and that is one of the five open code-scanning alerts.
- **Change:** Complete the public questionnaire from repository evidence.
- **Files:** `README.md`, `SECURITY.md`.
- **Interface:** None.
- **Test first:** The alert is open.
- **Done when:** The badge shows passing and the alert closes on the next scan.
- **Gate:** OpenSSF Scorecard.
- **Breaking:** None.
- **Rollback:** Remove the badge.
- **Website categories lifted:** Security; Standards.
- **Effort:** S · **Depends on:** P0.10 · **Owner:** Sebastien Rousseau (submits), Claude (draft answers)

```sh
gh api 'repos/beonux/beonux.github.io/code-scanning/alerts?state=open' --jq length
```

#### P2.1. Keep every claim tied to its source

- **Problem:** F26. The comparison describes ten other systems that change without notice. Their links work, but no date shows when each sentence was last checked.
- **Change:** List each factual claim with its source and date, and fail the build when one is too old.
- **Files:** `data/claims.toml`, `scripts/check-claims.py`, `tests/test_claims.py`, `Makefile`.
- **Interface:** None.
- **Test first:** `tests/test_claims.py` refuses a changed sentence, a missing source and a record over 90 days old.
- **Done when:** All comparison rows and hardware statements have a source and date, and an expired one stops the build.
- **Gate:** `make check`, which every pull request runs.
- **Breaking:** None.
- **Rollback:** Extend a date only after re-reading the source.
- **Website categories lifted:** Trust; Content; Testing.
- **Effort:** M · **Depends on:** P0.3 · **Owner:** Claude (register), Sebastien Rousseau (review)

```sh
make check
```

#### P2.2. Prove the live site, not only the build

- **Problem:** F27. Today's proof covers the files that were built. It says nothing about what visitors receive.
- **Change:** Feed the daily live observations into a Lean certificate.
- **Files:** New `proofs/BeonuxSiteProofs/Live.lean`; `scripts/check_live.py`.
- **Interface:** A downloadable certificate for each day.
- **Test first:** The target does not exist.
- **Done when:** The certificate covers status, headers, redirects and file identity for every public page, and a changed byte on the preview makes it fail.
- **Gate:** `live.yml`.
- **Breaking:** None.
- **Rollback:** Remove the target; P1.8 still reports faults.
- **Website categories lifted:** Testing and Lean; Security.
- **Effort:** M · **Depends on:** P1.8 · **Owner:** Claude

The target is part of this item, so it does not exist yet:

```text
make verify-live
```

#### P2.3. Show who uses it and where to talk

- **Problem:** F28. The repository has no stars or forks, and the site has no community link or user account. That is normal before launch, and it still costs trust.
- **Change:** Choose one community home, publish named accounts with permission, and list contributors.
- **Files:** `content/contact.md`, `content/press.md` and French files.
- **Interface:** One community link.
- **Test first:** A test that requires a permission note for each quoted person fails on a sample without one.
- **Done when:** Five people outside the project have reported results that anyone can open.
- **Gate:** Test that rejects a quotation without a source and permission.
- **Breaking:** None.
- **Rollback:** Remove a quotation on request.
- **Website categories lifted:** Trust; Business.
- **Effort:** L · **Depends on:** P1.1, P1.2 · **Owner:** Sebastien Rousseau

```sh
make check
```

#### P2.4. Join the family plan

- **Problem:** F29. The standard allows one plan per product family. The family plan dates from 2026-12-19 and names repositories that have since moved.
- **Change:** Move this plan into `beonux - Plan` as its website part, and refresh that plan's members.
- **Files:** `docs/IMPLEMENTATION-PLAN.md` in `beonux-core`; this file.
- **Interface:** This page gains a superseded banner.
- **Test first:** Two plans exist for one family.
- **Done when:** One plan covers the family, this one links to it, and the index lists it.
- **Gate:** `check_plan.py`.
- **Breaking:** None.
- **Rollback:** Remove the banner.
- **Website categories lifted:** Standards.
- **Effort:** M · **Depends on:** D1 · **Owner:** Claude; Sebastien Rousseau (approval)

```sh
python3 ~/Code/Public/Python/standards/scripts/check_plan.py docs/IMPLEMENTATION-PLAN.md
```

### Release Map

| Release | Phase | Items | Breaking | Categories Lifted | Target |
| --- | --- | --- | --- | --- | --- |
| 0.0.1 | P0: launch | P0.1, P0.2, P0.3, P0.4, P0.5, P0.6, P0.8, P0.9, P0.10, P0.11, P1.1, P2.1 | Yes: the old redirect ends | All five | When the signed image is ready; no date |
| 0.0.2 | P1: proof and structure | P0.7, P1.2, P1.3, P1.4, P1.5, P1.6 | No | Architecture, Security, Product | After launch |
| 0.0.3 | P1: evidence from use | P1.7, P1.8, P1.9, P1.10, P1.11, P1.12, P1.13 | No | Performance, Verification, Product | At least 28 days after launch, for field data |
| 0.0.4 | P2: claims others can check | P2.2, P2.3, P2.4 | No | Verification, Product | After 0.0.3 |

**This week:** the handbook and the press room get their hosting files, and the owner reads the draft of the sponsorship page (P1.3).

**Order for launch day:** P1.1 signed image, P0.6 sign-off of the changed text, P0.9 protection, merge of pull request 7, P0.5 cutover, live checks, P0.10 release, P0.11 consoles.

## 8. Risks and Trade-offs

| Risk or Trade-off | Likelihood | Impact | Mitigation | Trigger to Act |
| --- | --- | --- | --- | --- |
| The signed image takes long, and a finished site stays offline | Medium | High | The preview stays current; `beonux-core` owns the image work | No signed image by the next review of this plan |
| Visitors expect a download and leave | High | Medium | Status in the opening; a way to be told (P0.8) | Readers in P1.11 miss the status |
| The cutover exposes a wrong zone rule | Medium | High | Preview first; the redirect can be restored | Any failed check in P0.5 |
| Image host outage leaves pages without pictures | Low | Medium | Text and layout work without images; daily check | P1.8 reports an image fault |
| A comparison sentence becomes untrue | Medium | Medium | Dated claims (P2.1) | A vendor changes its release or design |
| Moving headers to one place drops one | Low | High | Compare live headers before and after (P1.5) | A missing header |
| Scores are treated as the goal | Medium | High | Each 10 needs an outside check, not an opinion | A score rises without new evidence |

## 9. Not to Build

- **Cut** a third language: two languages still need sign-off, and no demand has been measured.
- **Cut** tracking scripts and cookie banners: they would break the privacy page and D9.
- **Cut** invented quotes, user counts, ratings or hardware results: trust is the weakest score, and this would end it.
- **Cut** a new site framework: every page already scores 100 in the lab.
- **Cut** more animation: no evidence says readers need it, and it costs speed and accessibility.
- **Cut** FAQ and software-rating markup: see F30.

**Unchanged and still out of scope:** the operating system itself, its installer and its updates. They belong to the family plan.

## 10. Definition of Done

The plan is complete when:

- every Engineering Scorecard category and every Repository Standard category meets its 10/10 bar on the default branch;
- all 15 website categories meet the "What 10 Takes" column in section 5;
- every bar's gate is a required status check, or a dated record where a person must judge;
- the last two releases kept every category, with no waiver;
- every claim on the site points to its source, test or result;
- the ceilings in section 5 are lifted, or still recorded with their reason.

## 11. Method and Evidence

- **Read:** the working tree on `feat/v0.0.1` (base `d3f59f4`), its workflows and documents, the GitHub settings, the live domain, `AGENTS.md`, `REPO-STANDARD.md` and `WEBSITE-STANDARD.md`, on 2026-12-26.
- **Not done:** a complete release check on the final content; a screen-reader or reading-mode test; any test on physical hardware; a reader test; a look inside the Cloudflare zone or the search consoles; a fresh review of competitor sites for this plan.

| Command | Result | Date |
| --- | --- | --- |
| `make check` | 26 of 26 pages pass | 2026-12-26 |
| `python3 -m unittest discover -s tests` | 46 tests pass | 2026-12-26 |
| `ruff check scripts tests` | Pass | 2026-12-26 |
| GitHub run 51997343222 on `c088982`, `make verify-website` | The old speed rule fails on three pages; everything else passes (F3) | 2026-12-26 |
| Same certificate with real image addresses | Lean accepts it; a diagnosis, not a release pass | 2026-12-26 |
| Page rules on the real tree | Lean accepts them for all 26 pages | 2026-12-26 |
| `make verify-images` | 56 images match their sources | 2026-12-26 |
| `curl -q -sI https://beonux.com/tour/` | 302 to `sebastienrousseau.com` | 2026-12-26 |

## 12. Family Members

| Repository | Role | Latest Release | Plan Coverage |
| --- | --- | --- | --- |
| `beonux/beonux.github.io` | Website | None | This plan |
| `beonux/beonux-core` | System source and image, lead; P1.1 depends on it | None | `beonux - Plan` |
| `beonux/beonux-ai` | Offline assistant, off until turned on | None | Not listed yet |
| `beonux/beonux-makiniri` | Scrolling window manager for the Mac | None | Not listed yet |
| `beonux/beonux-decisions` | Update and rollback rules, in Rust | None | Not listed yet |
| `beonux/beonux-shell` | Desktop | None | `beonux - Plan` |
| `beonux/beonux-icons` | Icons | None | `beonux - Plan` |
| `beonux/beonux-settings`, `-upgrade`, `-recovery`, `-calamares`, `-plymouth`, `-press`, `-wiki` | System parts and documents | None | Family plan, to refresh |
| `sebastienrousseau/cloudcdn.pro` | Image host | Not checked here | Its own plan |

## 13. Sources

Repository facts were read on 2026-12-26 with git, gh, curl and dig.

- Verified: OpenSSF Scorecard, https://api.securityscorecards.dev/projects/github.com/beonux/beonux.github.io
- Verified: image pull request, https://github.com/sebastienrousseau/cloudcdn.pro/pull/316
- Verified: release pull request, https://github.com/beonux/beonux.github.io/pull/7
- Read: `docs/CONTENT-SCORECARD.md` for competitor grades and their linked pages
- Claimed: end of Windows 10 support on 2025-10-14, Microsoft; not re-read for this plan
- Unverified: adoption figures for the systems compared; none were collected

## 14. Plan History

| Plan Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-26 | First website plan, from the audit and the rewrite of the same day |
| 1 | 2026-12-28 | Status refreshed, claims register added (P2.1), first picture decided (P1.10, D6) |
| 1 | 2026-12-29 | Status refreshed: pictures, release check and preview are open again (P0.1, P0.2, P0.4) |
| 1 | 2026-12-29, evening | Six open decisions made (D1, D5, D8, D9, D10, D11), D22 opened, diagrams live, figures measured again |
| 1 | 2026-12-30 | Status refreshed after the green release check; Documentation scored again; review by section 19 begun |
| 1 | 2026-12-31 | Status refreshed: contrast of 7 to 1 everywhere, launch files counted again. No score changed |
| 1 | 2026-12-31, evening | Pages, pictures and statements counted again; complexity of the JavaScript and tests on a Mac added. No score changed |
| 1 | 2027-01-01 | The small page is public; final pictures; one image instead of two; the full parts list rehearsed. No score changed |
| 1 | 2027-01-01, night | D26 to D30 added; the launch day read as a stranger. No score changed |
