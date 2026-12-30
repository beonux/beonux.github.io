"""Build a small site in two languages, and check what search engines and readers are given."""

import json
import re
import shutil
import unittest
from hashlib import sha256
from unittest import mock
from xml.etree import ElementTree as ET

from support import ROOT, folder, load, write

page_rewrites = load("page_rewrites")
evidence = load("website_evidence")
ORIGIN = "https://beonux.com"
DIAGRAM = 'flowchart TB\n    boot["<b>Start</b><br/>Pick the stick"]:::ingress'
FENCED = (
    f'<pre class="highlight language-mermaid">{DIAGRAM.replace("<", "&lt;")}</pre>\n<p>Figure 1. Start.</p>\n'
    "<p><strong>Legend:</strong> blue: where you start; solid line: the order.</p>\n<p><strong>Terms &amp; units:</strong> Stick: a drive.</p>"
)
WIDGET = '<!-- SSG Search Widget --><div id="ssg-search-widget"><script>1</script></div>'
MESSAGES = {language: {"menu": {"home": word}} for language, word in (("en", "Home"), ("fr", "Accueil"))}


def page(route, body, title):
    """Render one page the way the generator does."""
    schema = json.dumps({"@graph": [{"@type": "WebPage", "url": ORIGIN + route, "dateModified": "2026-12-27"}]})
    return (
        f'<html><head><title>{title}</title><meta name="description" content="About {title}">'
        f'<link rel="canonical" href="{ORIGIN}{route}"><link rel="stylesheet" href="/_csp/a.css"><link rel="stylesheet" href="/_csp/b.css">'
        '<meta name="robots" content="index"><meta property="og:description" content="old"><meta property="og:type" content="article">'
        f'<link rel="alternate" hreflang="de" href="/de/"><script type="application/ld+json">{schema}</script></head>'
        f"<body>[[menu.home]]<main>{body}</main>{WIDGET}</body></html>"
    )


