"""Draw small diagrams from the kind of chart Mermaid writes, without running Mermaid."""

import re
import subprocess
import unittest
from pathlib import Path
from unittest import mock
from xml.etree import ElementTree as ET

from support import folder, load, write

DRAW = load("render-diagrams")
ART = DRAW.art
ROOT = DRAW.ROOT
FLOW = """flowchart TB
    accTitle: First start
    power["<b>Boot</b><br/>From the stick"]:::ingress
    note["<b>Write</b><br/>What is missing"]:::storage
    power -->|then| note"""
FLOW_CHART = """<svg viewBox="0 0 320 240"><path d="M10 10L10 90" id="e1" class="edge flowchart-link"/>
<g class="node default" id="flowchart-power-0" transform="translate(160, 40)"></g>
<g class="node default" id="flowchart-note-1" transform="translate(160, 200)"></g>
<g class="edgeLabel" transform="translate(160, 120)"><p>then &amp; there</p></g></svg>"""
STATES = """stateDiagram-v2
    accTitle: A trial
    state "<b>Trial</b><br/>Three attempts" as trial
    state check <<choice>>
    class trial control"""
STATE_CHART = """<svg viewBox="0 0 200 300"><path d="M5 5L5 9" id="t1" class="x transition"/>
<g class="node" id="state-root_start-0" transform="translate(100, 10)"></g><g class="node" id="state-trial-1" transform="translate(100, 80)"></g>
<g class="node" id="state-check-2" transform="translate(100, 160)"></g><g class="node" id="state-root_end-3" transform="translate(100, 280)"></g></svg>"""
SEQUENCE = """sequenceDiagram
    accTitle: A search
    %% you: ingress
    %% tab: security
    participant you as You
    participant tab as This tab
    you->>tab: Look & find"""
SEQUENCE_CHART = """<svg viewBox="-50 -10 450 400"><line id="actor0" x1="75" y1="65" x2="75" y2="300" name="you"/>
<line id="actor1" x1="275" y1="65" x2="275" y2="300" name="tab"/>
<rect x="270" y="110" fill="#EDF2AE" width="10" height="60" class="activation0"/>
<line x1="75" y1="110" x2="270" y2="110" class="messageLine0"/><line x1="270" y1="170" x2="75" y2="170" class="messageLine1"/>
<path d="M280 130C340 120 340 150 280 140" class="messageLine0"/>
<text x="170" y="100" class="messageText" dy="1em">Look &amp; find</text><line/><text x="280" y="125" class="messageText" dy="1em">Again</text><path/>
<text x="75" y="114" class="sequenceNumber">1</text></svg>"""


