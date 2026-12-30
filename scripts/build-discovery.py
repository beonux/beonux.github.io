"""Publish canonical page URLs and translated sitemaps from the rendered site."""

import json
import re
import shutil
import tomllib
from html import unescape
from pathlib import Path
from xml.etree import ElementTree as ET

import page_rewrites as rewrites
from cdn_assets import BASE as IMAGES
from site_messages import fill_messages, load_messages

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
CONFIG = tomllib.loads((ROOT / "ssg.toml").read_text())
ORIGIN = CONFIG["base_url"].rstrip("/")
SITEMAP = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML = "http://www.w3.org/1999/xhtml"
ET.register_namespace("", SITEMAP)
ET.register_namespace("xhtml", XHTML)


def site_routes():
    """List the address of every Markdown page."""
    routes = []
    for source in sorted((ROOT / "content").rglob("*.md")):
        path = source.relative_to(ROOT / "content").with_suffix("")
        if path.name == "index":
            path = path.parent
        routes.append("/" + "/".join(path.parts) + ("/" if path.parts else ""))
    return routes


def page_file(route):
    """Locate the rendered file behind a route."""
    return PUBLIC / route.strip("/") / "index.html"


def language_alternates(route):
    """Pair a page with its translation, failing if either is missing."""
    english = route.removeprefix("/fr") if route.startswith("/fr/") else route
    for translated in (english, "/fr" + english):
        if not page_file(translated).is_file():
            raise ValueError(f"Missing translated page for {route}: {ORIGIN}{translated}")
    return {"en-GB": ORIGIN + english, "fr": ORIGIN + "/fr" + english, "x-default": ORIGIN + english}


def obsolete_widget_styles():
    """Find the search modal CSS that the generator extracts into its own CSP stylesheets."""
    return {"/_csp/" + css.name for css in (PUBLIC / "_csp").glob("*.css") if css.read_text().lstrip().startswith("#ssg-search-btn{")}


def rewrite_page(route, messages, widget_styles):
    """Finish one rendered page and return its search entry."""
    target = page_file(route)
    name = Path(route).name
    language = "fr" if route.startswith("/fr/") else "en"
    html = fill_messages(target.read_text(), messages[language])
    head, body = html.split("</head>", 1)
    body = rewrites.rewrite_body(body, name, route)
    head = rewrites.drop_widget_styles(head, widget_styles)
    title, description = rewrites.page_metadata(head, ORIGIN + route, route)
    alternates = language_alternates(route)
    head = rewrites.rewrite_head(head, description, alternates)
    head = rewrites.add_questions(head, rewrites.guide_questions(body), ORIGIN + route)
    head = rewrites.rewrite_social(head, language == "fr")
    head = rewrites.add_breadcrumbs(head, body, ORIGIN + ("/fr/" if language == "fr" else "/"), ORIGIN + route)
    if name == "404":
        head = rewrites.hide_from_search(head)
    target.write_text(head + "</head>" + body)
    return {
        "title": title,
        "description": unescape(description),
        "url": route,
        "language": language,
        "listed": name != "404",
        "content": rewrites.article_text(body),
        "sections": rewrites.guide_sections(body, route),
        "modified": rewrites.modified_date(head),
        "alternates": alternates,
    }


def require_unique_metadata(pages):
    """Reject a missing title or one shared between pages."""
    for field in ("title", "description"):
        values = [page[field].strip() for page in pages]
        if not all(values) or len(set(values)) != len(values):
            raise ValueError(f"Missing or repeated page {field}")


def write_sitemap(name, pages):
    """List the public pages of one audience with their translations."""
    if not pages:
        raise ValueError(f"Empty {name}")
    tree = ET.Element(f"{{{SITEMAP}}}urlset")
    for page in pages:
        entry = ET.SubElement(tree, f"{{{SITEMAP}}}url")
        ET.SubElement(entry, f"{{{SITEMAP}}}loc").text = ORIGIN + page["url"]
        ET.SubElement(entry, f"{{{SITEMAP}}}lastmod").text = page["modified"]
        for lang, url in page["alternates"].items():
            ET.SubElement(entry, f"{{{XHTML}}}link", rel="alternate", hreflang=lang, href=url)
    ET.indent(tree)
    ET.ElementTree(tree).write(PUBLIC / f"{name}.xml", encoding="utf-8", xml_declaration=True)


def write_search_index(directory, pages):
    """Publish the articles, homepage questions and guide sections one language can search."""
    questions = [
        {"title": question["title"], "url": question["url"]}
        for question in rewrites.guide_questions((directory / "index.html").read_text())
    ]
    questions += [section for page in pages for section in page["sections"]]
    entries = [{key: page[key] for key in ("title", "description", "url", "content")} for page in pages]
    (directory / "search-index.json").write_text(json.dumps({"entries": entries, "questions": questions}, ensure_ascii=False))


