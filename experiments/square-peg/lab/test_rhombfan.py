"""Proof draft A157. Signed counts on seven paths of trapezoids."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from fourgood import _all_good, _corrections
from itinerary import Irregular
from rhombfan import check
from rootcuts import Poly
from sidefan import check as rectangles


class RhombFanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"rhombfan.json").read_text())
        cls.rows = check(cls.data, True)["rows"]
        cls.poly = [tuple(map(F, p)) for p in cls.data["polygon"]]
        cls.poly.append(cls.poly[0])

    def test_seven_paths(self):
        self.assertEqual([r["predicted"] for r in self.rows], [0, 1, 0, 1, 1, 1, 1])
        self.assertEqual([p["contacts"] for p in self.rows[5]["probes"]], [7, 5, 7, 5, 9, 7, 5])
        self.assertEqual([p["contacts"] for p in self.rows[6]["probes"]], [1, 1, 13, 13, 15, 13, 9])
        for r in self.rows:
            for p in r["probes"]:
                self.assertEqual(sum(h["sign"] for h in p["hits"]), r["predicted"])

    def test_independent_rectangle_solver(self):
        old = rectangles(dict(self.data, directions=[[0, 1]]), True)["readings"]
        for row, other in zip(self.rows, old):
            direct = [h["sign"] for h in row["probes"][4]["hits"]]
            compare = [-h["sign"] for h in other["probes"][0]["hits"]
                       if _all_good(self.poly, h["clocks"])]
            self.assertEqual(sorted(direct), sorted(compare))

    def test_isolation(self):
        for row in self.rows:
            for p in row["probes"]:
                for hit in p["hits"]:
                    q = Poly(hit["coefficients"])
                    a, b = hit["interval"]
                    self.assertTrue(0 < a <= b < 1)
                    if a == b:
                        self.assertEqual(q(a), 0)
                    else:
                        self.assertLess(q(a)*q(b), 0)

    def test_near_square(self):
        cut = min(x["gap"] for o in _corrections(self.data, self.poly) for x in o["labels"])
        with self.assertRaises(Irregular):
            check(dict(self.data, gaps=[str(cut)]))
        eps = F(1, 10**18)
        a, b = check(dict(self.data, gaps=[str(cut-eps), str(cut+eps)]))["rows"]
        self.assertEqual((a["predicted"], b["predicted"]), (0, 1))

    def test_invalid_gap(self):
        for gaps in ([], [0], [6], [0.5]):
            with self.assertRaises(ValueError):
                check(dict(self.data, gaps=gaps))


if __name__ == "__main__":
    unittest.main()
