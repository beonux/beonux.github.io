"""Rewrite one rendered page: diagrams, type specimen, search dialog and head metadata."""

import json
import re
from hashlib import sha256
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

from cdn_assets import BASE as IMAGES

ROOT = Path(__file__).resolve().parents[1]
DIAGRAM_GUIDES = {"release", "privacy", "live-usb", "intel-mac", "platform", "solutions", "press", "tour"}


class SearchText(HTMLParser):
    """Index the article text, including adjacent controls as separate words."""

    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        """Keep words that belong to visible page content."""
        self.parts.append(data.strip())


class GuideQuestions(HTMLParser):
    """Read each homepage question, its guide link and the answer printed below it."""

    def __init__(self):
        super().__init__()
        self.links = []
        self.field = None

    def handle_starttag(self, tag, attrs):
        """Open a question at its link and its answer at the next paragraph."""
        attributes = dict(attrs)
        if tag == "a" and "data-guide-question" in attributes:
            self.links.append({"title": "", "url": attributes["href"], "answer": ""})
            self.field = "title"
        elif tag == "p" and self.links and not self.links[-1]["answer"]:
            self.field = "answer"

    def handle_data(self, data):
        """Keep the visible text, including text inside inline elements."""
        if self.field:
            self.links[-1][self.field] += data

    def handle_endtag(self, tag):
        """Close the question or answer."""
        if tag == {"title": "a", "answer": "p"}.get(self.field):
            self.field = None


def guide_questions(html):
    """List the homepage questions, requiring an answer for each."""
    parser = GuideQuestions()
    parser.feed(html)
    for question in parser.links:
        if not question["answer"].strip():
            raise ValueError(f"Unanswered question: {question['title']}")
    return parser.links


def guide_sections(html, route):
    """List the named sections of one guide, so that search leads to the place and not only to the page."""
    return [
        {"title": unescape(re.sub(r"<[^>]+>", "", title)).strip(), "url": f"{route}#{anchor}"}
        for anchor, title in re.findall(r'<section class="guide-row[^"]*" id="([^"]+)">\s*<h2[^>]*>(.*?)</h2>', html, re.DOTALL)
    ]


def add_questions(head, questions, canonical):
    """Describe the visible questions and answers as an FAQPage."""
    if not questions:
        return head
    return extend_graph(
        head,
        {
            "@type": "FAQPage",
            "@id": canonical + "#questions",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": question["title"].strip(),
                    "acceptedAnswer": {"@type": "Answer", "text": question["answer"].strip()},
                }
                for question in questions
            ],
        },
    )


def add_breadcrumbs(head, body, home, canonical):
    """Describe the visible trail from the home page as a BreadcrumbList."""
    trail = re.search(r'<nav class="crumbs"(.*?)<span aria-current="page">(.*?)</span></nav>', body, re.DOTALL)
    if not trail:
        return head
    between = re.findall(r'<a href="([^"]*)">([^<]*)</a>', trail[1])[1:]
    names = (
        (home, "Beonux"),
        *((urljoin(home, unescape(address)), unescape(name)) for address, name in between),
        (canonical, unescape(trail[2])),
    )
    return extend_graph(
        head,
        {
            "@type": "BreadcrumbList",
            "@id": canonical + "#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": position, "name": name, "item": address}
                for position, (address, name) in enumerate(names, 1)
            ],
        },
    )


def extend_graph(head, node):
    """Add one entity to the structured data of a page."""
    block = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', head, re.DOTALL)
    data = json.loads(block[2])
    data["@graph"].append(node)
    text = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return head[: block.start(2)] + text + head[block.end(2) :]


def modified_date(head):
    """Read the date of the last content change from the structured data."""
    return re.search(r'"dateModified": ?"(\d{4}-\d{2}-\d{2})"', head)[1]


DIAGRAM = re.compile(
    r'<pre class="highlight language-mermaid">(.*?)</pre>\s*<p>(Figure \d+\. )(.*?)</p>\s*'
    r"<p><strong>(L[eé]gende? ?:)</strong> (.*?)\.</p>\s*<p><strong>(Term[^<]+:)</strong> (.*?)</p>",
    re.DOTALL,
)
SWATCHES = {
    "blue": "ingress",
    "bleu": "ingress",
    "amber": "control",
    "ambre": "control",
    "green": "security",
    "vert": "security",
    "grey": "storage",
    "gris": "storage",
    "red": "alert",
    "rouge": "alert",
    "solid line": "solid",
    "trait plein": "solid",
    "dotted line": "dotted",
    "trait pointillé": "dotted",
}


def legend(items):
    """Turn "blue: a check; green: …" into a list with a swatch before each entry."""
    entries = [re.split(r"\s?:\s", item, maxsplit=1) for item in items.split("; ")]
    return "".join(
        f'<li><span class="swatch {SWATCHES[name.strip()]}" aria-hidden="true"></span>{meaning}</li>' for name, meaning in entries
    )


