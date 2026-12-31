# Beonux content and search scorecard

Reviewed on 26 December 2026 for the local 0.0.1 preview. The question was whether a Mac or PC owner can decide to try, defer or rule out a switch. The sample covers all the desktop projects named in the brief, plus Fedora Silverblue, Arch and Bazzite. Dux Desktop is a shell reference. Fedora Workstation and Silverblue address different adoption decisions.

## Editorial sign-off

The owner approved the English and French text of every page on 29 December 2026, from an A4 copy of the site. The text describes launch day; `data/launch-proof.toml` lists what still needs evidence. The revision is the commit that holds the approved text. Later changes are not part of this record.

| Language | Reviewer | Date | Revision |
| --- | --- | --- | --- |
| English | Sebastien Rousseau | 2026-12-29 | `27e2bf0` |
| French | Sebastien Rousseau | 2026-12-29 | `27e2bf0` |

## How the grades work

The editorial grades are judgments of the linked entry pages and their immediate paths. They use five equally weighted criteria. A 10 answers the question in specific, usable terms with evidence. An 8 gives a clear answer but leaves a material question for another guide or a test. A 6 leaves the reader to infer a step. The mean is out of ten. Operating-system quality, market share and brand reputation carry no weight.

- **Audience** — Can readers recognise their machine, existing system or reason for visiting?
- **Benefit** — Can readers picture a task becoming easier and explain how?
- **Decision** — Can readers tell when the product fits, where it has limits and what to test?
- **Evidence** — Can readers inspect the demonstration, compatibility record or release detail behind the claim?
- **Next step** — Is there a suitable action for both the intended reader and the current release state?

## Editorial comparison

The table below predates both rewrites of 26 December 2026, and the second replaced the copy on every page. The first gave each section a name and a tagline, moved the preview status into the opening and added breadcrumbs. The Beonux grade stays as recorded, since its missing points depend on signed media, hardware results and reader tests rather than on wording.

