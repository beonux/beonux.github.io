# Launch day

This page takes beonux.com from its temporary redirect to the website, and back again if something is wrong. Launch day has no date yet: it comes when the signed image is ready ([decision 11](adr/0011-hold-the-launch-for-the-signed-image.md)). The owner makes every change in Cloudflare and GitHub, or approves it. Cloudflare's settings were read on 27 December 2026.

## How things stand before launch

- One Cloudflare redirect rule, "Temporary redirect for unlaunched domain to sebastienrousseau.com", sent every HTTPS address on the domain to the personal site with a 302. The owner switched it off on 31 December 2026, before 23:56. It is kept, as a way back.
- `beonux.com` points to a placeholder (192.0.2.1). Only the website's Worker can answer there, so **the rule may be off only while the Worker is deployed**.
- Since 31 December 2026, 16:27, the Worker `beonux-website` holds one quiet page in English and French, and the route `beonux.com/*` exists ([decision 21](adr/0021-a-quiet-page-before-launch.md)). Its version is `1e12dd0c-f577-4935-8492-18043ece506b`.
- That page is public now. **A production deployment is public at once.** See which state holds with `curl -q -sI https://beonux.com/`: 302 is the rule, 200 is the page.
- While the rule is off, `docs.beonux.com` and `media.beonux.com` do not answer, until their own Workers are deployed. No public page linked to them on 31 December 2026.
- The rule also covers other names. After launch, `calendar`, `docs`, `drive`, `groups`, `mail`, `sites` and `start` go to Google again. `doc` points to the placeholder, so rule A below covers it.

## Before launch day

1. Done on 28 December 2026: the owner read both languages, written for launch day, and signed off (P0.6).
2. The release pull request from `release/0.0.1` is open. It is made on the day and takes the place of pull request 7, which `main` cannot take, because it takes signed commits only. Every check on it passes, and the preview matches the package its run tested. Use the commands of step 4 with that run's number, and add `--preview --origin https://beonux-website-preview.team-rousseau-account.workers.dev` to the last one.

3. Done on 27 December 2026: in Cloudflare, under beonux.com, Rules, Redirect Rules, three rules sit **below** the temporary one, each a 301 that keeps the query string. The first match wins, so HTTPS visitors see no change yet. Plain HTTP already reaches the rules, and all three were tested that way.

| Rule | When | Go to |
| --- | --- | --- |
| A. Other names to the main address | `http.host in {"www.beonux.com" "doc.beonux.com"}` | `concat("https://beonux.com", http.request.uri.path)` |
| B. Remove index.html | `http.host eq "beonux.com" and ends_with(http.request.uri.path, "/index.html")` | `concat("https://beonux.com", substring(http.request.uri.path, 0, -10))` |
| C. Add the final slash | `http.host eq "beonux.com" and not ends_with(http.request.uri.path, "/") and not http.request.uri.path contains "." and not starts_with(http.request.uri.path, "/cdn-cgi/") and not http.request.uri.path in {"/pricing" "/fr/pricing" "/fonts/specimen" "/fonts/specimen-fr"}` | `concat("https://beonux.com", http.request.uri.path, "/")` |

Rule C leaves four retired addresses to the Worker, which sends each to its replacement in one step.

4. The signed image is published, and the pages offer it with its size, checksum and signature (P1.1). The owner reads the changed text in both languages.
5. Every statement in `data/launch-proof.toml` has a link to its evidence and a date. Until then the production build stops at its first step. See what is missing with `python3 scripts/check-launch-proof.py --production`.
6. Three of those statements, `fallback`, `go-back` and `update-settings`, ask for a real newer version, and on the day of 0.0.1 there is none. The owner decides before launch day: sign a second version for tests only, or leave these sentences out until 0.0.2.

## The handbook and the press room

