# How Beonux verifies a website release

Run `make verify-website` from the website repository. Use Python 3.11 or later, the pinned SSG, Lean 4.37.1 with Lake, Node with npm and a local Chrome installation. Set `CHROME_PATH` to the browser executable if needed. The target builds the site and compiles its Lean contracts before collecting evidence. Allow time for three mobile Lighthouse visits to every route.

## What a green certificate covers

| Area | Evidence from the release | Condition checked by Lean |
| --- | --- | --- |
| Coverage | Page paths from Markdown, the rendered HTML inventory and measured URLs | Every expected page appears exactly once. Each has its language counterpart. Every HTML file belongs to a page, a permanent redirect or the shared error document. |
| Content | Rendered title and prose, language-specific reading ease, sentence and paragraph lengths | Reading ease reaches 60. Sentences stay below 20 words, paragraphs within four sentences, openings within 50 words and estimated passive voice within 15%. |
| Search and SEO | Canonical links, Open Graph URLs, language alternates, structured data, sitemap, locale index, local link targets | Each public page has its own title and description. Canonical addresses, English and French alternates, indexing rules and page identity agree. Error and retired pages declare noindex. |
| Voice | Every section name and the tagline below it, in both languages | A name has at most 8 words. A tagline has 1 to 14 words in one to three beats. Section names are unique on a page. |
| Reader mode | The article element, its paragraphs, hidden ancestors and the share of linked text in each block | One article holds all the prose. No paragraph is hidden and no block is link-heavy enough for a reading mode to drop. |
| Discovery | Open Graph and X tags, structured data, breadcrumb, dates, heading outline, image descriptions, link names and links between pages | Social titles and descriptions match the page. The visible trail equals its BreadcrumbList. Structured data avoids types that need ratings or prices. The sitemap date equals the modified date. Headings never skip a level. At least three pages link to each public page. |
| Crawler files | robots.txt, the sitemap and the JSON feed | Crawling is allowed. The sitemap lists exactly the indexable pages. The feed lists only sitemap pages. |
| Interaction | A USB search and an unmatched search from each page | Results use the current language, include the USB guide and show a translated empty state. Escape closes the dialog and restores keyboard focus to its trigger. |
| Layout | Chrome at 390 × 844 with and without JavaScript and at 1440 × 900 with JavaScript | Each view has one main landmark and one main heading. The title and lead are visible. The frame aligns, the Beonux type scale is applied and the page fits horizontally. The phone exposes its opening text within the first viewport. |
| Golden ratio | Computed body line height relative to font size and actual track widths of guide rows | Body leading measures 1.618 within 0.001. Desktop guide columns measure 1 to 1.618 within 0.002. Narrow guides use one track. Lean also checks the integer polynomial bounds enclosing the positive golden ratio between 1.618033 and 1.618034. |
| Accessibility | axe-core 4.14.1 on phone and desktop, in light and dark, plus Lighthouse | All four named axe observations exist, contain passed rules and report zero violations for the selected WCAG A and AA tags. Lighthouse accessibility reaches 100. The homepage gallery scrolls every caption into view, checks that the text is exposed at its centre and measures at least 4.5:1 contrast. Inconclusive axe rules are retained for human review. |
| Performance | Three new Lighthouse 13.9.0 mobile reports per route | Each page must score 99 or more for performance in two of three runs ([why 99](adr/0006-accept-99-for-speed.md)). Each run must reach at least 95 for performance and 100 for best practices. LCP stays at or below 2.5 seconds, CLS at or below 0.1 and total blocking time at or below 200 ms. Indexable pages reach 100 for SEO. The intentional crawlability exclusion is checked on retired and error pages. |

## Inspect or replay a result

Each run writes to a fresh directory under `.site-audit/`. The release workflow retains the successful evidence as the `website-lean-certificate` artifact. The packed website is built in the same job after the verification step.

- `Certificate.lean` contains the concrete observations and propositions for every page. `Routing.lean` covers HTML file coverage, redirects and the shared error page.
- `measurements.json` holds the inputs in a readable form. `layout.json` includes individual axe outcomes. The raw Lighthouse JSON reports remain under `.lighthouseci/`.
- `result.json` records the coverage totals and fingerprints. The verifier checks the entire public tree before and after collection. A changed tree fails the run.

To replay a saved certificate from the same website revision, run `lake build` inside `proofs/`. Run `lake env lean /absolute/path/to/Certificate.lean` and `lake env lean /absolute/path/to/Routing.lean`. The release propositions use kernel reduction. Dropping a route or sample, breaking an alternate, or changing a measurement beyond its specified bound makes the corresponding proposition fail.

## What still needs people and a live site

The reader-mode rules follow the public behaviour of Firefox Reader View and are a model of it. Open a page in Safari Reader or Firefox before a release. The [accessibility record](ACCESSIBILITY-RECORD.md) says what a person has tested with a screen reader and a reading mode, and how to repeat it. Lean proves that measured values meet the rules above. It cannot prove that a sentence is true or well written.

The browser, parsers and audit tools supply observations to Lean. Editorial accuracy, artistic preference, screen-reader usability during real tasks, search rankings and public field performance each require separate evidence. Body leading and desktop guide columns are the specific dimensions that use the golden ratio. Screen captures retain their native aspect ratios.
