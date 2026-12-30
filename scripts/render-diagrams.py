"""Draw the guides' Mermaid diagrams, light and dark, with Mermaid CLI 11.12.0.

Mermaid reads each diagram and places it. This script draws the result as plain SVG,
because cloudcdn.pro refuses the embedded HTML that Mermaid writes.
"""

import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import diagram_art as art
from devtools import find_browser

NODE = re.compile(r'(\w+)\["<b>([^<]+)</b><br/>([^<]+)"\]:::(\w+)')
STATE = re.compile(r'state "<b>([^<]+)</b><br/>([^<]+)" as (\w+)')
ROLE = re.compile(r"^\s*class (\w+) (\w+)$", re.MULTILINE)
PLACE = re.compile(r'<g class="node[^"]*" id="(?:flowchart|state)-(\w+?)-\d+" transform="translate\(([\d.-]+), ([\d.-]+)\)"')
EDGE = re.compile(r'<path d="([^"]+)" id="[^"]+" class="[^"]*(?:flowchart-link|transition)')
LABEL = re.compile(r'<g class="edgeLabel" transform="translate\(([\d.-]+), ([\d.-]+)\)">.*?<p>([^<]+)</p>', re.DOTALL)
BOX = re.compile(r'viewBox="([\d.-]+) ([\d.-]+) ([\d.]+) ([\d.]+)"')


def cards(source):
    """Read the name, detail and role of each card or state."""
    found = {i: {"id": i, "name": n, "detail": d, "role": r} for i, n, d, r in NODE.findall(source)}
    roles = dict(ROLE.findall(source))
    found.update({i: {"id": i, "name": n, "detail": d, "role": roles[i]} for n, d, i in STATE.findall(source)})
    return found


def blank(source):
    """Give Mermaid boxes of the size drawn later, in place of words."""
    card = "<div style='width:{}px;height:{}px'></div>"
    source = NODE.sub(lambda m: f'{m[1]}["{card.format(art.CARD[0] - 32, art.CARD[1] - 16)}"]:::{m[4]}', source)
    return STATE.sub(lambda m: f'state "{card.format(art.STATE[0] - 16, art.STATE[1] - 16)}" as {m[3]}', source)


def lay_out(source):
    """Let Mermaid place the diagram and return its SVG."""
    with tempfile.TemporaryDirectory() as temp:
        page, chart, browser = Path(temp, "in.mmd"), Path(temp, "out.svg"), Path(temp, "browser.json")
        page.write_text(blank(source))
        browser.write_text(json.dumps({"executablePath": str(find_browser())}))
        subprocess.run(["mmdc", "-q", "-i", page, "-o", chart, "-c", ROOT / "scripts/mermaid.json", "-p", browser], check=True)
        return chart.read_text()


def line(path, theme, dotted=False):
    """Draw one connector with its arrow."""
    dots = ' stroke-dasharray="2 5"' if dotted else ""
    return (
        f'<path d="{path}" fill="none" stroke="{art.THEMES[theme]["line"]}" stroke-width="2" '
        f'stroke-linecap="round"{dots} marker-end="url(#head)"/>'
    )


def edge_label(match, theme):
    """Write a label on a small opaque plate, so that no line crosses the words."""
    x, y, words = float(match[1]), float(match[2]), unescape(match[3])
    width = 7 * len(words) + 18
    return (
        f'<rect x="{x - width / 2:g}" y="{y - 13:g}" width="{width:g}" height="26" rx="13" fill="{art.THEMES[theme]["paper"]}"/>'
        + art.text(x, y + 4.7, words, art.THEMES[theme]["ink"], size=13.5, weight=550, anchor="middle")
    )


def marks(chart, theme):
    """Draw the start, choice and end of a state diagram."""
    colours, parts = art.THEMES[theme], []
    for name, x, y in PLACE.findall(chart):
        spot = f'cx="{x}" cy="{y}"'
        if name == "root_start":
            parts.append(f'<circle {spot} r="7" fill="{colours["line"]}"/>')
        elif name == "root_end":
            parts.append(
                f'<circle {spot} r="8" fill="none" stroke="{colours["line"]}" stroke-width="2"/><circle {spot} r="4" fill="{colours["line"]}"/>'
            )
        elif name == "check":
            surface, border = colours["security"][:2]
            parts.append(f'<path d="M{x} {float(y) - 14:g}l14 14-14 14-14-14z" fill="{surface}" stroke="{border}" stroke-width="2"/>')
    return parts


