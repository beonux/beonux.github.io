#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Measure reading ease (EN & FR) and real-browser layout/structure across every built page.

Standard library only (Python 3.11+) plus any local Chromium/Chrome binary for
real headless phone (390x844), desktop (1440x900), and no-JS verification.

Usage:
    python3 scripts/check-readability-and-layout.py [--public public] [--baseline docs/QUALITY-BASELINE.md] [--no-fail]
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import http.server
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Syllable counters & Reading Ease formulas (English Flesch & French Kandel-Moles)
# ---------------------------------------------------------------------------

EN_VOWELS = "aeiouy"
FR_VOWELS = "aeiouyàâäéèêëîïôöùûüœæ"

EN_PASSIVE_RE = re.compile(
    r"\b(?:am|is|are|was|were|be|been|being)\s+(?:[a-z]+ly\s+)?(?:[a-z]{3,}(?:ed|en)|built|made|kept|set|put|run|sent|done|seen|shown|written|given|taken|found|stored|used|served|loaded|mounted|verified|installed|configured)\b",
    re.I,
)
FR_PASSIVE_RE = re.compile(
    r"\b(?:est|sont|était|étaient|sera|seront|soit|soient|été)\s+(?:[a-zàâäéèêëîïôöùûüœæç]{3,}(?:é|ée|és|ées|it|ite|its|ites|is|ise|ises|u|ue|us|ues))\b",
    re.I,
)


def count_syllables_en(word: str) -> int:
    """Function `count_syllables_en`."""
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
    """Function `count_syllables_fr`."""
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
    """Function `split_sentences`."""
    clean = re.sub(r"\s+", " ", text).strip()
    if not clean:
        return []
    # Protect common decimals/versions like 0.0.1 or 3.0 or 127.0.0.1
    protected = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", clean)
    protected = re.sub(r"([a-z])\.([a-z])", r"\1<DOT>\2", protected, flags=re.I)
    parts = re.split(r"(?<=[.!?])\s+", protected)
    out = []
    for p in parts:
        s = p.replace("<DOT>", ".").strip()
        if re.search(r"[A-Za-zÀ-ÿ0-9]", s):
            out.append(s)
    return out


def extract_words(text: str) -> list[str]:
    # Strip inline code-like tokens with slashes/dots only when scoring prose words
    """Function `extract_words`."""
    return re.findall(r"[A-Za-zÀ-ÿ0-9]+(?:[-'’][A-Za-zÀ-ÿ0-9]+)*", text)


def reading_ease(sentences: list[str], lang: str) -> tuple[float, float, int, float]:
    """Function `reading_ease`."""
    words: list[str] = []
    max_len = 0
    passive_sents = 0
    passive_re = FR_PASSIVE_RE if lang == "fr" else EN_PASSIVE_RE

    for s in sentences:
        ws = extract_words(s)
        if not ws:
            continue
        words.extend(ws)
        if len(ws) > max_len:
            max_len = len(ws)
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


# ---------------------------------------------------------------------------
# HTML Text & Structure Extractor (for built public/ pages)
# ---------------------------------------------------------------------------

class PageTextExtractor(HTMLParser):
    """Class `PageTextExtractor`."""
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
        """Function `handle_starttag`."""
        attr = dict(attrs)
        cls = attr.get("class") or ""
        if tag == "html" and attr.get("lang"):
            self.lang = "fr" if attr["lang"].lower().startswith("fr") else "en"
        if tag == "main":
            self.in_main = True
            self.main_count += 1
            return
        if not self.in_main:
            return
        if "hero" in cls.split():
            self.layout_hint = "_layouts/index.html"
        elif "error-code" in cls or "page-404" in cls:
            self.layout_hint = "_layouts/404.html"
        if tag == "h1":
            self.h1_count += 1
        # Skip code blocks, nav, sidebars, toc, buttons, footer-like metadata
        if tag in {"pre", "code", "nav", "script", "style", "table", "svg", "button", "kbd"}:
            self.skip_depth += 1
            return
        if any(c in cls.split() for c in ("doc-side", "doc-toc", "doc-actions", "doc-foot", "pager", "related", "term", "doc-kind", "eyebrow", "hero-meta", "hero-actions", "find-answer-note")):
            self.skip_depth += 1
            return
        if self.skip_depth > 0:
            self.skip_depth += 1
            return
        if tag == "p":
            self.in_p = True
            self.p_class = cls
            self.buf = []
        elif tag in {"h1", "h2", "h3"}:
            self.in_heading = True
            self.buf = []

    def handle_endtag(self, tag: str) -> None:
        """Function `handle_endtag`."""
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
        """Function `handle_data`."""
        if self.in_main and self.skip_depth == 0 and (self.in_p or self.in_heading):
            self.buf.append(data)


