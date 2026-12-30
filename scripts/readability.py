"""Score English and French reading ease and extract page prose for the layout check."""

from __future__ import annotations

import re
from html.parser import HTMLParser

from page_contract import VOID

EN_VOWELS = "aeiouy"
FR_VOWELS = "aeiouyàâäéèêëîïôöùûüœæ"

EN_PASSIVE_RE = re.compile(
    r"\b(?:am|is|are|was|were|be|been|being)\s+(?:[a-z]+ly\s+)?(?:[a-z]{3,}(?:ed|en)|built|made|kept|set|put|run|sent|done|seen|shown|written|given|taken|found|stored|used|served|loaded|mounted|verified|installed|configured)\b",
    re.IGNORECASE,
)
FR_PASSIVE_RE = re.compile(
    r"\b(?:est|sont|était|étaient|sera|seront|soit|soient|été)\s+(?:[a-zàâäéèêëîïôöùûüœæç]{3,}(?:é|ée|és|ées|it|ite|its|ites|is|ise|ises|u|ue|us|ues))\b",
    re.IGNORECASE,
)


def count_syllables_en(word: str) -> int:
    """The syllables of an English word, counted by its groups of vowels."""
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    groups = re.findall(r"[aeiouy]{1,2}", w)
    return max(1, len(groups))


def count_syllables_fr(word: str) -> int:
    """The syllables of a French word, without the endings that nobody hears."""
    w = re.sub(r"[^a-zàâäéèêëîïôöùûüœæ]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    # Mute trailing -e / -es / -ent (rough French orthographic rule)
    if len(w) > 4 and w.endswith("ent"):
        w = w[:-3]
    elif len(w) > 3 and w.endswith("es"):
        w = w[:-2]
    elif len(w) > 2 and w.endswith("e"):
        w = w[:-1]
    groups = re.findall(f"[{FR_VOWELS}]+", w)
    return max(1, len(groups))


def split_sentences(text: str) -> list[str]:
    """The sentences of a text. A point inside a number or a name ends none."""
    clean = re.sub(r"\s+", " ", text).strip()
    if not clean:
        return []
    # Protect common decimals/versions like 0.0.1 or 3.0 or 127.0.0.1
    protected = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", clean)
    protected = re.sub(r"([a-z])\.([a-z])", r"\1<DOT>\2", protected, flags=re.IGNORECASE)
    parts = re.split(r"(?<=[.!?])\s+", protected)
    out = []
    for p in parts:
        s = p.replace("<DOT>", ".").strip()
        if re.search(r"[A-Za-zÀ-ÿ0-9]", s):
            out.append(s)
    return out


def extract_words(text: str) -> list[str]:
    # Strip inline code-like tokens with slashes/dots only when scoring prose words
    """The words of a sentence."""
    return re.findall(r"[A-Za-zÀ-ÿ0-9]+(?:[-'’][A-Za-zÀ-ÿ0-9]+)*", text)


def reading_ease(sentences: list[str], lang: str) -> tuple[float, float, int, float]:
    """The reading ease, the middle and the longest length of a sentence, and the share of passive ones."""
    words: list[str] = []
    max_len = 0
    passive_sents = 0
    passive_re = FR_PASSIVE_RE if lang == "fr" else EN_PASSIVE_RE

    for s in sentences:
        ws = extract_words(s)
        if not ws:
            continue
        words.extend(ws)
        max_len = max(max_len, len(ws))
        if passive_re.search(s):
            passive_sents += 1

    if not sentences or not words:
        return 100.0, 0.0, 0, 0.0

    asl = len(words) / len(sentences)
    syll_fn = count_syllables_fr if lang == "fr" else count_syllables_en
    total_syll = sum(syll_fn(w) for w in words)
    asw = total_syll / len(words)

    if lang == "fr":
        # Kandel & Moles French Reading Ease
        score = 207.0 - 1.015 * asl - 73.6 * asw
    else:
        # Flesch Reading Ease (English)
        score = 206.835 - 1.015 * asl - 84.6 * asw

    passive_ratio = (passive_sents / len(sentences)) * 100.0
    return round(score, 1), round(asl, 1), max_len, round(passive_ratio, 1)


# Code, navigation, controls and labels that do not count as prose.
SKIPPED_TAGS = frozenset({"pre", "code", "nav", "script", "style", "table", "svg", "button", "kbd"})
SKIPPED_CLASSES = frozenset(
    {
        "doc-side",
        "doc-toc",
        "doc-actions",
        "doc-foot",
        "pager",
        "related",
        "term",
        "doc-kind",
        "eyebrow",
        "product-label",
        "hero-meta",
        "hero-actions",
        "find-answer-note",
    }
)


class PageTextExtractor(HTMLParser):
    """Read the prose of a built page, and what its structure is made of."""

    def __init__(self) -> None:
        super().__init__()
        self.lang = "en"
        self.in_main = False
        self.main_count = 0
        self.h1_count = 0
        self.skip_depth = 0
        self.in_p = False
        self.in_heading = False
        self.p_class = ""
        self.buf: list[str] = []
        self.paragraphs: list[tuple[str, str]] = []
        self.headings: list[str] = []
        self.layout_hint = "_layouts/doc.html"

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Track the page language, the main landmark and the prose inside it."""
        attr = dict(attrs)
        if tag == "html" and attr.get("lang"):
            self.lang = "fr" if attr["lang"].lower().startswith("fr") else "en"
        if tag == "main":
            self.in_main = True
            self.main_count += 1
        elif self.in_main:
            self._open_element(tag, attr.get("class") or "")

    def _open_element(self, tag: str, cls: str) -> None:
        """Start a paragraph or heading, or skip an element that holds no prose."""
        classes = cls.split()
        self._hint_layout(cls, classes)
        if tag == "h1":
            self.h1_count += 1
        if self.skip_depth > 0 or tag in SKIPPED_TAGS or SKIPPED_CLASSES.intersection(classes):
            self.skip_depth += tag not in VOID  # an image has no end tag to count back down
        elif tag == "p":
            self.in_p = True
            self.p_class = cls
            self.buf = []
        elif tag in {"h1", "h2", "h3"}:
            self.in_heading = True
            self.buf = []

    def _hint_layout(self, cls: str, classes: list[str]) -> None:
        """Name the template to blame when a structural check fails."""
        if "hero" in classes:
            self.layout_hint = "_layouts/index.html"
        elif "error-code" in cls or "page-404" in cls:
            self.layout_hint = "_layouts/404.html"

    def handle_endtag(self, tag: str) -> None:
        """Close a part of the page, and keep the text it held."""
        if tag == "main":
            self.in_main = False
            return
        if not self.in_main:
            return
        if self.skip_depth > 0:
            self.skip_depth -= 1
            return
        if tag == "p" and self.in_p:
            text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
            if text:
                self.paragraphs.append((self.p_class, text))
            self.in_p = False
            self.buf = []
        elif tag in {"h1", "h2", "h3"} and self.in_heading:
            text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
            if text:
                self.headings.append(text)
            self.in_heading = False
            self.buf = []

    def handle_data(self, data: str) -> None:
        """Collect text, where it is prose."""
        if self.in_main and self.skip_depth == 0 and (self.in_p or self.in_heading):
            self.buf.append(data)