def render_diagram(match):
    """Show the drawings of this exact fenced diagram, light and dark, with its caption, legend and terms."""
    source = unescape(re.sub(r"<[^>]+>", "", match[1])).strip()
    drawing = f"images/diagrams/{sha256(source.encode()).hexdigest()[:16]}"
    words = re.findall(r"<b>([^<]+)</b><br/>([^<\"]+)", source) or [(m,) for m in re.findall(r">>\w+: (.+)", source)]
    steps = escape("; ".join(": ".join(step) for step in words), quote=True)
    pictures = ""
    for theme in ("light", "dark"):
        if not (ROOT / f"{drawing}-{theme}.svg").is_file():
            raise ValueError(f"Refresh {drawing} with scripts/render-diagrams.py")
        width, height = re.search(r'width="([\d.]+)" height="([\d.]+)"', (ROOT / f"{drawing}-{theme}.svg").read_text()).groups()
        pictures += (
            f'<img class="for-{theme}" src="{IMAGES}{drawing.removeprefix("images/")}-{theme}.svg" loading="lazy" decoding="async" '
            f'width="{round(float(width))}" height="{round(float(height))}" alt="{steps}">'
        )
    _, number, title, legend_name, items, terms_name, terms = match.groups()
    return (
        f'<figure class="mermaid-figure">{pictures}<figcaption class="mermaid-caption"><p><strong>{number}</strong>{title}</p>'
        f'<p class="legend-name">{legend_name}</p><ul class="mermaid-legend">{legend(items)}</ul>'
        f"<p><strong>{terms_name}</strong> {terms}</p></figcaption></figure>"
    )


def insert_type_specimen(body, french):
    """Share the downloadable specimen controls with the localised desktop guide."""
    name = "specimen-fr.html" if french else "specimen.html"
    source = (ROOT / "fonts" / name).read_text()
    sections = "".join(re.findall(r"<section>.*?</section>", source, re.DOTALL))
    sections = re.sub(r'href="([^/:"]+)"', r'href="/fonts/\1"', sections)
    specimen = '<div id="type-controls" class="type-specimen">' + sections + "</div>"
    return re.sub(r'<div id="type-controls" data-type-specimen(?:="")?></div>', lambda _: specimen, body)


def group_beats(match):
    """Keep each sentence of a tagline together when the line wraps."""
    beats = re.split(r"(?<=[.!?]) (?=\w)", match[2])
    return match[1] + " ".join(f'<span class="beat">{beat}</span>' for beat in beats) + match[3]


def rewrite_body(body, name, route):
    """Draw the diagrams, keep code keyboard-scrollable and use the site's own search dialog."""
    if name == "typeface":
        body = insert_type_specimen(body, route.startswith("/fr/"))
    body = DIAGRAM.sub(render_diagram, body)
    if "language-mermaid" in body or (name in DIAGRAM_GUIDES and 'class="mermaid-figure"' not in body):
        raise ValueError(f"A diagram in {route} is missing, or lacks its caption, legend or terms")
    body = re.sub(r'(<p class="tagline">)([^<]+)(</p>)', group_beats, body)
    # Code samples can scroll horizontally on small displays.
    body = re.sub(r"<pre(?![^>]*tabindex=)(?=[\s>])", '<pre tabindex="0"', body)
    # The pinned SSG injects a second modal after the footer. Use the site's
    # native dialog with the generator's in-header trigger.
    body, removed = re.subn(r'<!-- SSG Search Widget -->\s*<div id="ssg-search-widget">.*?</script>\s*</div>', "", body, flags=re.DOTALL)
    if not removed and 'id="ssg-search-widget"' in body:
        raise ValueError(f"Unrecognised search widget in {route}")
    return body


def drop_widget_styles(head, widget_styles):
    """Remove the stylesheets the generator extracted for its obsolete modal."""
    return re.sub(r'<link rel="stylesheet" href="([^"]+)"[^>]*>', lambda tag: "" if tag[1] in widget_styles else tag[0], head)


def page_metadata(head, canonical, route):
    """Read the title and description, and confirm the page names its own address."""
    title = unescape(re.search(r"<title>(.*?)</title>", head, re.DOTALL)[1])
    description = re.search(r'<meta name="description" content="([^"]+)"', head)[1]
    if f'<link rel="canonical" href="{canonical}"' not in head:
        raise ValueError(f"Incorrect canonical URL for {route}")
    data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.DOTALL)[1])
    if not any(page.get("url") == canonical for page in data["@graph"]):
        raise ValueError(f"Missing structured page URL for {route}")
    return title, description


def rewrite_head(head, description, alternates):
    """Publish one set of language alternates and matching social descriptions."""
    head = re.sub(r'<link rel="alternate" hreflang="[^"]+"[^>]*>', "", head)
    for lang, href in alternates.items():
        head += f'<link rel="alternate" hreflang="{lang}" href="{escape(href, quote=True)}">'
    for key in ('property="og:description"', 'name="twitter:description"'):
        tag = f'<meta {key} content="{description}">'
        head = re.sub(rf'<meta {key} content="[^"]*"[^>]*>', lambda _, tag=tag: tag, head)
    return head


def rewrite_social(head, french):
    """Describe a product page, rather than a news article, in its own language."""
    locales = ("fr_FR", "en_GB") if french else ("en_GB", "fr_FR")
    head = re.sub(r'<meta property="og:(?:type|locale)" content="[^"]*"[^>]*>', "", head)
    return (
        head + '<meta property="og:type" content="website">'
        f'<meta property="og:locale" content="{locales[0]}"><meta property="og:locale:alternate" content="{locales[1]}">'
    )


def hide_from_search(html):
    """Mark an error or retired page noindex."""
    return re.sub(r'<meta name="robots"[^>]*>', '<meta name="robots" content="noindex, follow">', html)


def article_text(body):
    """Extract the words of the main landmark for the search index."""
    words = SearchText()
    words.feed(re.search(r"<main\b[^>]*>(.*?)</main>", body, re.DOTALL)[1])
    return " ".join(filter(None, words.parts))