class TestDrawing(unittest.TestCase):
    """Render each kind of diagram to files and read them back."""

    def setUp(self):
        """Give the script a repository of its own."""
        self.root = folder(self)
        (self.root / "images/diagrams").mkdir(parents=True)
        patch = mock.patch.object(DRAW, "ROOT", self.root)
        patch.start()
        self.addCleanup(patch.stop)

    def render(self, source, chart):
        """Draw one diagram and return both themes, which must be well-formed."""
        with mock.patch.object(DRAW, "lay_out", return_value=chart):
            DRAW.render(source)
        drawings = {re.search(r"-(\w+)\.svg", file.name)[1]: file.read_text() for file in (self.root / "images/diagrams").iterdir()}
        for drawing in drawings.values():
            ET.fromstring(drawing)
            self.assertNotIn("foreignObject", drawing)
        return drawings["light"], drawings["dark"]

    def test_a_flowchart_has_its_cards_line_and_label(self):
        """Cards sit where Mermaid put them, in the colours of the theme."""
        light, dark = self.render(FLOW, FLOW_CHART)
        self.assertEqual(re.findall(r'font-weight="700"[^>]*>([^<]+)', light), ["Boot", "Write"])
        self.assertIn(f'<rect x="{160 - ART.CARD[0] / 2:g}" y="{40 - ART.CARD[1] / 2:g}"', light)
        self.assertIn('<rect x="109" y="107" width="102" height="26"', light)  # 12 letters of 7 pixels, and 9 on each side
        self.assertRegex(light, r'<text x="160" y="124.7"[^>]*>then &amp; there<')
        self.assertEqual(re.findall(r'linearGradient id="(\w+)"', light), ["ingress", "storage"])
        self.assertIn('<title id="t">First start</title>', dark)
        self.assertIn(ART.THEMES["dark"]["paper"], dark)

    def test_a_state_diagram_has_its_start_choice_and_end(self):
        """The three marks and the named state are drawn."""
        light, _dark = self.render(STATES, STATE_CHART)
        for mark in ('cx="100" cy="10" r="7"', 'cx="100" cy="280" r="8"', 'd="M100 146l14 14-14 14-14-14z"', ">Trial</text>"):
            with self.subTest(mark=mark):
                self.assertIn(mark, light)

    def test_a_sequence_has_its_parties_messages_and_numbers(self):
        """A reply is dotted, a note to itself is a curve, and the second row of heads is cut off."""
        light, _dark = self.render(SEQUENCE, SEQUENCE_CHART)
        for part in (
            ">You</text>",
            ">This tab</text>",
            ">Look &amp; find</text>",
            ">Again</text>",
            ">1</text>",
            'd="M280 130C340 120 340 150 280 140"',
        ):
            with self.subTest(part=part):
                self.assertIn(part, light)
        self.assertRegex(light, r'd="M270 170L75 170"[^>]*stroke-dasharray')
        self.assertEqual(light.count("stroke-dasharray"), 1)
        self.assertRegex(light, r'<text x="176" y="115"[^>]*text-anchor="middle">Look')
        self.assertRegex(light, r'<text x="294" y="140"[^>]*text-anchor="start">Again')
        for part in (
            '<rect x="23" y="17" width="104"',
            'd="M75 65V198"',
            '<circle cx="75" cy="110" r="10"',
            '<text x="75" y="114.4"',
            '<text x="75" y="46.5"',
            f'<rect x="270" y="110" width="10" height="60" rx="5" fill="{ART.THEMES["light"]["security"][0]}"',
        ):
            with self.subTest(part=part):
                self.assertIn(part, light)
        self.assertIn('viewBox="19 12 312 190"', light)

    def test_every_diagram_of_every_page_is_drawn(self):
        """The script finds each fenced block below content/."""
        for name in ("a.md", "fr/b.md"):
            write(self.root / "content" / name, f"# A\n```mermaid\n{FLOW}\n```\n\n```mermaid\n{name}\n```\n")
        with mock.patch.object(DRAW, "render") as render:
            DRAW.main()
        self.assertEqual(sorted(call.args[0] for call in render.call_args_list), sorted([FLOW, FLOW, "a.md", "fr/b.md"]))


class TestApprovedDrawings(unittest.TestCase):
    """The cards on the website are the ones this code draws."""

    def test_each_published_card_is_drawn_again(self):
        """Find each name in its approved file, draw the card there, and compare every character."""
        compared = 0
        for page in sorted((ROOT / "content").rglob("*.md")):
            for source in re.findall(r"```mermaid\n(.*?)\n```", page.read_text(), re.DOTALL):
                draw, dx, dy = (
                    (ART.state, 0, 4) if source.startswith("stateDiagram") else (ART.card, ART.CARD[0] / 2 - 76, ART.CARD[1] / 2 - 32)
                )
                name = DRAW.sha256(source.encode()).hexdigest()[:16]
                for theme in ART.THEMES:
                    drawing = (ROOT / f"images/diagrams/{name}-{theme}.svg").read_text()
                    for node in DRAW.cards(source).values():
                        x, y = re.search(
                            rf'<text x="([\d.-]+)" y="([\d.-]+)"[^>]*>{re.escape(ART.escape(node["name"], quote=False))}</text>', drawing
                        ).groups()
                        with self.subTest(page=page.name, node=node["name"], theme=theme):
                            self.assertIn(draw((float(x) + dx, float(y) + dy), node, theme), drawing)
                            compared += 1
        self.assertGreater(compared, 60)


class TestLayout(unittest.TestCase):
    """Mermaid only places empty boxes."""

    def test_mermaid_gets_boxes_instead_of_words(self):
        """The words are drawn later, so Mermaid must reserve their size."""

        def mermaid(command, check):
            """Stand in for the Mermaid program: write a chart that shows what it was given."""
            self.assertTrue(check)
            Path(command[command.index("-o") + 1]).write_text(Path(command[command.index("-i") + 1]).read_text())

        with mock.patch.object(subprocess, "run", mermaid), mock.patch.object(DRAW, "find_browser", return_value="/chrome"):
            for source, size in (
                (FLOW, """power["<div style='width:264px;height:56px'></div>"]:::ingress"""),
                (STATES, """state "<div style='width:148px;height:44px'></div>" as trial"""),
            ):
                chart = DRAW.lay_out(source)
                self.assertIn(size, chart)
                self.assertNotIn("<b>", chart)


if __name__ == "__main__":
    unittest.main()