def write_llms_files(by_language):
    """Publish the page outline and the full text for language models."""
    outline = ["# Beonux OS", "", "Official guides for the Beonux Linux desktop."]
    for language, pages in by_language.items():
        outline.extend(["", "## " + ("Français" if language == "fr" else "English"), ""])
        outline.extend(f"- [{page['title']}]({ORIGIN}{page['url']}) — {page['description']}" for page in pages)
    (PUBLIC / "llms.txt").write_text("\n".join(outline) + "\n")
    full_text = [f"# {page['title']}\n\n{ORIGIN}{page['url']}\n\n{page['content']}" for pages in by_language.values() for page in pages]
    (PUBLIC / "llms-full.txt").write_text("\n\n".join(full_text) + "\n")


def filter_feeds():
    """Exclude error pages from syndication while retaining the generator's feed metadata."""
    errors = {ORIGIN + "/404/", ORIGIN + "/fr/404/"}
    feed = PUBLIC / "feed.json"
    data = json.loads(feed.read_text())
    data["items"] = [item for item in data["items"] if item["url"] not in errors]
    feed.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    for filename, tag in (("rss.xml", "item"), ("atom.xml", "entry")):
        path = PUBLIC / filename

        def keep(match, tag=tag):
            """Match the entry address rather than links in a guide's body."""
            item = ET.fromstring(match[0])
            url = item.findtext("link") if tag == "item" else item.findtext("id")
            return "" if url in errors else match[0]

        path.write_text(re.sub(rf"<{tag}>.*?</{tag}>", keep, path.read_text(), flags=re.DOTALL))


def write_manifest():
    """Complete the generated web app manifest."""
    manifest_path = PUBLIC / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest.update(
        short_name="Beonux",
        start_url="/",
        orientation="any",
        background_color="#F2ECE3",
        theme_color="#0D0D18",
        icons=[{"src": IMAGES + "beonux-org-avatar-0.0.1.png", "sizes": "512x512", "type": "image/png"}],
    )
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")


def write_retired_pages():
    """Serve the former preview address with its new canonical and working section anchors."""
    for prefix in ("/", "/fr/"):
        legacy = page_file(prefix + "pricing/")
        legacy.parent.mkdir(exist_ok=True)
        legacy.write_text(rewrites.hide_from_search(page_file(prefix + "live-usb/").read_text()))


def drop_folder_copies():
    """Keep one robots file, feed and sitemap at the root. The generator adds empty copies to every folder."""
    for name in ("robots.txt", "rss.xml", "sitemap.xml", "news-sitemap.xml"):
        for copy in PUBLIC.glob(f"**/{name}"):
            if copy.parent != PUBLIC:
                copy.unlink()


def copy_static_files():
    """Place the domain, contact and Worker configuration files, and drop unused discovery files."""
    shutil.copyfile(ROOT / "CNAME", PUBLIC / "CNAME")
    (PUBLIC / ".well-known").mkdir(exist_ok=True)
    for name in ("security.txt", ".well-known/security.txt"):
        shutil.copyfile(ROOT / "assets/security-contact.txt", PUBLIC / name)
    for name in ("news-sitemap.xml", ".well-known/ai-plugin.json", ".well-known/mcp.json"):
        (PUBLIC / name).unlink(missing_ok=True)
    drop_folder_copies()
    # The host shows the nearest 404.html above an unknown address, so each language has its own.
    for language in ("", "fr/"):
        shutil.copyfile(PUBLIC / f"{language}404/index.html", PUBLIC / f"{language}404.html")
    for source, target in (("headers", "_headers"), ("ignore", ".assetsignore"), ("redirects", "_redirects")):
        shutil.copyfile(ROOT / "assets" / f"worker-{source}", PUBLIC / target)


def build():
    """Align search metadata and publish one canonical sitemap per audience."""
    messages = load_messages()
    widget_styles = obsolete_widget_styles()
    pages = [rewrite_page(route, messages, widget_styles) for route in site_routes()]
    require_unique_metadata(pages)
    listed = [page for page in pages if page["listed"]]
    by_language = {language: [page for page in listed if page["language"] == language] for language in ("en", "fr")}
    write_sitemap("sitemap", listed)
    for language, entries in by_language.items():
        write_sitemap(f"sitemap-{language}", entries)
        write_search_index(PUBLIC / ("fr" if language == "fr" else ""), entries)
    write_llms_files(by_language)
    filter_feeds()
    write_manifest()
    write_retired_pages()
    copy_static_files()


if __name__ == "__main__":
    build()
