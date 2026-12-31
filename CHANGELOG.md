# Changelog

All notable changes to this project will be documented in this file.

## [0.0.1] - unreleased

### Highlights

* **See the desktop before you try it**: one row of windows runs through a laptop and a display.
* **What Beonux is made of**: every part with its reason, licence and source, and a search that forgives mistakes.
* **Two languages**: every page is there in English and French.

### Changes

- Keep the room of a picture and of the search free while they load. The text on 14 pages no longer jumps.
- Use the darker accent `#393D8F` and the lighter quiet text `#B6B6CF` of the desktop. Every pair of text and background now reaches 7:1.
- Run the whole release check on night branches too, and allow short pages for apps and parts.
- Lead from each app and part to the others, name every link in the footer, and shorten or complete the descriptions for search engines.
- Run the tests on a Mac in CI too.
- Measure the complexity of the JavaScript in `make check`, with the limits of the Python code, and split the long functions.
- Take the style rules out that no page used, and name the next one in `make check`.
- Read every command on every page of the documentation in `make check`, not only on four pages, and hold the licence of every file in CI.
- Run every test, and every line of our scripts, on each push. Until now only a pull request did.
- Add the page "What Beonux is made of": every part with its reason, licence, version and source, and a search that forgives mistakes.
- Give each app that we make a page of its own, with its window, what it is good at, and its facts from the list of parts.
- Give the desktop, makiniri, the fonts, the wallpapers, the dotfiles and the updater such a page too.
- Find our apps under Applications in the search. The work of other people stays in the list of parts, one line away.
- Show one row of ten windows through both computers of the opening. It glides to its end and back without a stop, each new window opens with a small pop, and the computers are larger.
- Stand every page on a plain ground. The picture behind them had no maker whom we know.
- Give the website the launcher of Beonux as its search. The words stay in the field, the arrows choose, Return opens, Escape closes.
- Give every control the sizes, colours and states of the ones in Beonux, on a sheet that the four websites share.
- Name the handbook by its address, docs.beonux.com, and prepare that name in the launch steps.
- List everything that comes from other people, with a reason for each, and hold the number of packages in `make check`.
- Check every link in the Markdown files and between the finished pages in `make check`.
- Show how to check who signed the work, with the public keys in `KEYS.asc`.
- Add the Beonux key to a PC instead of turning Secure Boot off, and answer a security report within 14 days.
- Load less before anyone scrolls: at most 700 KB on every page, held by a check. The film of the opening loads once its window comes into view.
- Hold the format of the Python code in CI, next to its style. A function whose description only repeats its name no longer passes.
- Say plainly what No Security means on a Mac with a T2 chip, and how to undo it. Name the script that copies the Wi-Fi files from macOS.
- Say that Beonux is free and its software is open source, and that the icons, the logo and the name are protected.
- Initial `v0.0.1` release, code name Prodigy.
- Set the spaces and the sizes of titles in the golden ratio, held by a test. The header, the opening and small text keep their places.
- Keep every program within 500 lines and every function within 60, held by a test.
- Say on the release page how often Beonux was downloaded, with the day of the count, once there is a release.
- Say on the homepage that support for Macs with an M1 or M2 chip is coming.
- Take out four files of Lean proofs that were copied from another repository. The one that checks the built pages stays.
- Name the services that song lyrics may come from, once they are turned on.
- Say which music and films the two players open.
- Say on the Mac page that nobody has tried Beonux on a Mac yet, and shorten the USB guide.
- Let the search lead to each section of a guide.
- Put the check of a download right behind the download, in two short questions.
- Mark the visitor’s kind of computer on the homepage, offer three choices instead of four, and answer three questions about computers in one.
- Show the fingerprint of our public key on the release page, and say that there is no version for Macs with an Apple chip today.
- Name the pictures planned for launch day in the picture check, and publish nothing until all are there.
- Describe every picture, keep whole pages in reading modes, and measure the contrast of every gallery text.
- Show pictures of the real desktop everywhere: in the opening, the film, the tour and “Your windows”. No window is drawn any more.
- Say that only Audio Player isn’t out yet, now that Video Player plays films in a test image.
- Call System Settings by one French name, the one that the system shows.
- Open the homepage with “Out of space? Just scroll.”, a summary of Beonux, a laptop with its display, and a one-minute film.
- Rewrite every page in English and French around what a person can do, using only features found in the source.
- Open with a real row of windows that carries on past the screen, in place of the laptop picture.
- Centre the film on the homepage and in the tour, and let text use the width it has.
- Say that Beonux has no web browser of its own, and that its welcome window offers Chrome.
- Answer the homepage questions in place and describe them, and the preview, as structured data.
- Offer the download, with a table that names the version for each processor.
- Serve every image from cloudcdn.pro under a versioned name.
- Keep English and French interface text in catalogues under `i18n/`.
- Lint the Python scripts in CI with a cyclomatic complexity ceiling of 10.
- Open each section with a short name and a tagline, and order the homepage from product to questions.
- Show a breadcrumb on each guide and describe it as structured data.
- Describe the preview as source code, since it has no ratings or price for a software listing.
- Publish modification dates in the sitemap and match the French page language to its alternates.
- Prove voice, reader-mode, discovery and crawler-file rules in the Lean release certificate.
- Open the switching guide with what Beonux does differently, and compare ten Linux desktops on that basis.
- Split the stylesheet by purpose under `styles/` and remove 101 rules no page used.
- Keep every page on the small font files, so no first visit downloads a full font.
- Lock the audit and deploy tools in `tools/`, and move the hosting settings to `wrangler.jsonc`.
- Answer the browser's keep-alive pings and restart it between batches of the layout check.
- Wait for the browser's helper processes to stop before deleting its profile, so the release check no longer fails at random.
- Record the decisions made in `docs/adr/` and the launch checks in `docs/WEBSITE-RUNBOOK.md`.
- Load a wallpaper cut to size on upright phones, 12 to 14 KB in place of 120 to 134 KB.
- Hold text still while Beonux Sans loads, with a system font scaled to the same width.
- Keep and print the speed results when the release check fails.
- Halve the fonts a first visit downloads, and offer phones a smaller opening picture.
- Accept a Lighthouse performance score of 99 in two of three runs. The other speed limits stay.
- Name the hardware table on the USB page for screen readers.
- Draw the x of Beonux Sans in one piece, and correct the typeface page.
- Show the cut x of Beonux Display in large titles, from a font file under 1 KB.
- Redraw the 16 guide diagrams with icons, light and dark versions, captions, legends and terms.
- Wait when the picture server is busy, and ask again. The check of the published pictures took "too many requests" for a missing picture.
- Follow release v0.0.28 of the standards, and check every diagram against it.
- Load the main picture and the styles without waiting for the theme script.
- Lay out the footer in plain columns with one copyright line, 2026 - 2027, on every page.
- Give each statement about another product a source and the day it was read, and stop the build after 90 days.
- Check the live site, its images, certificate and links every day, and open one issue when something is wrong.
- Use the new Periwinkle, `#ACB2FF`, as the accent in the dark theme.
- Remove 92 stray robots, feed and sitemap copies from the page folders.
- Measure the speed of the deployed preview, and record who approved the text.
- Compare the site with Apple, Google, Ubuntu and CachyOS in `docs/SITE-COMPARISON.md`.
- Test every line of the Python scripts, and refuse a new line without a test in CI.
- Keep reading a page after a picture inside skipped content, so the writing check cannot miss the rest.
- Close the sockets of the test server and of a refused browser connection.
- Show the first load on a new machine as a warm-up in the deployed speed check, and judge the next three.
- Say that Beonux is free, has no support period yet and should not be your only computer.
- List which computers, Intel Macs and devices work, and explain how to go back to Windows or macOS.
- Compare Beonux with Omarchy and Zirconium too, and credit niri for the scrolling windows.
- Help people who still use Windows 10 to choose.
- Give journalists the key facts in one table.
- Replace slogans with headings that say what each section holds.
- Say plainly what version 0.0.1 lacks: Steam games, screen sharing, NVIDIA support, a screen reader, a choice of keyboard before the passphrase, and settings in French.
- Add pages on going back to Windows or macOS, on Windows 10 and on scrolling windows.
- Open with “Try Beonux from USB”, and give the download a button.
- Name the shortcuts and the update commands that the image really has.
- Stop the production build until each statement about the image has a link to its evidence.
- Keep French signs such as : and ? on the line of their word. The generator had made their no-break spaces plain.
- Say what Beonux does about ten everyday computer problems, and what it does not solve yet.
- Print every page on A4, in the golden ratio, without menus, buttons or demonstrations. The homepage takes 4 sheets instead of 16.
- Say that Beonux should run on most Intel Macs, and that nobody has tried one yet.
- Name every test after what is true when it passes, and check the names of tests and functions in `make check`.
- Show the page for lost visitors in French below `/fr/`.
- Send the three remaining security headers that the website standard asks for.
- Show the six Beonux wallpapers in the Photos window of the homepage, the window row and the film.
- Name the eleven photographers on the press page, with a link in every footer.
- Keep the moving picture of the opening, the films and the captures whole in every window, from a large display to a small phone. A check measures it.
- Keep every word whole and every button in reach on a 320-pixel phone, and check it on each page.
- Hold the header, title and computers of the opening in the same place on every Beonux site. A check measures it.
- Compare every shortcut on the pages with the keys of the desktop, on each build and on GitHub.
- Say that Beonux should run on Intel Macs and that nobody has tried one yet, that six wallpapers come with it, and that the weather follows the time zone.
- Send readers to beonux-core for downloads and installation issues.
- Name the GPL parts, the window manager and Preview, in the licence row of the press page.
- Tell the news of each version on a page of its own, in English and French, with a link above the title of the homepage.
