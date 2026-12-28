# Operations Runbook: Beonux Official Website (`beonux.github.io`)

## Purpose

This runbook defines deterministic verification, release readiness,
observability, and rollback procedures for `beonux/beonux.github.io`.

## Local Verification Checklist

Run every verification gate from the repository root:

```bash
make lean
make test
make coverage
make bench
make sbom
make telemetry
```

## Telemetry and SBOM Contracts

### Telemetry (`beonux.telemetry.v1`)

`python3 scripts/observability.py` emits a deterministic JSON document
recording:

- `lean_theorems` and `lean_sorry_free`: count and soundness of Lean 4 proofs.
- `security_proofs`: confirmation that `Security.lean` is present and verified.
- `fuzz_targets`: number of ClusterFuzzLite targets under `fuzz/`.
- `workflows` and `workflows_sha_pinned`: strict 40-character SHA pinning audit.
- `reuse_present` and `licenses_dir`: REUSE 3.3 compliance status.
- `sbom_generator`, `architecture_doc`, `threat_model_doc`, `runbook_doc`:
  supply-chain and governance readiness flags.

### Deterministic SBOM (`SPDX-2.3`)

`python3 scripts/sbom.py` generates a byte-deterministic SPDX 2.3 JSON
bill of materials with SHA-256 digests for every tracked source file and
verifies double-run byte identity via `--verify`.

## Incident Response and Rollback

1. **Failed CI or Regression:** Halt merge on `feat/v0.0.1`, inspect failing
   gate logs, reproduce locally with `make test` / `make lean` / `make coverage`,
   and fix root cause before re-pushing signed commits.
2. **Supply-Chain Alert:** Rotate credentials if needed, audit workflow SHAs
   via `python3 scripts/observability.py`, regenerate and compare SPDX SBOM
   digests via `python3 scripts/sbom.py --verify`.
3. **Runtime / Boot Regression (OS Components):** Rely on automatic A/B
   rollback to the last known-good verified slot and inspect health telemetry.

## Website launch on beonux.com

[Launch day](LAUNCH-DAY.md) lists the steps in order, with the way back from each.

The build packages the tested site and the Wrangler configuration together. Deployment verifies the artifact checksum before unpacking it. The feature branch is the v0.0.1 launch candidate. Keep the production merge until the signed image is ready and the owner agrees.

Configure separate GitHub environments named `preview` and `production`. Each needs a scoped `CLOUDFLARE_API_TOKEN` secret and a `CLOUDFLARE_ACCOUNT_ID` variable. Enable the account's workers.dev subdomain for preview. The production route needs a proxied DNS record for beonux.com. Remove any conflicting redirect to the founder's website during cutover. Check the previous Worker version and DNS settings before changing traffic.

Publish the site's images on cloudcdn.pro first. `make verify-images` must pass before the preview build can deploy. Some guide links point to fixed commits of the v0.0.1 branches. After those branches merge, move them and the README links to `main`.

1. Open the preview from the same-repository pull request. Check the status, French search, keyboard navigation, full-size captures and a missing route. Inspect the preview response for `X-Robots-Tag: noindex, nofollow`.
2. After the approved merge, request the homepage, French release guide and sitemap on beonux.com. Expect HTTP 200 and matching canonical URLs. A missing route must return HTTP 404. Both former pricing routes should permanently redirect to the matching USB guide.
3. Verify the domain in Google Search Console, Bing Webmaster Tools and Ahrefs using the owner's accounts. Use a DNS TXT record for Search Console and Ahrefs, so no token enters the site. Bing can import the verified Search Console property. Submit the root sitemap. Set Ahrefs Site Audit to start from `https://beonux.com/` and the sitemap. Inspect a URL in each language and confirm that crawlers see the released site.
4. Compare mobile field LCP, INP and CLS at the 75th percentile once enough visits accumulate. Record device, network, route, time window and sample size. Check the hardware and ISO status against the signed release before changing availability copy.

For a website regression, roll back the production Worker to its recorded previous version from Cloudflare Deployments. Recheck the homepage, canonical host and missing-route status. DNS and zone redirects require their own restoration if changed.

