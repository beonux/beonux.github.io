"""Check that measurements reach Lean unchanged, and that a wrong or missing one stops the release."""

import json
import unittest
from pathlib import Path
from unittest import mock

from support import folder, load, write

evidence = load("website_evidence")
VERIFY = load("verify-website")
ORIGIN = evidence.ORIGIN
ROUTES = ["/", "/fr/"]
VIEW = {
    "viewportWidth": 390,
    "viewportHeight": 844,
    "mainCount": 1,
    "h1Count": 1,
    "bodyFontPx": 17.9,
    "mainTextLen": 400,
    "leadingMillis": 1600,
    "h1Top": 1,
    "h1Bottom": 2,
    "leadTop": 3,
    "leadBottom": 4,
    "frameAligned": True,
    "usesSystemType": True,
    "stableDeviceView": True,
    "h1Visible": True,
    "leadVisible": True,
    "secondaryBeforeMainCopy": False,
    "horizontalOverflow": False,
    "columns": 1,
    "search": {"ok": True},
    "accessibility": {
        theme: {"version": "4", "passed": 9, "violations": [], "incomplete": [], "gallery": []} for theme in ("light", "dark")
    },
}


def page(route, body="<h1>Start</h1><p>Read me.</p>"):
    """Render a page with everything the evidence reads."""
    address, other = ORIGIN + route, ORIGIN + ("/" if route == "/fr/" else "/fr/")
    node = {"@type": "WebPage", "url": address, "datePublished": "2026-12-01", "dateModified": "2026-12-27"}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [{"position": 1, "name": "Beonux", "item": ORIGIN + "/"}]}
    return (
        f'<html lang="en"><head><title>Page &amp; {route}</title><meta name="description" content="About {route}">'
        f'<link rel="canonical" href="{address}"><script type="application/ld+json">{json.dumps({"@graph": [node, crumbs]})}</script></head>'
        f'<body><nav class="crumbs"><a href="{other}">Other</a></nav><main id="main"><article>{body}</article></main></body></html>'
    )


def report(route, **changes):
    """Write a Lighthouse result."""
    address = f"http://localhost:9000{route}"
    audits = {
        "largest-contentful-paint": {"numericValue": 1900.2},
        "cumulative-layout-shift": {"numericValue": 0.021},
        "total-blocking-time": {"numericValue": 0},
        "title": {"score": 0},
        "hidden": {"score": 0},
        "absent": {"score": None},
        "good": {"score": 1},
    }
    seo = {
        "score": 1,
        "auditRefs": [
            {"id": "title", "weight": 1},
            {"id": "hidden", "weight": 0},
            {"id": "absent", "weight": 1},
            {"id": "good", "weight": 1},
        ],
    }
    return {
        "configSettings": {"formFactor": "mobile"},
        "finalDisplayedUrl": address,
        "requestedUrl": address,
        "audits": audits,
        "lighthouseVersion": "13",
        "categories": {
            "performance": {"score": 0.99},
            "accessibility": {"score": 1},
            "best-practices": {"score": 1, "auditRefs": []},
            "seo": seo,
        },
    } | changes


class SmallSite(unittest.TestCase):
    """Two pages, their error page, their feeds and the measurements of each."""

    def setUp(self):
        """Write the site and the sources it was built from."""
        self.root = folder(self)
        self.public = self.root / "public"
        for route in ROUTES:
            write(self.public / route.strip("/") / "index.html", page(route))
            write(self.root / "content" / route.strip("/") / "index.md", "source")
            write(self.public / route.strip("/") / "search-index.json", json.dumps({"entries": [{"url": route}]}))
        for name in ("404.html", "404/index.html"):
            write(self.public / name, "Gone")
            write(self.public / "fr" / name, "Perdu")
        entries = "".join(f"<url><loc>{ORIGIN}{route}</loc><lastmod>2026-12-27</lastmod></url>" for route in ROUTES)
        write(self.public / "sitemap.xml", f"<urlset>{entries}</urlset>")
        write(self.public / "feed.json", json.dumps({"items": [{"url": ORIGIN + "/fr/"}]}))
        write(self.public / "robots.txt", "User-agent: *\n\nAllow: /\n")
        write(self.public / "_redirects", "# moved\n/pricing/ /live-usb/ 301\n\n")
        self.rows = [
            {
                "route": route,
                "reading_ease": 71.26,
                "max_sentence": 12,
                "max_para_sents": 2,
                "opening_words": 3,
                "passive_pct": 0.01,
                "browser": {mode: VIEW for mode in evidence.MODES},
            }
            for route in reversed(ROUTES)
        ]

    def collect(self):
        """Join the measurements of both pages."""
        return evidence.collect_pages(self.public, self.rows, {route: [{"performance": 99}] for route in ROUTES})


