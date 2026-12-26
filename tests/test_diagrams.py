"""Keep the guides' diagrams acceptable to cloudcdn.pro."""
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    """Import a script by its file name."""
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / f"scripts/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestDiagrams(unittest.TestCase):
    """Labels are SVG text, and a file the CDN would refuse is caught here first."""

    def test_label_becomes_text(self):
        """The words and the centre of the label are kept."""
        label = ('<foreignObject width="100" height="24"><div xmlns="x" style="y"><span class="nodeLabel">'
                 "<p>Écrire sur la clé</p></span></div></foreignObject>")
        render = load("render-diagrams")
        self.assertEqual(render.native_labels(label), '<text x="50" y="17.5">Écrire sur la clé</text>')
        wrapped = label.replace('height="24"', 'height="48"').replace("Écrire sur la clé", "Vérifier le CPU et la puce T2")
        self.assertEqual(render.native_labels(wrapped),
                         '<text x="50" y="17.5">Vérifier le CPU <tspan x="50" dy="24">et la puce T2</tspan></text>')
        with self.assertRaises(ValueError):
            render.native_labels(label.replace('height="24"', 'height="72"'))

    def test_embedded_html_is_reported(self):
        """The image check names an SVG that carries HTML."""
        assets = load("cdn_assets")
        with tempfile.TemporaryDirectory() as temp:
            public = Path(temp)
            (public / "index.html").write_text(f'<img src="{assets.BASE}diagrams/a.svg">')
            source = public / "a.svg"
            with mock.patch.object(assets, "source_of", return_value=source):
                source.write_text("<svg><foreignObject/></svg>")
                self.assertEqual(len(assets.check(public)), 1)
                source.write_text("<svg><text>Boot</text></svg>")
                self.assertEqual(assets.check(public), [])


if __name__ == "__main__":
    unittest.main()
