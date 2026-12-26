"""Render the guides' authored Mermaid diagrams with Mermaid CLI 11.12.0."""
import re
import subprocess
import tempfile
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABEL = re.compile(r'<foreignObject width="([\d.]+)" height="(24|48)"><div [^>]*><span class="nodeLabel">'
                   r"<p>([^<]+)</p></span></div></foreignObject>")


def label_text(match):
    """Centre a label on one line, or on two of similar length where it wrapped."""
    centre, words = f"{float(match[1]) / 2:g}", match[3].split()
    if match[2] == "24":
        return f'<text x="{centre}" y="17.5">{match[3]}</text>'
    split = min(range(1, len(words)), key=lambda at: abs(len(" ".join(words[:at])) - len(" ".join(words[at:]))))
    return (f'<text x="{centre}" y="17.5">{" ".join(words[:split])} '
            f'<tspan x="{centre}" dy="24">{" ".join(words[split:])}</tspan></text>')


def native_labels(svg):
    """Draw each node label as SVG text, since cloudcdn.pro refuses embedded HTML."""
    svg = LABEL.sub(label_text, svg)
    if "<foreignObject" in svg:
        raise ValueError("A diagram label is empty or needs more than two lines.")
    return svg


def main():
    """Render every Mermaid block to a file named after its source."""
    target = ROOT / "images/diagrams"
    target.mkdir(exist_ok=True)
    blocks = [block for page in sorted((ROOT / "content").rglob("*.md"))
              for block in re.findall(r"```mermaid\n(.*?)\n```", page.read_text(), re.DOTALL)]
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp)
        source = directory / "guide.md"
        source.write_text("\n\n".join(f"```mermaid\n{block}\n```" for block in blocks))
        subprocess.run(["mmdc", "-i", source, "-o", directory / "chart.md",
                        "-c", ROOT / "scripts/mermaid.json", "-b", "transparent"], check=True)
        for number, block in enumerate(blocks, start=1):
            digest = sha256(block.encode()).hexdigest()[:16]
            (target / (digest + ".svg")).write_text(native_labels((directory / f"chart-{number}.svg").read_text()))


if __name__ == "__main__":
    main()
