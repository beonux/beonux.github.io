"""Translate real page, browser and Lighthouse observations into inputs to Lean."""

import json
import math
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree as ET

from cdn_assets import BASE, PLANNED
from check_page_links import fits
from page_contract import inbound_counts, page_contract, site_files

ORIGIN = "https://beonux.com"
MODES = ("mobile", "mobile_nojs", "desktop")


class Document(HTMLParser):
    """Collect link targets and document metadata from rendered HTML."""

    def __init__(self, html):
        super().__init__()
        self.meta = defaultdict(list)
        self.links = defaultdict(list)
        self.destinations = []
        self.ids = set()
        self.title = ""
        self.lang = ""
        self._title = False
        self.feed(html)

    def handle_starttag(self, tag, attributes):
        """Read browser addresses directly from tag attributes."""
        a = dict(attributes)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a["lang"]
        if tag == "title":
            self._title = True
        if tag == "meta":
            self.meta[a.get("name", a.get("property", ""))].append(a.get("content", ""))
        if tag == "link":
            self.links[(a.get("rel"), a.get("hreflang"))].append(a.get("href", ""))
        for key in ("href", "src", "poster", "action"):
            if a.get(key):
                self.destinations.append(a[key])
        if "srcset" in a:
            self.destinations.extend(part.strip().split()[0] for part in a["srcset"].split(","))

    def handle_endtag(self, tag):
        """Finish the title before body text is encountered."""
        if tag == "title":
            self._title = False

    def handle_data(self, data):
        """Preserve the title as the browser decodes it."""
        if self._title:
            self.title += data


def has_place(page, target, fragment):
    """Whether a page has the place an address names, or the search it asks for."""
    return unquote(fragment) in page.ids or ("=" in fragment and fits(target, fragment))


def broken_links(doc, pages, public, route):
    """Identify dangling local files and missing fragment identifiers."""
    broken = []
    for value in doc.destinations:
        url = urlsplit(urljoin(ORIGIN + route, value))
        if url.netloc != "beonux.com" or url.scheme not in ("https", "http"):
            continue
        path = unquote(url.path)
        target = public / path.lstrip("/")
        if target.is_dir():
            target = target / "index.html"
        if not target.is_file() or (url.fragment and path in pages and not has_place(pages[path], target, url.fragment)):
            broken.append(value)
    return sorted(set(broken))


def structured_data(html):
    """Read the JSON-LD block of a page."""
    return json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.DOTALL)[1])


def sitemap_dates(public):
    """Map each sitemap address to its modification dates."""
    return {
        entry.findtext("{*}loc"): [node.text for node in entry.findall("{*}lastmod")]
        for entry in ET.parse(public / "sitemap.xml").findall("{*}url")
    }


def page_contracts(public, raw):
    """Measure the structure and search facts of every page, then count the links between them."""
    dates = sitemap_dates(public)
    contracts = {
        ORIGIN + route: page_contract(html, ORIGIN + route, structured_data(html), dates.get(ORIGIN + route, []))
        for route, html in raw.items()
    }
    for address, count in inbound_counts(contracts).items():
        contracts[address]["discovery"]["inboundPages"] = count
        del contracts[address]["links"]
    return contracts


def view_of(obs):
    """What one browser saw of a page."""
    return {
        "width": obs["viewportWidth"],
        "height": obs["viewportHeight"],
        "mains": obs["mainCount"],
        "headings": obs["h1Count"],
        "fontPx": math.floor(obs["bodyFontPx"]),
        "characters": obs["mainTextLen"],
        "leadingMillis": obs["leadingMillis"],
        "headingTop": obs["h1Top"],
        "headingBottom": obs["h1Bottom"],
        "leadTop": obs["leadTop"],
        "leadBottom": obs["leadBottom"],
        "aligned": obs["frameAligned"],
        "branded": obs["usesSystemType"],
        "stable": obs["stableDeviceView"],
        "visible": obs["h1Visible"] and obs["leadVisible"] and not obs["secondaryBeforeMainCopy"],
        "overflow": obs["horizontalOverflow"],
        "guideColumns": obs["columns"],
    }


def access_of(mode, obs):
    """What the accessibility check says of one view, in each theme."""
    keys = ("version", "passed", "violations", "incomplete", "gallery")
    themes = obs["accessibility"]
    return [{"mode": f"{mode}-{theme}", **{key: themes[theme][key] for key in keys}} for theme in ("light", "dark")]