Renew the expiry in `assets/security-contact.txt` before 1 December 2027 and verify both published copies. Check the release mailing address and disclosure policy at renewal.

The release workflow runs `make verify-website` against every rendered page. It keeps the kernel-checked certificates and browser evidence with the tested release. The [website verification guide](WEBSITE-VERIFICATION.md) describes the measured properties, budgets and replay commands.

### Editorial review for the 0.0.1 launch

Publication waits for the signed image and for the owner's approval. Both languages use the same route structure. The image announcement depends on published release evidence. Check that evidence before the website launch.

| Page (English and French) | Reader’s question | Evidence to review |
| --- | --- | --- |
| Home | Why would I try another operating system? | Desktop captures, feature limits and release status |
| Tour | How do I open apps and move between my windows? | Shell key bindings, six captured states and film captions |
| Switching guide | Will my work, games and files move with me? | Windows and Mac vendor guides, Valve Proton guidance and a sample document workflow |
| Intel Mac | Can I try this Intel iMac, Mac mini or MacBook? | Apple model and T2 lists, device-specific results |
| Live USB | What gets erased during a trial? | ISO build guide, installer flow and test disk selection |
| Platform | What does a failed update mean for my files? | Image layout, updater configuration and boot test records |
| Release | Is there a signed download today? | Published ISO release, checksum, signature and independently confirmed key |
| Typeface | Can I read the menus at my normal size? | Font specimen, optical sizes and downloads |
| Privacy | Where do searches and reports go? | Search index, browser storage and actual form destination |
| Contact | How do I report a problem? | Issue routing, disclosure address and removal of personal data |
| Project brief | What has the project demonstrated? | Capture method, pilot criteria, project sources and review status |
| Missing page | How do I get back to a useful guide? | Localised links and HTTP 404 |

Before publication, the responsible human editor records their name, biography link, date, source revision and corrections in the launch PR. The editor checks both languages, compares claims with the linked sources, and updates the public methodology once review is complete. Keep sample scenarios labelled. Use measured hardware results only with the exact model, build and conditions.

For each changed URL, review its actual title, description, canonical, indexability, section headings, language alternate and links in the generated site. Check that readers can reach it from a related guide. Read the extracted article once without the interface. On mobile, inspect the comparison table, lead, keyboard focus and image captions. Run the website release gate against the same build.

### Writing a section

Give each section a short name and a tagline, then the facts. The name carries the words a reader would search for. The tagline has one to three beats. Put a limit beside the claim it limits. Set `updated` in the front matter of both languages when a page changes, since the sitemap publishes that date.

### After the launch

In the verified Search Console property, submit the production sitemap once. Inspect the English and French landing pages and changed guides. Compare Google's selected canonical with the declared one. Request indexing after material revisions. Review the indexed-page and enhancement reports when data arrives. Check Bing separately.

On the first working day of each month, compare the latest complete 28 days with the preceding 28. Split queries containing Beonux (including common spelling variants) from other searches. Group results by page, language and device. Record clicks, impressions, CTR and average position. Investigate pages with falling clicks and queries at positions 8–15 with substantial impressions. Inspect the actual search intent before changing a title or adding a section. Annotate the change date and recheck the next month.

Use field Core Web Vitals when enough visits accrue. Record missing data as such. At the first quarterly review in April 2027, revisit compatibility, published images, recovery results and game guidance. Assign a named reviewer and the next review date in the project issue.

## Daily Check of the Live Website

`.github/workflows/live.yml` runs every day at 06:15 UTC once it is on `main`. It compares beonux.com with the last published package, and checks the redirects, headers, images, certificate and links to other sites. When something is wrong it opens one issue, or adds to the open one. Close the issue once the check passes again.

A link that answers 404 or 410 is a fault. A site that refuses automatic visits is listed as not checked, so open that link by hand. To run the check now: `gh workflow run live.yml`.

## Renew the Statements About Other Products

`data/claims.toml` lists what the site says about other products, where we read it and when. `make check` stops 90 days after the oldest date, first on 2027-03-29.

1. Open each source and compare it with the sentence in both languages.
2. If the sentence is still true, change `checked` to today. If not, correct both pages and the record.
3. Run `make check`.
