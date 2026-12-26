import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import report


class ReportTests(unittest.TestCase):
    def test_static_bundle(self):
        root = Path(__file__).parent
        page = report.render([root/"examples/winding.json", root/"search-example.json"])
        raw = page.split("const records=", 1)[1].split(";\n", 1)[0]
        cases = json.loads(raw)
        self.assertEqual(len(cases[0]["report"]["squares"]), 8)
        self.assertEqual(cases[0]["checks"]["status"], "conditions_met")
        self.assertIsNone(cases[1]["checks"])
        self.assertNotIn("<script src", page)

    def test_polygon_batch(self):
        poly = {"id": "triangle", "xy": [[0, 0], [4, 0], [0, 3]]}
        with TemporaryDirectory() as work:
            path = Path(work)/"batch.json"
            path.write_text(json.dumps([poly, dict(poly, id="</script>")]))
            page = report.render([path])
        raw = page.split("const records=", 1)[1].split(";\n", 1)[0]
        self.assertNotIn("<", raw)
        a, b = json.loads(raw)
        self.assertEqual(a["name"], "triangle")
        self.assertEqual(len(b["report"]["squares"]), 2)
        self.assertEqual(len(a["paths"]["P"]), 4)

    def test_limit(self):
        with self.assertRaises(ValueError):
            report.render([Path(__file__).parent/"examples/winding.json"], limit=2)
