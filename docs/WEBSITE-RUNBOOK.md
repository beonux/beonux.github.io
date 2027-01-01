# Beonux Website Runbook

Domain: beonux.com · Repository: beonux/beonux.github.io · Worker: beonux-website
Last verified: 2026-12-29

The site is not live. A ticked line was checked on the date shown. An open line says who can close it. The rules come from `WEBSITE-STANDARD.md` in the portfolio standards.

## 1. Hosting and deploy

- [x] wrangler config: preview and env.production, route beonux.com/*. `wrangler deploy --dry-run` reads both environments and 278 files (2026-12-26).
- [x] not_found_handling 404-page; html_handling auto-trailing-slash. Set for both environments in `wrangler.jsonc` (2026-12-26).
- [x] Deploy workflow: preview on pull requests, production from main. `.github/workflows/pages.yml` (2026-12-26). It last deployed a preview on 2026-12-28 and has not deployed to production.
- [x] Deploy token created by the owner and stored as a secret. `gh api .../environments/preview/secrets` and the same for `production` list `CLOUDFLARE_API_TOKEN` (2026-12-29).
- [x] GitHub Pages off. The old site was unpublished on 2026-12-27 (D21). GitHub refuses to disable Pages for a repository with this name, so its settings page still exists.

## 2. Cloudflare zone

- [x] DNSSEC on, DS at registrar, AD returned. `dig +dnssec @1.1.1.1` returns the `ad` flag (2026-12-26).
- [ ] Apex and www proxied; verification records DNS-only. Both names answer from Cloudflare (2026-12-26). Owner: confirm the verification records in the dashboard.
- [x] SPF -all, DMARC reject, real mail records. The domain receives mail through Google, so a null MX does not apply (2026-12-26).
- [x] CAA. Five authorities listed (2026-12-26).
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites. TLS 1.0 and 1.1 are refused and http redirects to https (2026-12-26). Owner: confirm the SSL mode and rewrites.
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted. The header is present (2026-12-26). Owner: decide on the preload list after launch.
- [ ] Redirect 1: retired paths (`/pricing/`, `/fr/pricing/`), ordered first. Published in `_redirects`; they answer once the website is deployed.
- [x] Redirect 2: www to apex, one hop, both schemes. `curl -q -sI` on `http://www.beonux.com/fr/` and `https://www.beonux.com/`: 301 to beonux.com (2027-01-01).
- [x] Redirect 3: /index.html to directory. `https://beonux.com/index.html`: 301 to `/` (2027-01-01).
- [x] Redirect 4: trailing slash. `https://beonux.com/fr`: 301 to `/fr/` (2027-01-01).
- [ ] Security headers rule, CSP covering every third-party host. The repository sets these in `_headers` (`docs/adr/0013-headers-in-the-repository.md`); the live check is left.
- [ ] Cache rule for fingerprinted assets. Owner.
- [ ] WAF managed rules and the scanner/method block rule. Owner.
- [ ] Rate limit, log read after one week. Owner.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off. Owner.
- [x] security.txt: Contact security@beonux.com, Policy on GitHub, Expires 2027-12-01. Built file checked (2026-12-26).

## 3. Build

- [x] ssg at the latest release, pinned in mise. 0.0.77 in `mise.toml` (read 2026-12-26).
- [x] Post-build script drops unpublished outputs. `scripts/build-discovery.py` runs in `make build` (2026-12-26).
- [x] No development host in the output. `make check` passes on 26 pages (2026-12-26).

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use /x/. Held by the Lean certificate rules.
- [x] Titles <= 60, descriptions 110 to 160, unique. 22 public pages: titles up to 57, descriptions 122 to 159 (2026-12-26).
- [x] One h1 per page. `make check` (2026-12-26).
- [x] noindex on 404 and retired pages; not in the sitemap (2026-12-26).
- [x] JSON-LD valid. Parsed by the page contract (2026-12-26).
- [x] llms.txt. Published at the root.
- [ ] Every external link 200. 37 answered (2026-12-26). One Microsoft page refuses automated requests with 403, so open it once in a browser. The site has no form.
- [ ] Image alt, width and height; social cards. 60 pictures and films wait for launch day: `make verify-images` (2026-12-29).

## 5. Search consoles

- [ ] Google Search Console verified; sitemap submitted; old ones removed. Three verification records exist. Owner, after launch.
- [ ] Bing Webmaster Tools verified; sitemap submitted. Owner, after launch.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Owner, after launch.
- [ ] Fixed issues sent for validation after the release. Owner, after launch.

## 6. Release

- [ ] `feat/v0.0.1` pull request, preview checked, merged by the owner once the signed image is ready.

## 7. Verification (live domain, after deploy)

- [ ] Every check in `WEBSITE-STANDARD.md` section 7 passes.

## Log

- 2026-12-26: images published on cloudcdn.pro and compared. `beonux.com` and `www` still answer 302 to another site, as intended before launch.
- 2027-01-01: the temporary redirect is off, and `beonux.com` shows the small page in English and French. Checked at 23:56 on 31 December and at 00:00: no fault.