class TestPages(SmallSite):
    """Join what the browser, the files and Lighthouse say about a page."""

    def test_facts_are_joined_by_address(self):
        """Scores are rounded against the page, never in its favour."""
        home, french = self.collect()
        self.assertEqual((home["route"], french["route"]), ("/", "/fr/"))
        self.assertEqual(
            home["copy"], {"readingTenths": 712, "sentenceWords": 12, "paragraphSentences": 2, "openingWords": 3, "passiveTenths": 1}
        )
        facts = home["metadata"]
        self.assertEqual(
            (facts["title"], facts["lang"], facts["sitemapCount"], facts["searchCount"], facts["noindex"]), ("Page & /", "en", 1, 1, False)
        )
        self.assertEqual((facts["canonicals"], facts["schemaURLs"], facts["brokenLocalLinks"]), ([ORIGIN + "/"], [ORIGIN + "/"], []))
        self.assertEqual([sample["mode"] for sample in home["access"]], ["mobile-light", "mobile-dark", "desktop-light", "desktop-dark"])
        self.assertEqual([view["fontPx"] for view in home["views"]], [17, 17, 17])
        self.assertEqual(
            (home["discovery"]["inboundPages"], home["discovery"]["visibleTrail"], home["discovery"]["lastmods"]),
            (1, "Other", ["2026-12-27"]),
        )

    def test_hidden_words_and_noindex_are_seen(self):
        """Any one of the three signs makes a view unreadable. Any robots tag can hide the page."""
        for change in ({"h1Visible": False}, {"leadVisible": False}, {"secondaryBeforeMainCopy": True}):
            with self.subTest(change=change):
                self.rows[0]["browser"] = {mode: VIEW | change for mode in evidence.MODES}
                self.assertEqual([[view["visible"] for view in entry["views"]] for entry in self.collect()], [[True] * 3, [False] * 3])
        path = self.public / "index.html"
        path.write_text(path.read_text().replace("</head>", '<meta name="robots" content="NOINDEX, follow"></head>'))
        self.rows[0]["passive_pct"] = 12.5
        self.assertEqual(
            [(entry["metadata"]["noindex"], entry["copy"]["passiveTenths"]) for entry in self.collect()], [(True, 1), (False, 125)]
        )

    def test_a_second_description_is_refused(self):
        """Search engines would choose one of the two."""
        path = self.public / "index.html"
        path.write_text(path.read_text().replace("</head>", '<meta name="description" content="Another"></head>'))
        with self.assertRaisesRegex(ValueError, "/ must have one description"):
            self.collect()

    def test_dangling_links_are_named(self):
        """Missing files and missing headings count. Other sites, mail and good links do not."""
        good = '<a href="/fr/#main">a</a><a href="https://example.com/x">b</a><a href="mailto:x">c</a><a href="#main">d</a>'
        bad = '<a href="/gone/">e</a><a href="/fr/#gone">f</a><img src="/404.html" srcset="/404.html 1x, /no.png 2x">'
        documents = {route: evidence.Document(page(route, good + (bad if route == "/" else ""))) for route in ROUTES}
        self.assertEqual(evidence.broken_links(documents["/"], documents, self.public, "/"), ["/fr/#gone", "/gone/", "/no.png"])
        self.assertEqual(evidence.broken_links(documents["/fr/"], documents, self.public, "/fr/"), [])

    def test_an_address_may_ask_for_a_search(self):
        """Only on a page that has this choice, with a value that the choice offers."""
        form = '<form><select name="kind"><option value="app">Apps</option></select></form>'
        links = '<a href="/#kind=app">a</a><a href="/#kind=toy">b</a><a href="/#size=big">c</a>'
        (self.public / "index.html").write_text(page("/", form + links))
        documents = {"/": evidence.Document(page("/", form + links))}
        self.assertEqual(evidence.broken_links(documents["/"], documents, self.public, "/"), ["/#kind=toy", "/#size=big"])


