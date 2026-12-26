"""Proof draft A153. Two direct degrees and independent square corrections."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from fourgood import _corrections
from itinerary import Irregular
from observerbase import check
from rootcuts import Poly, X, cuts


class RootCutTest(unittest.TestCase):
    def test_shared_and_multiple_roots(self):
        p = (2*X*X-1)*(3*X-1)
        a, b = cuts(X*p*p*(X-1))
        self.assertEqual(a.sign(3*X-1), 0)
        self.assertEqual(a.sign(2*X*X-1), -1)
        self.assertEqual(b.sign(3*X-1), 1)
        self.assertEqual(b.sign(2*X*X-1), 0)
        self.assertEqual(b.sign(2*X*X-1-F(1, 10**35)), -1)
        self.assertEqual(b.sign(2*X*X-1+F(1, 10**35)), 1)

    def test_close_rational_roots(self):
        h = X-F(1, 2)
        a, b, c = cuts(h*(h-F(1, 10**26))*(h+F(1, 10**26)))
        self.assertEqual([r.sign(h) for r in (a, b, c)], [-1, 0, 1])
        self.assertEqual(list(cuts(X*(X-1)*(X+2))), [])
        with self.assertRaises(ValueError):
            list(cuts(X-X))


class ObserverBaseTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"observerbase.json").read_text())
        cls.out = check(cls.data, True)

    def test_observer_signs(self):
        rows = self.out["observers"]
        self.assertEqual([r["direct"] for r in rows], [-1, 1, 2, 1, 0, 1, 0])
        self.assertEqual([r["contacts"] for r in rows], [5, 3, 6, 3, 2, 1, 0])
        self.assertEqual([r["containing"] for r in rows], [0, 0, 1, 2, 3, 4, 5])
        for r in rows:
            self.assertEqual(sum(h["sign"] for h in r["hits"]), r["winding_degree"])

    def test_area_signs(self):
        rows = self.out["areas"]
        self.assertEqual([r["direct"] for r in rows], [0, 1, 0])
        self.assertEqual([r["contacts"] for r in rows], [0, 1, 0])
        for r in rows:
            self.assertEqual(sum(h["sign"] for h in r["hits"]), r["predicted_degree"])

    def test_isolating_intervals(self):
        for row in self.out["areas"]+self.out["observers"]:
            for hit in row["hits"]:
                desc = hit["reciprocal_aspect"]
                a, b = desc["interval"]
                p = Poly(desc["coefficients"])
                self.assertTrue(0 < a <= b < 1)
                if a == b:
                    self.assertEqual(p(a), 0)
                else:
                    self.assertLess(p(a)*p(b), 0)

    def test_both_sides_of_smallest_square(self):
        poly = [tuple(map(F, z)) for z in self.data["polygon"]]
        poly.append(poly[0])
        area = min(o["area"] for o in _corrections(self.data, poly))
        eps = F(1, 10**22)
        data = dict(self.data, observers=[[296, 478]], areas=[str(area-eps), str(area+eps)])
        a, b = check(data)["areas"]
        self.assertEqual((a["direct"], b["direct"]), (0, 1))
        with self.assertRaises(Irregular):
            check(dict(data, areas=[str(area)]))

    def test_perturbations(self):
        for i in range(3):
            pts = [z.copy() for z in self.data["polygon"]]
            pts[i][0] += 1
            out = check(dict(self.data, polygon=pts, observers=[[413, 535]], areas=[20000]))
            self.assertEqual(out["observers"][0]["direct"], 2)
            self.assertEqual(out["areas"][0]["direct"], 1)

    def test_exterior_or_boundary(self):
        for obs in ([], [[0, 0]], [[484, 532]]):
            with self.assertRaises(ValueError):
                check(dict(self.data, observers=obs))


if __name__ == "__main__":
    unittest.main()
