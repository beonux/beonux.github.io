"""Record the outline, voice, reader-mode and search facts of each built page for Lean."""

import json
import re
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

VOID = frozenset({"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"})
HEADINGS = ("h1", "h2", "h3", "h4", "h5", "h6")
# Blocks whose heading carries a tagline.
STORY = frozenset({"guide-row", "tour-chapter", "study-copy", "start-guide"})
# Firefox Reader View keeps a block with these class words at a higher share of links.
READER_POSITIVE = re.compile(r"article|body|content|entry|main|page|post|text|blog|story", re.IGNORECASE)


class Node:
    """One element, its attributes and its children in document order."""

    def __init__(self, tag, attributes, parent=None):
        self.tag = tag
        self.attributes = attributes
        self.parent = parent
        self.children = []

    def walk(self):
        """Yield every descendant element."""
        for child in self.children:
            if isinstance(child, Node):
                yield child
                yield from child.walk()

    def find(self, *tags):
        """List the descendants with one of these tags."""
        return [node for node in self.walk() if node.tag in tags]

    def classes(self):
        """List the class names."""
        return (self.attributes.get("class") or "").split()

    def text(self):
        """Join the text a reader sees, without collapsing neighbouring blocks."""
        parts = [child.text() if isinstance(child, Node) else child for child in self.children]
        return re.sub(r"\s+", " ", " ".join(parts)).strip()

    def ancestors(self):
        """Yield each enclosing element."""
        node = self.parent
        while node:
            yield node
            node = node.parent


class Tree(HTMLParser):
    """Build the element tree of well-formed generated HTML."""

    def __init__(self, html):
        super().__init__()
        self.root = self.current = Node("", {})
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        """Attach an element to the open one."""
        node = Node(tag, dict(attrs), self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_endtag(self, tag):
        """Close the nearest matching element."""
        node = self.current
        while node.parent and node.tag != tag:
            node = node.parent
        if node.parent:
            self.current = node.parent

    def handle_data(self, data):
        """Keep the text in order."""
        self.current.children.append(data)


def words(text):
    """Count words, ignoring punctuation set apart by French spacing."""
    return len(re.findall(r"\w+(?:[-'’.]\w+)*", text))


def link_share(block):
    """Return the percentage of a block's text that is linked, as Reader View weighs it."""
    total = len(block.text())
    linked = sum(len(a.text()) * (30 if (a.attributes.get("href") or "").startswith("#") else 100) for a in block.find("a"))
    return linked // total if total else 0


def reader_facts(main):
    """Find what a reader mode would drop: text outside the article, hidden prose and link-heavy blocks."""
    articles = main.find("article")
    article = articles[0]
    prose = [p for p in article.find("p") if words(p.text())]
    dense = []
    for block in article.find("div", "ul"):
        inside_nav = any(node.tag in ("nav", "details") for node in block.ancestors())
        limit = 50 if READER_POSITIVE.search(block.attributes.get("class") or "") else 20
        if not inside_nav and any(words(p.text()) >= 8 for p in block.find("p", "li")) and link_share(block) > limit:
            dense.append((block.attributes.get("class") or block.tag) + f" {link_share(block)}%")
    hidden = [
        p.text()[:60]
        for p in prose
        if any("hidden" in n.attributes or n.attributes.get("aria-hidden") == "true" for n in (p, *p.ancestors()))
    ]
    return {
        "articles": len(articles),
        "paragraphs": len(prose),
        "articleWords": words(article.text()),
        "outsideWords": words(main.text()) - words(article.text()),
        "linkHeavy": dense,
        "hiddenProse": hidden,
    }


def story_sections(main):
    """Pair each section name with the tagline printed below it."""
    sections = []
    for block in main.walk():
        headings = [child for child in block.children if isinstance(child, Node) and child.tag == "h2"]
        if not STORY.intersection(block.classes()) or not headings:
            continue
        tagline = next((p.text() for p in block.find("p") if "tagline" in p.classes()), "")
        sections.append(
            {
                "name": headings[0].text(),
                "nameWords": words(headings[0].text()),
                "tagline": tagline,
                "taglineWords": words(tagline),
                "beats": len(re.findall(r"[.!?](?:\s|$)", tagline)),
            }
        )
    return sections


def contents(root, key):
    """List the values of one meta tag."""
    return [
        node.attributes.get("content") or ""
        for node in root.find("meta")
        if key in (node.attributes.get("name"), node.attributes.get("property"))
    ]


def unnamed_links(root):
    """List links with neither text, a label nor a described image."""
    return [
        a.attributes.get("href") or ""
        for a in root.find("a")
        if not (a.text() or a.attributes.get("aria-label") or any(i.attributes.get("alt") for i in a.find("img")))
    ]


def page_links(root, address):
    """Resolve the anchors of a page to absolute addresses without fragments."""
    return {urljoin(address, a.attributes.get("href") or "").split("#")[0].split("?")[0] for a in root.find("a")}


def search_facts(root, schema, lastmods):
    """Collect what search engines and link previews read."""
    graph = schema["@graph"]
    webpage = next(node for node in graph if node["@type"] == "WebPage")
    crumbs = next((node["itemListElement"] for node in graph if node["@type"] == "BreadcrumbList"), [])
    trail = root.find("nav")
    visible = next((nav.text() for nav in trail if "crumbs" in nav.classes()), "")
    addresses = [node.attributes.get("href") or "" for node in root.find("a", "link")]
    return {
        "ogTypes": contents(root, "og:type"),
        "ogImages": contents(root, "og:image"),
        "ogSites": contents(root, "og:site_name"),
        "ogLocales": contents(root, "og:locale") + contents(root, "og:locale:alternate"),
        "titlesAgree": contents(root, "og:title") == contents(root, "twitter:title") == [root.find("title")[0].text()],
        "descriptionsAgree": contents(root, "og:description") == contents(root, "twitter:description") == contents(root, "description"),
        "published": webpage["datePublished"],
        "modified": webpage["dateModified"],
        "lastmods": lastmods,
        "schemaTypes": [node["@type"] for node in graph],
        "crumbs": [{"position": item["position"], "name": item["name"], "url": item["item"]} for item in crumbs],
        "visibleTrail": visible,
        "headingLevels": [int(node.tag[1]) for node in root.find("main")[0].find(*HEADINGS)],
        "imagesWithoutAlt": [i.attributes.get("src") or "" for i in root.find("img") if not i.attributes.get("alt")],
        "unnamedLinks": unnamed_links(root),
        "insecureLinks": [url for url in addresses if urlsplit(url).scheme == "http"],
    }


def page_contract(html, address, schema, lastmods):
    """Measure one page. Links to it are added once every page is read."""
    root = Tree(html).root
    main = root.find("main")[0]
    return {
        "links": page_links(root, address),
        "discovery": search_facts(root, schema, lastmods),
        "reader": reader_facts(main),
        "sections": story_sections(main),
    }


def inbound_counts(contracts):
    """Count the other pages that link to each address."""
    return {address: sum(address in other["links"] for source, other in contracts.items() if source != address) for address in contracts}


def site_files(public, sitemap):
    """Record the crawler files that Search Console, Bing and Ahrefs read."""
    feed = json.loads((public / "feed.json").read_text())
    robots = [line.strip() for line in (public / "robots.txt").read_text().splitlines() if line.strip()]
    return {"robots": robots, "sitemap": sorted(sitemap), "feed": sorted(item["url"] for item in feed["items"])}