class TestLighthouse(unittest.TestCase):
    """Read the raw Lighthouse files."""

    def read(self, **changes):
        """Read one report with a change in it."""
        directory = folder(self)
        write(directory / "lhr-1.json", json.dumps(report("/fr/", **changes)))
        return evidence.lighthouse_reports(directory)

    def test_scores_and_timings_are_kept(self):
        """Timings are rounded up. A failed search check counts only when it has weight."""
        self.assertEqual(
            self.read(),
            {
                "/fr/": [
                    {
                        "version": "13",
                        "performance": 99,
                        "accessibility": 100,
                        "bestPractices": 100,
                        "seo": 100,
                        "lcpMs": 1901,
                        "clsMillionths": 21000,
                        "blockingMs": 0,
                        "failedSeoAudits": ["title"],
                        "awaitedPictures": [],
                    }
                ]
            },
        )

    def test_only_a_planned_picture_excuses_a_console_error(self):
        """One other address, one other message or one other fault, and the page has no excuse."""
        name = evidence.PLANNED.read_text().split()[0]
        gone = "Failed to load resource: the server responded with a status of 404 ()"

        def awaited(address, message=gone, fault="errors-in-console"):
            """Read a run with two console errors, of which the first is always a planned picture."""
            items = [
                {"sourceLocation": {"url": url}, "description": text} for url, text in ((evidence.BASE + name, gone), (address, message))
            ]
            sample = report("/fr/")
            sample["audits"] |= {"errors-in-console": {"score": 0, "details": {"items": items}}, "doctype": {"score": 0}}
            sample["categories"]["best-practices"] = {"score": 0.96, "auditRefs": [{"id": fault, "weight": 1}]}
            return self.read(**{key: sample[key] for key in ("audits", "categories")})["/fr/"][0]["awaitedPictures"]

        self.assertEqual(awaited(evidence.BASE + name), [name])
        self.assertEqual(awaited(evidence.BASE + "home/other-0.0.1.webp"), [])
        self.assertEqual(awaited(evidence.BASE + name, "Refused to load"), [])
        self.assertEqual(awaited(evidence.BASE + name, fault="doctype"), [])

    def test_a_run_of_another_page_or_device_is_refused(self):
        """Errors, desktops, other hosts and redirects are not measurements of this page."""
        for change in (
            {"runtimeError": {"code": "NO_FCP"}},
            {"configSettings": {"formFactor": "desktop"}},
            {"finalDisplayedUrl": "https://beonux.com/fr/"},
            {"requestedUrl": "http://localhost:9000/"},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.read(**change)


class TestCertificates(SmallSite):
    """Write the files that Lean checks."""

    def test_page_text_cannot_become_lean_code(self):
        """Text is quoted. Anything but text, numbers, lists and records is refused."""
        self.assertEqual(evidence.lean_literal({"a": ['"x" := é\n', 1, True]}), '{ a := ["\\"x\\" := é\\n", 1, true] }')
        with self.assertRaisesRegex(ValueError, "Unsupported evidence type"):
            evidence.lean_literal(1.5)

    def test_every_page_gets_every_proposition(self):
        """Ten per page, two for the whole site and two for unique titles and descriptions."""
        certificate = self.root / "Certificate.lean"
        evidence.write_certificate(certificate, ROUTES, self.collect(), "abc")
        text = certificate.read_text()
        self.assertEqual((text.count("theorem page0_"), text.count("theorem page1_"), text.count("theorem ")), (10, 10, 24))
        self.assertIn("SHA-256 of the measured website tree: abc", text)
        self.assertNotIn("sorry", text)

    def test_the_routing_certificate_holds_the_real_files(self):
        """Every HTML file, redirect and crawler file is listed."""
        routing = self.root / "Routing.lean"
        evidence.routing_certificate(self.public, ROUTES, routing)
        text = routing.read_text()
        self.assertIn(
            'htmlCovered routes ["/404.html", "/404/index.html", "/fr/404.html", "/fr/404/index.html", "/fr/index.html", "/index.html"]',
            text,
        )
        self.assertIn('[{ source := "/pricing/", target := "/live-usb/", status := 301 }]', text)
        self.assertIn('crawlable ["User-agent: *", "Allow: /"]', text)


class TestInventory(SmallSite):
    """Every HTML file is a page, a redirect or the error page."""

    def setUp(self):
        """Complete the site with its retired addresses, and point the script at it."""
        super().setUp()
        moved = {
            "/pricing/": "/live-usb/",
            "/fr/pricing/": "/fr/live-usb/",
            "/fonts/specimen.html": "/typeface/",
            "/fonts/specimen-fr.html": "/fr/typeface/",
        }
        write(self.public / "_redirects", "".join(f"{old} {new} 301\n" for old, new in moved.items()))
        for route in ("404", "fr/404", "live-usb", "typeface", "fr/live-usb", "fr/typeface"):
            write(self.root / f"content/{route}.md", "source")
        for name in (
            "live-usb/index",
            "typeface/index",
            "fr/live-usb/index",
            "fr/typeface/index",
            "pricing/index",
            "fr/pricing/index",
            "fonts/specimen",
            "fonts/specimen-fr",
        ):
            write(self.public / f"{name}.html", "page")
        for name, value in (("ROOT", self.root), ("PUBLIC", self.public), ("AUDITS", self.root / ".site-audit")):
            patch = mock.patch.object(VERIFY, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def test_a_complete_site_is_accounted_for(self):
        """Pages and retired pages are listed once."""
        self.assertEqual(
            VERIFY.inventory(),
            sorted(
                [
                    "/",
                    "/fr/",
                    "/404/",
                    "/fr/404/",
                    "/live-usb/",
                    "/typeface/",
                    "/fr/live-usb/",
                    "/fr/typeface/",
                    "/pricing/",
                    "/fr/pricing/",
                ]
            ),
        )

    def test_each_gap_stops_the_release(self):
        """A stray file, another error page and a lost redirect."""
        for name, text, message in (
            ("draft/index.html", "x", "Unaccounted HTML in release: .'draft/index.html'"),
            ("404.html", "Other", "The error document 404.html differs"),
            ("fr/404.html", "Other", "The error document fr/404.html differs"),
            ("_redirects", "/pricing/ /live-usb/ 302\n", "Missing permanent redirect"),
        ):
            with self.subTest(file=name):
                self.setUp()
                write(self.public / name, text)
                with self.assertRaisesRegex(ValueError, message):
                    VERIFY.inventory()

    def test_the_digest_covers_names_and_bytes(self):
        """A renamed or changed file is another website."""
        before = VERIFY.public_digest()
        self.assertEqual(before, VERIFY.public_digest())
        (self.public / "404.html").rename(self.public / "405.html")
        renamed = VERIFY.public_digest()
        (self.public / "405.html").write_text("Changed")
        self.assertEqual(len({before, renamed, VERIFY.public_digest()}), 3)


class TestRun(SmallSite):
    """Run the whole release check with pretend tools in place of Chrome, Lighthouse and Lean."""

    def run_release(self, tool=None, routes=ROUTES):
        """Answer each program the check starts, and return the folder of evidence and the programs."""
        started = []

        def program(command, cwd, check):
            """Write what each program would leave behind."""
            self.assertTrue(check)
            started.append(Path(command[0]).name)
            if "--evidence" in command:
                write(command[command.index("--evidence") + 1], json.dumps(self.rows))
            elif command[0] == "lighthouse":
                route = command[1].partition("localhost")[2].lstrip(":0123456789")
                if route in routes:
                    place = next(word for word in command if word.startswith("--output-path="))
                    write(Path(place.partition("=")[2]), json.dumps(report(route)))
            elif tool:
                tool()

        audits = self.root / ".site-audit"
        with (
            mock.patch.multiple(VERIFY, ROOT=self.root, PUBLIC=self.public, AUDITS=audits, inventory=lambda: ROUTES),
            mock.patch.object(VERIFY.shutil, "which", return_value="lighthouse"),
            mock.patch("builtins.print"),
            mock.patch.object(VERIFY.subprocess, "check_output", return_value="/axe.js\n"),
            mock.patch.object(VERIFY.subprocess, "run", program),
        ):
            VERIFY.run()
        return next(audits.iterdir()), started

    def test_a_good_release_keeps_its_evidence(self):
        """Both certificates go to Lean, and the result names the measured tree."""
        directory, started = self.run_release()
        self.assertEqual(started[1:], ["lighthouse"] * 6 + ["lake", "lake"])
        result = json.loads((directory / "result.json").read_text())
        self.assertEqual((result["routes"], result["browser_layouts"], result["axe_runs"], result["lighthouse_runs"]), (2, 6, 8, 6))
        self.assertEqual((directory / "public.sha256").read_text().strip(), result["public_sha256"])

    def test_a_site_that_changes_during_the_check_is_refused(self):
        """The certificate would describe other files."""
        with self.assertRaisesRegex(ValueError, "changed during verification"):
            self.run_release(tool=lambda: write(self.public / "index.html", "changed"))

    def test_a_page_without_a_speed_run_is_refused(self):
        """Lighthouse must cover each page."""
        with self.assertRaisesRegex(ValueError, "Lighthouse coverage"):
            self.run_release(routes=["/"])

    def test_missing_tools_are_named(self):
        """The script says how to get them."""
        with mock.patch.object(VERIFY.shutil, "which", return_value=None), self.assertRaisesRegex(SystemExit, "make verify-website"):
            VERIFY.run()


if __name__ == "__main__":
    unittest.main()
