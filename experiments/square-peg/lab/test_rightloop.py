"""Proof draft A76 / L99."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

import rightloop as r


class InteriorTurn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent / "examples/rightloop.json").read_text())
        cls.report = r.check(cls.data)

    def test_signed_cancellation_hides_obstruction(self):
        self.assertTrue(self.report["violated"])
        self.assertEqual(sorted(row["y"] for row in self.report["nonzero_diagonal"]), [-1, 1])
        self.assertFalse(self.report["unpaired_legs"])

    def test_exact_witness(self):
        row = self.report["loop"]
        self.assertEqual(row["winding_gcd"], 1)
        self.assertGreater(row["clearance_squared"], 0)
        poly = [tuple(map(F, p)) for p in self.data["polygon"]]
        poly.append(poly[0])
        path = [v[:] for v in row["sample"]]
        self.assertTrue(r.verify(poly, path[::-1]))
        self.assertFalse(r.verify(poly, path+path[::-1]))
        path[1][3] += F(1, 1000)
        self.assertFalse(r.verify(poly, path))

    def test_no_loop(self):
        result = r.check(dict(polygon=[[0, 0], [3, 0], [0, 3]], gap="1/2"))
        self.assertFalse(result["applied"])
        self.assertFalse(result["loop"]["winding_gcd"])

    def test_irregular(self):
        result = r.check(dict(self.data, gap="2/5"))
        self.assertTrue(result["loop"]["winding_gcd"])
        self.assertFalse(result["applied"])
        self.assertIn("reason", result)

    def test_signed_formal_rows(self):
        rows = []
        for i, w in enumerate([(0, 0, 0, 0), (0, 0, 1, -2), (-1, -3, 0, 0)]):
            for key in ("x", "z"):
                rows.append(dict(component=i, labels=(0,)*6, gap=key,
                                 x_defects=w, entry=-1 if key == "x" else 1))
        self.assertFalse(r.audit(rows)["violated"])
        self.assertTrue(r.audit(rows[:-2])["violated"])
        rows[4]["x_defects"] = (0, 0, -1, 3)
        self.assertTrue(r.audit(rows)["unexpected"])


if __name__ == "__main__":
    unittest.main()