`docs.beonux.com` and `media.beonux.com` launch the same way, each from its own repository. Their hosting files were tried on this Mac on 29 December 2026. On 31 December 2026 `docs` had a DNS record and `media` had none. The temporary rule sends `docs.beonux.com` to the personal site, so every link to a manual leads there until the rule is off. The owner does these steps before launch day:

1. In GitHub, in `beonux-wiki` and `beonux-press`, create the environment `production`; on 1 January 2027 both had only `preview`. Give both environments the secret `CLOUDFLARE_API_TOKEN` and the variable `CLOUDFLARE_ACCOUNT_ID`. Limit `production` to `main`.
2. In Cloudflare, let that token edit Workers scripts and the routes of beonux.com.
3. After the first production deployment, add a proxied A record to 192.0.2.1 for `media`, and check the one for `docs`. The Worker answers in its place. While the temporary rule is on, both names still go to the personal site.
4. Check that `https://docs.beonux.com/no-such-page/` and `https://media.beonux.com/fr/no-such-page/` answer 404 in the right language.

The README shows the picture of the old desktop until launch day. Change it to `home/share-0.0.1.jpg` once that file is live.

Both show the pictures and films that `data/launch-images.txt` names, which wait for the signed image: the target live-pictures in their own Makefiles stops the production build until they are on cloudcdn.pro. To undo a launch, delete the DNS record.

The page "What Beonux is made of" needs the list of the released image: the file `beonux-v3_0.0.1.inventory.json` of the release takes the place of `data/inventory.json`. Until then the page holds a small test list, and `tests/test_parts_page.py` accepts no other. The list of image dev.283, with 932 parts, was tried in a copy on 1 January 2027.

## On launch day

| Step | Who | What | How to know it worked | How to undo it |
| --- | --- | --- | --- | --- |
| 1 | Owner | Merge the release pull request with a merge commit, which keeps the signed commit | `main` contains the branch | Nothing is public yet. Revert the merge in a new commit |
| 2 | GitHub | Test and deploy to production, in about 30 minutes. The website takes the place of the quiet page, and with the rule off visitors see it now | The `deploy` job passes, and Workers Routes lists `beonux.com/*` for `beonux-website` | Roll back to the quiet page in Workers, `beonux-website`, Deployments |
| 3 | Owner | First check that Workers Routes also lists `docs.beonux.com/*`: without it, that address stops answering. Then turn off the temporary redirect rule, if it is still on. Do not delete it | `https://beonux.com/` shows the website, and `https://docs.beonux.com/` shows the handbook, not the personal site | **Turn the rule on again** |
| 4 | Claude | Run the live check below | It reports no fault | Step 3's undo, then fix |
| 5 | Owner | Open the homepage, French homepage, tour and Availability on a phone and a computer | They look like the preview | Step 3's undo |

If step 2 fails on the speed score alone, run the failed job again before changing anything. If it fails twice, stop: nothing was deployed, and visitors see no difference.

Step 4 compares the live site with the package that run tested, never with a new local build. `RUN` is the number of the production run:

```sh
gh run download RUN -n tested-website -D /tmp/beonux-live
tar -xzf /tmp/beonux-live/website.tar.gz -C /tmp/beonux-live
python3 scripts/check_live.py --public /tmp/beonux-live/public
```

It checks every published file byte for byte, the retired addresses, `www`, `http`, the final slash, the 404 page and the security headers. It also checks that search engines may list the site.

## After the switch

1. Protect `main`, so that the checks are compulsory (P0.9).
2. Tag and publish release 0.0.1 (P0.10).
3. Submit the sitemap to Google, Bing and Ahrefs (P0.11).
4. Measure the live site: `npm ci --prefix tools --ignore-scripts`, then `python3 scripts/check_live_speed.py --origin https://beonux.com --out /tmp/beonux-speed`.
5. After a week without a fault, delete the temporary rule. Until then it is the way back.

A later release that goes wrong is undone in Cloudflare: Workers, `beonux-website`, Deployments, then roll back to the previous version. For the first release, the previous version is the quiet page. The temporary rule is a second way back.
