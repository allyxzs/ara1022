
import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara1022_atlas.core import atlas, category, grafico_svg, DEMO
from ara1022_atlas.web import PAGINA
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestAtlas(unittest.TestCase):
    def test_demo(self):
        r = atlas(DEMO)
        self.assertEqual(r["count"], 9)
        self.assertIn("Industrial Park", r["hotspots"])
        self.assertEqual(r["cleanest"], "Botanical")
        self.assertGreater(r["average_aqi"], 50)
    def test_grid_order(self):
        r = atlas(DEMO)
        self.assertEqual([(x["y"], x["x"]) for x in r["neighborhoods"]],
                         sorted((x["y"], x["x"]) for x in r["neighborhoods"]))
    def test_category(self):
        self.assertEqual(category(40), "Good"); self.assertEqual(category(161), "Unhealthy")
    def test_invalid(self):
        with self.assertRaises(Exception): atlas({"neighborhoods": []})
        with self.assertRaises(Exception): atlas({"neighborhoods": [{"name": "X", "aqi": 999}]})
    def test_grafico(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("ARA 1022", grafico_svg())
    def test_trilingual(self):
        for s in ["localStorage", 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(s, PAGINA)
        start = PAGINA.index("const I18N=") + len("const I18N=")
        d = json.loads(PAGINA[start:PAGINA.index(";\n", start)])
        self.assertEqual(sorted(d["en"]), sorted(d["pt"]))
        self.assertEqual(sorted(d["en"]), sorted(d["es"]))
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            b = open(os.path.join(ROOT, f), encoding="utf-8").read()
            self.assertIn("README.pt-BR.md", b); self.assertIn("README.es.md", b)

if __name__ == "__main__":
    unittest.main()