def collect_pages(public, rows, reports):
    """Join independent observations by the exact URL path."""
    raw = {r["route"]: (public / r["route"].strip("/") / "index.html").read_text() for r in rows}
    docs = {path: Document(html) for path, html in raw.items()}
    sitemap = Counter(e.text for e in ET.parse(public / "sitemap.xml").findall("{*}url/{*}loc"))
    search = Counter(
        item["url"] for prefix in ("", "fr") for item in json.loads((public / prefix / "search-index.json").read_text())["entries"]
    )
    contracts = page_contracts(public, raw)
    pages = []
    for row in sorted(rows, key=lambda r: r["route"]):
        route = row["route"]
        doc = docs[route]
        schema = structured_data(raw[route])
        metadata = {
            "title": doc.title,
            "description": doc.meta["description"][0],
            "lang": doc.lang,
            "canonicals": doc.links["canonical", None],
            "socialURLs": doc.meta["og:url"],
            "englishAlternates": doc.links["alternate", "en-GB"],
            "frenchAlternates": doc.links["alternate", "fr"],
            "defaultAlternates": doc.links["alternate", "x-default"],
            "schemaURLs": [node["url"] for node in schema["@graph"] if node.get("@type") == "WebPage"],
            "sitemapCount": sitemap[ORIGIN + route],
            "searchCount": search[route],
            "noindex": any("noindex" in value.lower() for value in doc.meta["robots"]),
            "brokenLocalLinks": broken_links(doc, docs, public, route),
        }
        if len(doc.meta["description"]) != 1:
            raise ValueError(f"{route} must have one description")
        copy = {
            "readingTenths": math.floor(row["reading_ease"] * 10),
            "sentenceWords": row["max_sentence"],
            "paragraphSentences": row["max_para_sents"],
            "openingWords": row["opening_words"],
            "passiveTenths": math.ceil(row["passive_pct"] * 10),
        }
        views = [view_of(row["browser"][mode]) for mode in MODES]
        access = [found for mode in MODES if mode != "mobile_nojs" for found in access_of(mode, row["browser"][mode])]
        pages.append(
            {
                "route": route,
                **contracts[ORIGIN + route],
                "search": row["browser"]["mobile"]["search"],
                "copy": copy,
                "metadata": metadata,
                "views": views,
                "access": access,
                "runs": reports[route],
            }
        )
    return pages


def awaited_pictures(report):
    """Name the planned pictures whose absence is all that this run holds against the page, or nothing."""
    audits = report["audits"]
    failed = [
        ref["id"]
        for ref in report["categories"]["best-practices"]["auditRefs"]
        if ref["weight"] > 0 and audits[ref["id"]]["score"] not in (None, 1)
    ]
    if failed != ["errors-in-console"]:
        return []
    planned = {BASE + name for name in PLANNED.read_text().split()}
    errors = [
        (item.get("sourceLocation", {}).get("url", ""), item.get("description", ""))
        for item in audits["errors-in-console"]["details"]["items"]
    ]
    if any(url not in planned or "status of 404" not in message for url, message in errors):
        return []
    return sorted({url.removeprefix(BASE) for url, _ in errors})


def lighthouse_reports(directory):
    """Keep raw scores and timings from each successful mobile navigation."""
    by_route = defaultdict(list)
    for file in sorted(directory.glob("lhr-*.json")):
        report = json.loads(file.read_text())
        config = report["configSettings"]
        url = urlsplit(report["finalDisplayedUrl"])
        if report.get("runtimeError") or config["formFactor"] != "mobile" or url.hostname != "localhost":
            raise ValueError(f"Invalid mobile navigation in {file}")
        cats, audits = report["categories"], report["audits"]
        if report["requestedUrl"] != report["finalDisplayedUrl"]:
            raise ValueError(f"Unexpected redirect in {file}")
        failed = sorted(ref["id"] for ref in cats["seo"]["auditRefs"] if ref["weight"] > 0 and audits[ref["id"]]["score"] not in (None, 1))
        by_route[url.path].append(
            {
                "version": report["lighthouseVersion"],
                "performance": round(cats["performance"]["score"] * 100),
                "accessibility": round(cats["accessibility"]["score"] * 100),
                "bestPractices": round(cats["best-practices"]["score"] * 100),
                "seo": round(cats["seo"]["score"] * 100),
                "lcpMs": math.ceil(audits["largest-contentful-paint"]["numericValue"]),
                "clsMillionths": math.ceil(audits["cumulative-layout-shift"]["numericValue"] * 1000000),
                "blockingMs": math.ceil(audits["total-blocking-time"]["numericValue"]),
                "failedSeoAudits": failed,
                "awaitedPictures": awaited_pictures(report),
            }
        )
    return by_route


