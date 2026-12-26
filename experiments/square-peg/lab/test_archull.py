"""Proof draft A136. Quadratic sign cells, strict interiors and cyclic order."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from archull import _inside, _samples, check
from search import search


class ArcHullTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"archull.json").read_text())

    def test_fixture_and_cyclic_witness(self):
        out = check(self.data, True)
        self.assertTrue(out["certifies_cyclic_square"])
        self.assertEqual((out["edges"], out["intervals"]), (22, 30))
        self.assertEqual(sorted(item["edge"] for item in out["sweeps"]), sorted(list(range(11))*2))
        rows = [r for r in search(self.data)["squares"] if F(r["side_squared"]) == F(21, 8)**2]
        row, = rows
        t = [edge+F(u) for edge, u in zip(row["segments"], row["parameters"])]
        self.assertTrue(0 < t[2] < t[0] < 4 < 7 < t[3] < t[1] < 8)

    def test_exact_quadratic_partition(self):
        # Distinguish three very close irrational roots and one rational.
        d = F(1, 10**40)
        polys = [(F(1), F(0), -F(1, 2)+k*d) for k in (-1, 0, 1)]
        polys += [(F(2), F(0), F(-1)), (F(0), F(1), -F(1, 2))]
        pts = _samples(polys)
        self.assertEqual(len(pts), 5)
        self.assertTrue(0 < pts[0] < F(1, 2) < pts[1] < pts[-1] < 1)
        for j, t in enumerate(pts[1:]):
            self.assertEqual(sum(t*t+c > 0 for _, _, c in polys[:3]), j)

    def test_alternatives_may_switch(self):
        out = check(dict(polygon=[[0, 0], [1, 0], [1, 1], [0, 1]], marks=[0, 1, 2]))
        self.assertTrue(out["certifies_cyclic_square"])
        self.assertFalse(_inside([(0, 0), (2, 0), (1, 1)], (1, 0)))
        self.assertFalse(_inside([(0, 0), (2, 0)], (1, 0)))

    def test_two_strict_corners(self):
        data = dict(polygon=[[-120, 0], [-80, 60], [-2, 60], [-5, 40], [-60, 38], [-60, 5],
                             [0, 0], [-1, 10], [0, 20], [0, 120], [-120, 120]],
                    marks=[0, 6, 8, 9, 10])
        result = check(data)
        self.assertFalse(result["certifies_cyclic_square"])
        self.assertEqual(result["failed_edges"], 2)
        bad = result["first_violation"]["violation"]
        self.assertTrue(all(_inside(bad["hull"], z) for z in bad["square"][1:3]))

    def test_shift_origin_and_scale(self):
        poly = self.data["polygon"]
        data = dict(polygon=[[str(F(y, 7)), str(-F(x, 7))] for x, y in poly[1:]+poly[:1]],
                    marks=sorted((i-1) % len(poly) for i in self.data["marks"]))
        self.assertEqual(check(data)["intervals"], check(self.data)["intervals"])

    def test_invalid_input(self):
        for marks in (None, [0, 1], [0, 1, 1], [0, 4, 3], [True, 2, 5], [-1, 1, 2], [0, 4, 11]):
            with self.assertRaises(ValueError):
                check(dict(self.data, marks=marks))
        with self.assertRaises(ValueError):
            check(dict(self.data, polygon=self.data["polygon"][::-1]))


if __name__ == "__main__":
    unittest.main()