| Entry page | Audience | Benefit | Decision | Evidence | Next step | Mean /10 | What informed the grade |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [Beonux preview](../content/index.md) | 10 | 9 | 9 | 7 | 9 | 8.8 | The tour, Mac and PC compatibility paths, desktop hardware tests and localised question search give readers a direct route. Captures document the shell. Signed media and physical test results remain outstanding. |
| [Windows 11](https://www.microsoft.com/en-us/windows/) | 8 | 9 | 7 | 8 | 9 | 8.2 | Game offers and hardware options give shoppers a next step. The promotional opening gives someone keeping a laptop less direction. |
| [macOS](https://www.apple.com/os/macos/) | 9 | 10 | 8 | 9 | 9 | 9.0 | Feature demonstrations pair actions with visible results. Availability notes explain which readers can use them. |
| [ChromeOS Flex](https://chromeos.google/products/chromeos-flex/) | 10 | 9 | 9 | 9 | 10 | 9.4 | The audience owns a fleet of existing PCs or Macs. Certification and the trial path answer two separate adoption questions. |
| [Debian Stable](https://www.debian.org/intro/why_debian) | 9 | 8 | 8 | 8 | 8 | 8.2 | Stability has a concrete audience. The three paths for users, developers and organisations carry more weight than a generic feature list. |
| [Ubuntu Desktop](https://ubuntu.com/download/desktop) | 9 | 8 | 10 | 9 | 10 | 9.2 | Support duration, architecture, image size and installation sit beside the download decision. |
| [Linux Mint](https://linuxmint.com/) | 9 | 9 | 8 | 8 | 9 | 8.6 | Everyday activities, edition choices and an installation guide give a first-time visitor a practical route into Linux. |
| [Zorin OS](https://zorin.com/os/) | 10 | 9 | 9 | 8 | 9 | 9.0 | The visitor is switching from Windows or macOS. Layout examples make familiarity visible before the download. |
| [Fedora Workstation](https://fedoraproject.org/workstation/) | 8 | 8 | 8 | 8 | 9 | 8.2 | Workstation gives GNOME a clear place among Fedora editions. The breadth of alternatives adds a decision for a newcomer. |
| [Fedora Silverblue](https://fedoraproject.org/atomic-desktops/silverblue/) | 9 | 9 | 9 | 9 | 9 | 9.0 | Previous versions, Flatpak and Toolbx explain what changes for the user when the system updates as a unit. |
| [CachyOS](https://cachyos.org/) | 9 | 9 | 8 | 8 | 9 | 8.6 | CPU targets and compiler choices explain the speed proposition. A prospective user still needs measurements for their workload. |
| [Arch Linux](https://archlinux.org/about/) | 9 | 8 | 9 | 8 | 8 | 8.4 | Starting from a minimal system is an explicit choice. Rolling updates and user responsibility set expectations early. |
| [Pop!_OS](https://system76.com/pop) | 9 | 9 | 8 | 8 | 9 | 8.6 | Tiling and workspaces give a reason to look at COSMIC. Hardware-specific downloads help a visitor take the next step. |
| [Bazzite](https://bazzite.gg/) | 10 | 9 | 9 | 8 | 9 | 9.0 | The reader can identify their device and gaming setup. Steam and the device choices lead into the download. |
| [Dux Desktop](https://duxlabs.dev/) | 8 | 9 | 8 | 8 | 9 | 8.4 | Names supported compositors and offers a path to installation and documentation. The comparison concerns its shell. |

## On-page SEO comparison

The same eight binary checks ran against the initial HTML of each linked page. The Beonux sample came from the local production build. All remote samples returned HTTP 200 after redirects. Each group has two possible points. The grade is ten times the number of passes divided by eight, rounded to one decimal.

| Group | Two checks |
| --- | --- |
| Snippet | One nonempty title in the document head. One nonempty meta description. |
| Identity | One canonical URL matching the final URL after normalising the trailing slash. A declared HTML language. |
| Outline | One nonempty H1. At least one H2. |
| Discovery | At least three distinct same-host link targets beyond fragment-only navigation. No HTML robots noindex directive. |

These checks describe a page as delivered. A multilingual site can choose a different canonical. Helpful documentation can live on another host. Heading and tag presence say little about the quality of a snippet. Search positions, domain authority, HTTP robots headers and competitor field performance are outside this sample. Google describes how to assess a page's purpose and evidence in its [helpful-content guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

| Entry page | Snippet /2 | Identity /2 | Outline /2 | Discovery /2 | HTML checks /10 | Missing signal in this sample |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Beonux preview](../content/index.md) | 2 | 2 | 2 | 2 | 10.0 | All eight present |
| [Windows 11](https://www.microsoft.com/en-us/windows/) | 2 | 2 | 2 | 2 | 10.0 | All eight present |
| [macOS](https://www.apple.com/os/macos/) | 2 | 2 | 2 | 2 | 10.0 | All eight present |
| [ChromeOS Flex](https://chromeos.google/products/chromeos-flex/) | 2 | 2 | 1 | 2 | 8.8 | single H1 |
| [Debian Stable](https://www.debian.org/intro/why_debian) | 1 | 1 | 2 | 2 | 7.5 | description, self-canonical |
| [Ubuntu Desktop](https://ubuntu.com/download/desktop) | 2 | 2 | 2 | 2 | 10.0 | All eight present |
| [Linux Mint](https://linuxmint.com/) | 2 | 1 | 1 | 2 | 7.5 | self-canonical, single H1 |
| [Zorin OS](https://zorin.com/os/) | 2 | 1 | 2 | 2 | 8.8 | self-canonical |
| [Fedora Workstation](https://fedoraproject.org/workstation/) | 2 | 0 | 2 | 2 | 7.5 | self-canonical, HTML language |
| [Fedora Silverblue](https://fedoraproject.org/atomic-desktops/silverblue/) | 2 | 0 | 2 | 2 | 7.5 | self-canonical, HTML language |
| [CachyOS](https://cachyos.org/) | 2 | 2 | 2 | 2 | 10.0 | All eight present |
| [Arch Linux](https://archlinux.org/about/) | 1 | 1 | 1 | 2 | 6.2 | description, self-canonical, single H1 |
| [Pop!_OS](https://system76.com/pop) | 2 | 2 | 2 | 2 | 10.0 | All eight present |
| [Bazzite](https://bazzite.gg/) | 2 | 2 | 2 | 1 | 8.8 | three same-host links |
| [Dux Desktop](https://duxlabs.dev/) | 2 | 2 | 2 | 2 | 10.0 | All eight present |

## Finding an answer in the preview

About Beonux explains how apps and project tools fit around the read-only system. The switching guide describes trying a Linux project on USB and returning to macOS or Windows. Device guidance then separates a desktop PC, notebook, Intel Mac and Apple silicon Mac. The navigation labels name the destination, including the tour, system comparison, Mac and PC compatibility, live USB guide and downloads.

Twelve browser searches in English and French returned the intended guide or section first. Test inputs included “Can I use an iMac?”, “two monitors”, “Can I run Beonux on an M1 Mac?”, “jeux steam”, “Où télécharger Beonux ?” and “mise à jour”. The guide links also work with JavaScript disabled. These are functional checks. A first-use study should give visitors a goal without prescribing a search term, then record success, elapsed time and where they went next.

## What Beonux needs for a higher grade

| Category | Current evidence | Next evidence for a 10 |
| --- | --- | --- |
| Positioning and benefit | A visitor can see why scrolling windows help on a notebook or external display. The guide separates app choice, recovery and gaming. | Observe first-time Linux users explaining the difference in their own words after reading the opening. |
| Compatibility and migration | The comparison links to thirteen alternatives. The guide covers a real file, an online match and a call. | Publish dated results for named hardware and software, including failures, workarounds and versions. |
| Trust and original reporting | The project identifies its maintainer, discloses drafting assistance and documents the six shell captures. | Obtain named human sign-off in both languages and publish a physical boot and recovery report for each supported CPU tier. |
| Trial and adoption | Readers can tour the shell or build the source preview. The release guide says which media exist. | Publish signed images, the verification key and a tested first-boot route, then observe a first-time installer using it on a Mac and a PC. |
| Readability and accessibility | English and French share the same decisions. Both comparison tables fit a 320-pixel viewport. Reader Mode retains the checked prose and tables. | Observe someone comparing two options with a screen reader and someone completing the trial guide on a phone. |
| Search intent and internal links | The overview, comparison, compatibility, recovery and release guides answer different questions. Links identify their destinations. | Inspect actual query-to-page matches and which searches lead to a completed reader task after launch. |
| Search presentation and technical SEO | The build supplies page-specific titles and descriptions, language alternates, canonicals, sitemaps and WebPage structured data. | Inspect the served URLs after launch and record Google's selected canonical, indexing and any enhancement errors. |
| Real-world speed and engagement | Local audits can measure lab behavior. | Collect mobile field LCP, INP and CLS with enough samples. Record query, device and language for impressions, CTR and position. |

Live indexing, rankings, CTR, field performance and independent user outcomes remain ungraded until evidence is available. Check both languages after launch, then use the monthly [editorial review procedure](RUNBOOK.md).