def draw_graph(source, chart, theme):
    """Draw a flowchart or a state diagram at the places Mermaid chose."""
    nodes, draw = cards(source), art.state if source.startswith("stateDiagram") else art.card
    parts = [line(path, theme) for path in EDGE.findall(chart)] + marks(chart, theme)
    parts += [draw((float(x), float(y)), nodes[name], theme) for name, x, y in PLACE.findall(chart) if name in nodes]
    parts += [edge_label(match, theme) for match in LABEL.finditer(chart)]
    roles = {node["role"] for node in nodes.values()}
    return parts, art.arrow_head(theme) + art.gradients(roles, theme)


def number_badge(x, y, digits, theme):
    """Draw the step number at the start of a message."""
    colours = art.THEMES[theme]
    return f'<circle cx="{x}" cy="{float(y) - 4:g}" r="10" fill="{colours["ink"]}"/>' + art.text(
        float(x), float(y) + 0.4, digits, colours["paper"], size=12, anchor="middle"
    )


def last_message(chart):
    """Find where the last message is, since Mermaid draws the lifelines far below it."""
    return max(float(y) for y in re.findall(r'<line x1="[\d.]+" y1="([\d.]+)"[^>]*class="messageLine', chart))


def draw_actors(chart, source, theme):
    """Draw the lifelines and the named heads of a sequence diagram."""
    colours, parts, names = art.THEMES[theme], [], dict(re.findall(r"participant (\w+) as (.+)", source))
    roles = dict(re.findall(r"%% (\w+): (\w+)", source))
    for tag in re.findall(r'<line id="actor\d+"[^>]+>', chart):
        x1, y1, name = (re.search(rf'\b{key}="([^"]+)"', tag)[1] for key in ("x1", "y1", "name"))
        surface, border = colours[roles[name]][:2]
        parts.append(
            f'<path d="M{x1} {y1}V{last_message(chart) + 28:g}" stroke="{colours["line"]}" stroke-width="1.5"/>'
            f'<rect x="{float(x1) - 52:g}" y="{float(y1) - 48:g}" width="104" height="48" rx="16" fill="{surface}" stroke="{border}" stroke-width="1.5"/>'
            + art.text(float(x1), float(y1) - 18.5, names[name], colours["ink"], size=14.5, anchor="middle")
        )
    return parts


def draw_sequence(source, chart, theme):
    """Draw the messages between the named parties, in order."""
    colours, parts = art.THEMES[theme], draw_actors(chart, source, theme)
    for x, y, width, height in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)"[^>]*width="(\d+)" height="([\d.]+)" class="activation', chart):
        parts.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="5" fill="{colours["security"][0]}" stroke="{colours["security"][1]}"/>'
        )
    for x1, y1, x2, y2, kind in re.findall(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" class="messageLine(\d)"', chart):
        parts.append(line(f"M{x1} {y1}L{x2} {y2}", theme, dotted=kind == "1"))
    parts += [line(path, theme) for path in re.findall(r'<path d="([^"]+)" class="messageLine0"', chart)]
    for x, y, words, after in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*class="messageText"[^>]*>([^<]+)</text><(\w+)', chart):
        shift, anchor = (14, "start") if after == "path" else (6, "middle")
        parts.append(art.text(float(x) + shift, float(y) + 15, unescape(words), colours["ink"], size=14, weight=550, anchor=anchor))
    for x, y, digits in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*class="sequenceNumber">(\d+)<', chart):
        parts.append(number_badge(x, y, digits, theme))
    return parts, art.arrow_head(theme)


def frame(source, chart):
    """Read the drawing area. A sequence loses the second row of heads."""
    x, y, width, height = map(float, BOX.search(chart).groups())
    if not source.startswith("sequenceDiagram"):
        return x, y, width, height
    middles = [float(value) for value in re.findall(r'<line id="actor\d+" x1="([\d.]+)"', chart)]
    return min(middles) - 56, 12, max(middles) - min(middles) + 112, last_message(chart) + 20


def render(source):
    """Draw one diagram in both themes and name the files after its source."""
    chart, title = lay_out(source), re.search(r"accTitle: (.+)", source)[1]
    draw = draw_sequence if source.startswith("sequenceDiagram") else draw_graph
    for theme in art.THEMES:
        parts, defs = draw(source, chart, theme)
        name = f"{sha256(source.encode()).hexdigest()[:16]}-{theme}.svg"
        (ROOT / "images/diagrams" / name).write_text(art.document(frame(source, chart), title, defs, parts))


def main():
    """Draw every Mermaid block of the site's pages."""
    (ROOT / "images/diagrams").mkdir(exist_ok=True)
    blocks = [
        block
        for page in sorted((ROOT / "content").rglob("*.md"))
        for block in re.findall(r"```mermaid\n(.*?)\n```", page.read_text(), re.DOTALL)
    ]
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(render, blocks))


if __name__ == "__main__":
    main()