def lean_literal(value):
    """Serialize fixed-schema data as Lean literals without executable source from pages."""
    if isinstance(value, dict):
        return "{ " + ", ".join(k + " := " + lean_literal(v) for k, v in value.items()) + " }"
    if isinstance(value, list):
        return "[" + ", ".join(map(lean_literal, value)) + "]"
    if isinstance(value, (str, int, bool)):
        return json.dumps(value, ensure_ascii=False)
    raise ValueError(f"Unsupported evidence type {type(value)}")


def write_certificate(destination, expected, pages, digest):
    """Emit propositions about each category plus whole-site coverage for kernel checking."""
    lines = [
        "import BeonuxSiteProofs.Website",
        "open BeonuxSiteProofs.Website",
        "set_option maxRecDepth 100000",
        "set_option maxHeartbeats 8000000",
        f"-- SHA-256 of the measured website tree: {digest}",
    ]
    names = []
    for index, page in enumerate(pages):
        name = f"page{index}"
        names.append(name)
        lines += [f"-- {page['route']}", f"def {name} : Page := {lean_literal(page)}"]
        for category, prop in (
            ("content", f"{name}.copy.clear"),
            ("voice", f"voiceOK {name}.route {name}.sections"),
            ("reader", f"{name}.reader.complete {name}.route"),
            ("discovery", f"{name}.discovery.valid {name}.route"),
            ("seo", f"{name}.metadata.valid {name}.route"),
            ("search", f"{name}.search.usable {name}.route"),
            ("layout", f"{name}.layoutOK"),
            ("balance", f"{name}.views.all View.balanced"),
            ("accessibility", f"{name}.accessOK"),
            ("performance", f"{name}.speedOK"),
        ):
            lines.append(f"theorem {name}_{category} : {prop} = true := by decide +kernel")
    lines += [
        f"def pages : List Page := [{', '.join(names)}]",
        f"theorem complete_coverage : exactInventory {lean_literal(expected)} (pages.map (·.route)) = true := by decide +kernel",
        "theorem bilingual_coverage : translated (pages.map (·.route)) = true := by decide +kernel",
        "def publicPages := pages.filter (fun p => discoverable p.route)",
    ]
    for field in ("title", "description"):
        lines.append(
            f"theorem unique_{field} : (publicPages.map (·.metadata.{field})).eraseDups.length = publicPages.length := by decide +kernel"
        )
    destination.write_text("\n".join(lines) + "\n")


def routing_certificate(public, routes, destination):
    """Prove the physical HTML inventory, the permanent redirect table and error document identity."""
    from hashlib import sha256

    files = sorted("/" + file.relative_to(public).as_posix() for file in public.rglob("*.html"))
    redirects = []
    for line in (public / "_redirects").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            source, target, status = line.split()
            redirects.append({"source": source, "target": target, "status": int(status)})
    crawler = site_files(public, sitemap_dates(public))
    served, audited = (
        [sha256((public / name).read_bytes()).hexdigest() for name in names]
        for names in (("404.html", "fr/404.html"), ("404/index.html", "fr/404/index.html"))
    )
    destination.write_text(
        "\n".join(
            [
                "import BeonuxSiteProofs.Website",
                "open BeonuxSiteProofs.Website",
                "set_option maxRecDepth 100000",
                "set_option maxHeartbeats 8000000",
                "def routes : List String := " + lean_literal(routes),
                f"theorem published_html_covered : htmlCovered routes {lean_literal(files)} = true := by decide +kernel",
                f"theorem permanent_redirects : redirectPolicy {lean_literal(redirects)} routes = true := by decide +kernel",
                (
                    f"theorem crawler_files_agree : crawlable {lean_literal(crawler['robots'])} {lean_literal(crawler['sitemap'])} "
                    f"{lean_literal(crawler['feed'])} routes = true := by decide +kernel"
                ),
                f"theorem error_document_digests_match : {lean_literal(served)} = {lean_literal(audited)} := by decide +kernel",
            ]
        )
        + "\n"
    )