# ---------------------------------------------------------------------------
# Minimal RFC 6455 WebSocket Client for Chrome DevTools Protocol (stdlib only)
# ---------------------------------------------------------------------------

class CDPClient:
    """Class `CDPClient`."""
    def __init__(self, ws_url: str) -> None:
        m = re.match(r"^ws://([^:/]+):(\d+)(/.*)$", ws_url)
        if not m:
            raise ValueError(f"Unsupported ws_url: {ws_url}")
        host, port, path = m.group(1), int(m.group(2)), m.group(3)
        self.sock = socket.create_connection((host, port), timeout=15)
        key = base64.b64encode(os.urandom(16)).decode("ascii")
        req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode("ascii"))
        resp = b""
        while b"\r\n\r\n" not in resp:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise RuntimeError("WebSocket handshake failed")
            resp += chunk
        if b"101 " not in resp.split(b"\r\n", 1)[0]:
            raise RuntimeError(f"WebSocket upgrade rejected: {resp[:120]!r}")
        self._buf = resp.split(b"\r\n\r\n", 1)[1]
        self._id = 0

    def _recv_exact(self, n: int) -> bytes:
        while len(self._buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise EOFError("WebSocket closed")
            self._buf += chunk
        out, self._buf = self._buf[:n], self._buf[n:]
        return out

    def _send_text(self, text: str) -> None:
        payload = text.encode("utf-8")
        mask = os.urandom(4)
        length = len(payload)
        header = bytearray([0x81])
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", length))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", length))
        header.extend(mask)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(bytes(header) + masked)

    def _recv_message(self) -> dict:
        chunks = bytearray()
        while True:
            b1, b2 = self._recv_exact(2)
            fin = (b1 & 0x80) != 0
            opcode = b1 & 0x0F
            masked = (b2 & 0x80) != 0
            length = b2 & 0x7F
            if length == 126:
                length = struct.unpack("!H", self._recv_exact(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self._recv_exact(8))[0]
            mask = self._recv_exact(4) if masked else b""
            data = self._recv_exact(length)
            if masked:
                data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
            if opcode == 0x8:
                raise EOFError("WebSocket close frame")
            if opcode == 0x9:
                continue
            chunks.extend(data)
            if fin:
                return json.loads(chunks.decode("utf-8"))

    def call(self, method: str, params: dict | None = None) -> dict:
        """Function `call`."""
        self._id += 1
        cid = self._id
        self._send_text(json.dumps({"id": cid, "method": method, "params": params or {}}))
        while True:
            msg = self._recv_message()
            if msg.get("id") == cid:
                if "error" in msg:
                    raise RuntimeError(f"CDP {method} error: {msg['error']}")
                return msg.get("result", {})

    def close(self) -> None:
        """Function `close`."""
        try:
            self.sock.close()
        except Exception:
            pass


def find_browser() -> str | None:
    """Function `find_browser`."""
    candidates = [
        shutil.which("google-chrome-stable"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    for c in candidates:
        if c and Path(c).is_file():
            return c
    return None


BROWSER_AUDIT_JS = r"""
(() => {
  const mains = document.querySelectorAll('main');
  const h1s = document.querySelectorAll('h1');
  const h1 = h1s[0] || null;
  const lead = document.querySelector('.hero-lead, .doc-lead, main .lead, .prose > p, main > p');
  const prose = document.querySelector('.prose, .hero');
  const bodyStyle = getComputedStyle(document.body);
  const bodyFont = parseFloat(bodyStyle.fontSize) || 0;
  const bodyLh = parseFloat(bodyStyle.lineHeight) || 0;
  const h1Rect = h1 ? h1.getBoundingClientRect() : null;
  const leadRect = lead ? lead.getBoundingClientRect() : null;
  const proseRect = prose ? prose.getBoundingClientRect() : null;

  const secondarySelectors = '.related, .carousel, .logo-wall, .newsletter';
  const secondaries = Array.from(document.querySelectorAll(secondarySelectors));
  let secondaryBeforeMainCopy = false;
  if (proseRect) {
    for (const el of secondaries) {
      const r = el.getBoundingClientRect();
      if (r.height > 0 && r.top < proseRect.bottom - 2) {
        secondaryBeforeMainCopy = true;
      }
    }
  }

  const mainTextLen = mains[0] ? (mains[0].innerText || '').trim().length : 0;
  const h1Visible = h1 ? (getComputedStyle(h1).display !== 'none' && getComputedStyle(h1).visibility !== 'hidden' && parseFloat(getComputedStyle(h1).opacity) > 0) : false;
  const leadVisible = lead ? (getComputedStyle(lead).display !== 'none' && getComputedStyle(lead).visibility !== 'hidden' && parseFloat(getComputedStyle(lead).opacity) > 0) : false;

  return {
    mainCount: mains.length,
    h1Count: h1s.length,
    bodyFontPx: Math.round(bodyFont * 100) / 100,
    lineHeightRatio: bodyFont > 0 ? Math.round((bodyLh / bodyFont) * 100) / 100 : 0,
    h1Top: h1Rect ? Math.round(h1Rect.top) : -1,
    h1Bottom: h1Rect ? Math.round(h1Rect.bottom) : -1,
    leadTop: leadRect ? Math.round(leadRect.top) : -1,
    leadBottom: leadRect ? Math.round(leadRect.bottom) : -1,
    secondaryBeforeMainCopy,
    mainTextLen,
    h1Visible,
    leadVisible,
  };
})()
"""


def run_browser_checks(public_dir: Path, routes: list[str]) -> dict[str, dict]:
    """Function `run_browser_checks`."""
    browser = find_browser()
    if not browser:
        return {}

    # Serve public_dir on an ephemeral localhost port
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        """Class `QuietHandler`."""
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(public_dir), **kwargs)

        def log_message(self, format: str, *args) -> None:
            """Function `log_message`."""
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    results: dict[str, dict] = {}
    with tempfile.TemporaryDirectory() as profile_dir:
        proc = subprocess.Popen(
            [
                browser,
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu",
                "--disable-dev-shm-usage",
                "--remote-debugging-port=0",
                f"--user-data-dir={profile_dir}",
                "about:blank",
            ],
            stdout=subprocess.DEVNULL,
            stderr=None,
        )
        try:
            ws_url = None
            deadline = time.monotonic() + 30
            active_port = Path(profile_dir, "DevToolsActivePort")
            while time.monotonic() < deadline:
                if proc.poll() is not None:
                    raise RuntimeError(f"Headless browser exited during startup with code {proc.returncode}")
                try:
                    port_lines = active_port.read_text().splitlines()
                    if port_lines:
                        cdp_port = int(port_lines[0])
                        with urllib.request.urlopen(f"http://127.0.0.1:{cdp_port}/json/list", timeout=1) as resp:
                            pages = json.load(resp)
                        ws_url = next((p["webSocketDebuggerUrl"] for p in pages
                                       if p.get("type") == "page" and p.get("webSocketDebuggerUrl")), None)
                        if ws_url:
                            break
                except (OSError, ValueError):
                    pass
                time.sleep(0.1)
            if not ws_url:
                raise RuntimeError("Could not connect to headless Chrome CDP")

            cdp = CDPClient(ws_url)
            cdp.call("Page.enable")
            cdp.call("Runtime.enable")

            def inspect(route: str, width: int, height: int, js_enabled: bool) -> dict:
                """Function `inspect`."""
                cdp.call(
                    "Emulation.setDeviceMetricsOverride",
                    {"width": width, "height": height, "deviceScaleFactor": 1, "mobile": width < 600},
                )
                cdp.call("Emulation.setScriptExecutionDisabled", {"value": not js_enabled})
                cdp.call("Page.navigate", {"url": f"http://127.0.0.1:{port}{route}"})
                time.sleep(0.22)
                # Note: Runtime.evaluate works even when page script execution is disabled!
                res = cdp.call("Runtime.evaluate", {"expression": BROWSER_AUDIT_JS, "returnByValue": True})
                return res.get("result", {}).get("value", {})

            for route in routes:
                mobile_js = inspect(route, 390, 844, True)
                mobile_nojs = inspect(route, 390, 844, False)
                desktop_js = inspect(route, 1440, 900, True)
                results[route] = {
                    "mobile": mobile_js,
                    "mobile_nojs": mobile_nojs,
                    "desktop": desktop_js,
                }
            cdp.close()
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()
            server.shutdown()

    return results


def discover_html_pages(public_dir: Path) -> list[tuple[str, Path]]:
    """Function `discover_html_pages`."""
    pages: list[tuple[str, Path]] = []
    for path in sorted(public_dir.rglob("index.html")):
        rel = path.relative_to(public_dir)
        if rel.parts and rel.parts[0].startswith("."):
            continue
        if len(rel.parts) == 1:
            route = "/"
        else:
            route = "/" + "/".join(rel.parts[:-1]) + "/"
        pages.append((route, path))
    return pages


def audit_pages(public_dir: Path) -> list[dict]:
    """Function `audit_pages`."""
    pages = discover_html_pages(public_dir)
    routes = [r for r, _ in pages]
    browser_data = run_browser_checks(public_dir, routes)

    rows: list[dict] = []
    for route, path in pages:
        html = path.read_text(encoding="utf-8", errors="ignore")
        parser = PageTextExtractor()
        parser.feed(html)
        if route.endswith("/404/") or route == "/404/":
            parser.layout_hint = "_layouts/404.html"

        all_sents: list[str] = []
        max_para_sents = 0
        long_sents: list[tuple[int, str]] = []
        first_para_words = 0

        for idx, (_cls, text) in enumerate(parser.paragraphs):
            sents = split_sentences(text)
            if idx == 0:
                first_para_words = len(extract_words(text))
            if len(sents) > max_para_sents:
                max_para_sents = len(sents)
            for s in sents:
                wc = len(extract_words(s))
                if wc >= 20:
                    long_sents.append((wc, s))
            all_sents.extend(sents)

        score, asl, max_sw, passive_pct = reading_ease(all_sents, parser.lang)

        failures: list[str] = []
        responsible: set[str] = set()

        # Writing checks
        if score < 60.0:
            failures.append(f"reading-ease {score} < 60 ({parser.lang.upper()})")
            responsible.add(f"content ({parser.lang})")
        if max_sw >= 20:
            failures.append(f"max-sentence {max_sw}w >= 20w ({len(long_sents)} long)")
            responsible.add(f"content ({parser.lang})")
        if max_para_sents > 4:
            failures.append(f"paragraph {max_para_sents} sents > 4")
            responsible.add(f"content ({parser.lang})")
        if first_para_words == 0 or first_para_words > 50:
            failures.append(f"opening-answer {first_para_words}w (must be 1..50w)")
            responsible.add(f"content ({parser.lang})")
        if passive_pct > 15.0:
            failures.append(f"passive-voice {passive_pct}% > 15%")
            responsible.add(f"content ({parser.lang})")

        # Static HTML structural checks
        if parser.main_count != 1:
            failures.append(f"main-count={parser.main_count}")
            responsible.add("_layouts/base.html")
        if parser.h1_count != 1:
            failures.append(f"h1-count={parser.h1_count}")
            responsible.add(parser.layout_hint)

        # Real-browser layout checks (phone + desktop + no-JS)
        b = browser_data.get(route)
        if b:
            for mode in ("mobile", "mobile_nojs", "desktop"):
                m = b[mode]
                if m.get("mainCount") != 1:
                    failures.append(f"{mode}: main={m.get('mainCount')}")
                    responsible.add("_layouts/base.html")
                if m.get("h1Count") != 1:
                    failures.append(f"{mode}: h1={m.get('h1Count')}")
                    responsible.add(parser.layout_hint)
                if m.get("bodyFontPx", 0) < 16.0:
                    failures.append(f"{mode}: font={m.get('bodyFontPx')}px < 16px")
                    responsible.add("_layouts/styles.css")
                if m.get("lineHeightRatio", 0) < 1.45:
                    failures.append(f"{mode}: lh={m.get('lineHeightRatio')} < 1.45")
                    responsible.add("_layouts/styles.css")
                if m.get("secondaryBeforeMainCopy"):
                    failures.append(f"{mode}: secondary-before-copy")
                    responsible.add(parser.layout_hint)
                if not m.get("h1Visible") or not m.get("leadVisible") or m.get("mainTextLen", 0) < 40:
                    failures.append(f"{mode}: unreadable")
                    responsible.add(parser.layout_hint)
                if mode in ("mobile", "mobile_nojs"):
                    if m.get("h1Top", -1) < 0 or m.get("h1Bottom", 9999) > 844:
                        failures.append(f"{mode}: h1-below-fold (y={m.get('h1Top')}..{m.get('h1Bottom')})")
                        responsible.add(parser.layout_hint)
                    if m.get("leadTop", -1) < 0 or m.get("leadBottom", 9999) > 844:
                        failures.append(f"{mode}: lead-below-fold (y={m.get('leadTop')}..{m.get('leadBottom')})")
                        responsible.add(parser.layout_hint)

        rows.append(
            {
                "route": route,
                "lang": parser.lang,
                "layout": parser.layout_hint,
                "reading_ease": score,
                "avg_sentence": asl,
                "max_sentence": max_sw,
                "max_para_sents": max_para_sents,
                "opening_words": first_para_words,
                "passive_pct": passive_pct,
                "long_sents": long_sents[:3],
                "browser": b or {},
                "failures": failures,
                "responsible": sorted(responsible),
            }
        )
    return rows


def pixel_coordinate(metrics: dict, name: str) -> str:
    """Format only a measured integer coordinate for release reports."""
    value = metrics.get(name)
    if type(value) is not int:
        return "n/a"
    return str(int(value))


def write_baseline_markdown(rows: list[dict], out_path: Path) -> None:
    """Function `write_baseline_markdown`."""
    failing = [r for r in rows if r["failures"]]
    lines = [
        "# Beonux Wiki · Readability & Layout Baseline",
        "",
        f"Measured **{len(rows)}** built pages ({sum(1 for r in rows if r['lang']=='en')} EN, {sum(1 for r in rows if r['lang']=='fr')} FR). "
        f"Failing pages: **{len(failing)}**.",
        "",
        "| Route | Lang | Ease (≥60) | Max Sent (<20) | Max Para (≤4) | Open (≤50w) | Passive (≤15%) | Phone H1/Lead Fold | Status | Responsible |",
        "| :--- | :---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :--- |",
    ]
    for r in rows:
        b = r["browser"].get("mobile_nojs") or r["browser"].get("mobile") or {}
        fold = f"y={pixel_coordinate(b, 'h1Top')}..{pixel_coordinate(b, 'leadBottom')}" if b else "n/a"
        status = "PASS" if not r["failures"] else "FAIL"
        resp = ", ".join(r["responsible"]) if r["responsible"] else "—"
        lines.append(
            f"| `{r['route']}` | {r['lang'].upper()} | {r['reading_ease']} | {r['max_sentence']}w | "
            f"{r['max_para_sents']} | {r['opening_words']}w | {r['passive_pct']}% | {fold} | **{status}** | {resp} |"
        )
    if failing:
        lines += ["", "## Failing Pages Detail", ""]
        for r in failing:
            lines.append(f"- **`{r['route']}`** (`{r['layout']}`): " + "; ".join(r["failures"]))
            for wc, s in r["long_sents"]:
                lines.append(f"  - Long sentence ({wc}w): _{s}_")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    """Function `main`."""
    parser = argparse.ArgumentParser(description="Check Beonux Wiki EN/FR reading ease & browser layout.")
    parser.add_argument("--public", default="public", help="Built HTML directory")
    parser.add_argument("--baseline", help="Write Markdown baseline report to this path")
    parser.add_argument("--no-fail", action="store_true", help="Exit 0 even when failures are found (for baseline capture)")
    args = parser.parse_args()

    public_dir = (ROOT / args.public).resolve()
    if not public_dir.is_dir():
        raise SystemExit(f"Built site directory not found: {public_dir}")

    rows = audit_pages(public_dir)
    failing = [r for r in rows if r["failures"]]

    if args.baseline:
        write_baseline_markdown(rows, ROOT / args.baseline)

    for r in rows:
        b = r["browser"].get("mobile_nojs") or {}
        tag = "PASS" if not r["failures"] else "FAIL"
        print(
            f"[{tag}] {r['route']:<20} ({r['lang'].upper()}) ease={r['reading_ease']:<5} "
            f"max_sent={r['max_sentence']:<2}w para={r['max_para_sents']} open={r['opening_words']:<2}w "
            f"passive={r['passive_pct']:<4}% mobile_nojs_lead_y={pixel_coordinate(b, 'leadBottom')}"
        )
        if r["failures"]:
            print(f"       -> {'; '.join(r['failures'])}  [responsible: {', '.join(r['responsible'])}]")

    print(f"\nSummary: {len(rows) - len(failing)}/{len(rows)} pages passed, {len(failing)} failing.")
    if failing and not args.no_fail:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