class SmallSite(unittest.TestCase):
    """A repository with a home page, a guide, an error page and a typeface page in each language."""

    def setUp(self):
        """Write the sources and the generator's output, and point the script at them."""
        self.root = folder(self)
        self.public = self.root / "public"
        self.script = load("build-discovery")
        for module, name, value in (
            (self.script, "ROOT", self.root),
            (self.script, "PUBLIC", self.public),
            (page_rewrites, "ROOT", self.root),
        ):
            patch = mock.patch.object(module, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        for language, specimen in (("", "specimen.html"), ("fr/", "specimen-fr.html")):
            self.write_pages(language)
            write(self.root / "fonts" / specimen, '<p>Skipped</p><section><a href="sans.woff2">Get</a><a href="/x/">X</a></section>')
        self.write_generated_files()
        digest = sha256(DIAGRAM.encode()).hexdigest()[:16]
        for theme in ("light", "dark"):
            write(self.root / f"images/diagrams/{digest}-{theme}.svg", '<svg width="300.4" height="72">')

    def write_pages(self, language):
        """Write the pages of one language."""
        bodies = {
            "": '<a data-guide-question href="/live-usb/">Is it free?</a><p>Yes.</p>',
            "live-usb": FENCED + "<pre>code</pre>",
            "404": "Gone",
            "typeface": '<nav class="crumbs"><a href="/">Beonux</a><span aria-current="page">Type &amp; x</span></nav>'
            '<div id="type-controls" data-type-specimen></div>',
        }
        for name, body in bodies.items():
            route = f"/{language}{name}" + ("/" if name else "")
            write(self.root / f"content/{language}{name or 'index'}.md", "source")
            write(self.public / route.strip("/") / "index.html", page(route, body, f"Page {language}{name}"))

    def write_generated_files(self):
        """Write the feeds, styles and settings the script reads or replaces."""
        addresses = [ORIGIN + "/404/", ORIGIN + "/live-usb/", ORIGIN + "/fr/404/"]
        write(self.public / "feed.json", json.dumps({"items": [{"url": url} for url in addresses]}))
        write(self.public / "rss.xml", "".join(f"<item><link>{url}</link></item>" for url in addresses))
        write(self.public / "atom.xml", "".join(f"<entry><id>{url}</id></entry>" for url in addresses))
        write(self.public / "manifest.json", '{"name": "Beonux OS"}')
        write(self.public / "_csp/a.css", "#ssg-search-btn{color:red}")
        write(self.public / "_csp/b.css", "body{color:red}")
        for stray in ("news-sitemap.xml", "fr/robots.txt", "live-usb/rss.xml", ".well-known/mcp.json"):
            write(self.public / stray, "stray")
        write(self.root / "CNAME", "beonux.com")
        write(self.root / "assets/security-contact.txt", "Contact: x")
        for name in ("headers", "ignore", "redirects"):
            write(self.root / f"assets/worker-{name}", name)

    def build(self):
        """Run the script with two short catalogues."""
        with mock.patch.object(self.script, "load_messages", return_value=MESSAGES):
            self.script.build()

    def read(self, name):
        """Read a built file."""
        return (self.public / name).read_text()


class TestBuild(SmallSite):
    """Run the whole script once and read what it made."""

    def test_pages_are_finished(self):
        """Words, alternates, social data and styles are in place, and the generator's own dialog is gone."""
        self.build()
        home, guide = self.read("fr/index.html"), self.read("live-usb/index.html")
        self.assertIn("<body>Accueil<main>", home)
        self.assertIn('"@type": "FAQPage"', home)
        self.assertEqual([node["@type"] for node in evidence.structured_data(home)["@graph"]], ["WebPage", "FAQPage"])
        self.assertIn('<meta property="og:locale" content="fr_FR">', home)
        self.assertIn(f'hreflang="x-default" href="{ORIGIN}/live-usb/"', guide)
        self.assertIn('<meta property="og:description" content="About Page live-usb">', guide)
        for gone in ('hreflang="de"', "ssg-search-widget", "/_csp/a.css", 'content="article"'):
            self.assertNotIn(gone, guide)
        self.assertIn('<link rel="stylesheet" href="/_csp/b.css">', guide)
        for language in ("", "fr/"):
            trail = evidence.structured_data(self.read(language + "typeface/index.html"))["@graph"][-1]["itemListElement"]
            self.assertEqual(
                [(item["position"], item["name"], item["item"]) for item in trail],
                [(1, "Beonux", f"{ORIGIN}/{language}"), (2, "Type & x", f"{ORIGIN}/{language}typeface/")],
            )
        self.assertIn('<pre tabindex="0">code', guide)

    def test_diagrams_and_type_specimen_are_drawn(self):
        """Both themes carry their size and words. Font links point at the font folder."""
        self.build()
        guide, typeface = self.read("live-usb/index.html"), self.read("fr/typeface/index.html")
        self.assertEqual(re.findall(r'class="for-(\w+)" src="[^"]+-(\w+)\.svg"', guide), [("light", "light"), ("dark", "dark")])
        self.assertEqual(guide.count('width="300" height="72" alt="Start: Pick the stick"'), 2)
        self.assertIn('<li><span class="swatch ingress" aria-hidden="true"></span>where you start</li>', guide)
        self.assertIn('class="type-specimen"><section><a href="/fonts/sans.woff2">Get</a><a href="/x/">X</a></section></div>', typeface)

    def test_search_files_leave_out_error_pages(self):
        """Sitemaps, feeds and the search index hold real pages only."""
        self.build()
        listed = {
            name: [node.text for node in ET.parse(self.public / f"{name}.xml").findall("{*}url/{*}loc")]
            for name in ("sitemap", "sitemap-en", "sitemap-fr")
        }
        english = [ORIGIN + route for route in ("/", "/live-usb/", "/typeface/")]
        self.assertEqual(sorted(listed["sitemap-en"]), english)
        self.assertEqual(sorted(listed["sitemap"]), sorted(listed["sitemap-en"] + listed["sitemap-fr"]))
        for feed in ("feed.json", "rss.xml", "atom.xml", "llms.txt", "llms-full.txt"):
            with self.subTest(file=feed):
                self.assertNotIn("/404/", self.read(feed))
                self.assertIn("/live-usb/", self.read(feed))
        for name, prefix in (("search-index.json", "/"), ("fr/search-index.json", "/fr/")):
            self.assertEqual(
                sorted(entry["url"] for entry in json.loads(self.read(name))["entries"]),
                [prefix, prefix + "live-usb/", prefix + "typeface/"],
            )
        index = json.loads(self.read("fr/search-index.json"))
        self.assertEqual((len(index["entries"]), index["questions"]), (3, [{"title": "Is it free?", "url": "/live-usb/"}]))
        self.assertIn("noindex", self.read("404/index.html"))
        self.assertRegex(
            self.read("llms.txt"), r"(?s)## English.*\(https://beonux.com/live-usb/\).*## Français.*\(https://beonux.com/fr/live-usb/\)"
        )

    def test_files_for_the_host_are_in_place(self):
        """Stray copies go, and the retired page keeps its content out of search."""
        self.build()
        for stray in ("news-sitemap.xml", "fr/robots.txt", "live-usb/rss.xml", ".well-known/mcp.json"):
            self.assertFalse((self.public / stray).exists(), stray)
        self.assertEqual(
            [self.read(name) for name in ("CNAME", "_headers", ".assetsignore", "_redirects")],
            ["beonux.com", "headers", "ignore", "redirects"],
        )
        for language in ("", "fr/"):
            self.assertEqual(self.read(f"{language}404.html"), self.read(f"{language}404/index.html"))
        self.assertNotEqual(self.read("404.html"), self.read("fr/404.html"))
        self.assertIn("noindex", self.read("fr/pricing/index.html"))
        self.assertEqual(json.loads(self.read("manifest.json"))["short_name"], "Beonux")


class TestRefusals(SmallSite):
    """A mistake stops the build instead of reaching a reader."""

    def change(self, name, old, new):
        """Put a mistake in one rendered page."""
        text = self.read(name)
        self.assertIn(old, text)
        (self.public / name).write_text(text.replace(old, new))

    def test_each_mistake_stops_the_build(self):
        """One mistake at a time, each with its own message."""
        guide = "live-usb/index.html"
        for old, new, message in (
            ("<title>Page live-usb</title>", "<title>Page fr/live-usb</title>", "repeated page title"),
            (f'canonical" href="{ORIGIN}/live-usb/"', 'canonical" href="/x/"', "Incorrect canonical"),
            (f'"url": "{ORIGIN}/live-usb/"', '"url": "/x/"', "Missing structured page URL"),
            ("<strong>Legend:</strong>", "", "lacks its caption, legend or terms"),
            (FENCED, "", "lacks its caption, legend or terms"),
            ("<!-- SSG Search Widget -->", "", "Unrecognised search widget"),
        ):
            with self.subTest(message=message):
                self.setUp()
                self.change(guide, old, new)
                with self.assertRaisesRegex(ValueError, message):
                    self.build()

    def test_missing_files_stop_the_build(self):
        """A page without its translation, and a diagram without its drawing."""
        shutil.rmtree(self.root / "images")
        with self.assertRaisesRegex(ValueError, "render-diagrams.py"):
            self.build()
        (self.public / "fr/live-usb/index.html").unlink()
        with self.assertRaisesRegex(ValueError, "Missing translated page for /live-usb/"):
            self.script.language_alternates("/live-usb/")

    def test_an_empty_sitemap_is_refused(self):
        """An audience without pages is a mistake."""
        with self.assertRaisesRegex(ValueError, "Empty sitemap-fr"):
            self.script.write_sitemap("sitemap-fr", [])


class TestRealSite(unittest.TestCase):
    """The small site is not the only one the script can finish."""

    def test_every_source_page_has_a_route(self):
        """Each Markdown file of the website is found, once."""
        routes = load("build-discovery").site_routes()
        self.assertEqual(len(routes), len(set(routes)))
        self.assertEqual(len(routes), len(list((ROOT / "content").rglob("*.md"))))
        self.assertIn("/fr/", routes)


if __name__ == "__main__":
    unittest.main()
