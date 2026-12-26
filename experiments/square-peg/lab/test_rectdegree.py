"""Proof draft A149. Signed four-edge solutions versus exterior completions."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from bridge import _defect
from endpoint import cross, dot, sub
from itinerary import _at
from rectdegree import _chart, check
from sight import _rot, _step


class RectDegreeTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"rectdegree.json").read_text())

    def test_signed_counts_and_cancellation(self):
        rows = check(self.data, True)["rays"]
        for row, total, sizes in zip(rows, [1, 0, -1], [[3, 3, 1], [2, 2, 0], [1, 1, 1]]):
            self.assertEqual([v["contacts"] for v in row["comparisons"]], sizes)
            for case in row["comparisons"]:
                self.assertEqual(case["degrees"][0]["exterior"], total)
                self.assertEqual(sum(hit["sign"] for hit in case["hits"]), total)
        hits = rows[0]["comparisons"][1]["hits"]
        self.assertEqual(len({z["a"] for z in hits}), 3)
        self.assertTrue(all(z["a"] == z["d"] > 1 for z in hits))

    def test_exact_geometry(self):
        poly, end = _chart(self.data)
        ratios = [str(F(i, 8)) for i in range(9)]
        for row in check(dict(self.data, ratios=ratios), True)["rays"]:
            for case in row["comparisons"]:
                for hit in case["hits"]:
                    p, s, q, r = clocks = hit["clocks"]
                    self.assertTrue(0 < r < end < p < len(poly)-1)
                    self.assertEqual(hit["pair"], (_defect(poly, r, p, s, None),
                                                   _defect(poly, r, s, q, None)))
                    P, S, Q, R = [_at(poly, t) for t in clocks]
                    v = sub(P, R)
                    self.assertEqual(cross(row["ray"], v), 0)
                    self.assertGreater(dot(row["ray"], v), 0)
                    a, d = hit["a"], hit["d"]
                    self.assertEqual(_step(P, _rot(v), a), S)
                    self.assertEqual(_step(R, _rot(v), d), Q)
                    self.assertGreater(a+d, 2)
                    self.assertEqual((a-1)/(a+d-2), case["ratio"])

    def test_scale_of_ray(self):
        big = 10**40
        scaled = dict(self.data, rays=[[big*x, big*y] for x, y in self.data["rays"]])
        for first, second in zip(check(self.data, True)["rays"], check(scaled, True)["rays"]):
            self.assertEqual(first["comparisons"], second["comparisons"])

    def test_both_ends(self):
        small = F(1, 10**35)
        d = dict(self.data, rays=[[-1, -10**35], [1, 0]], ratios=[str(small), str(1-small)])
        for row in check(d)["rays"]:
            self.assertEqual([item["contacts"] for item in row["comparisons"]], [0, 0])

    def test_invalid(self):
        for v in (None, [], [-1], [0.5], [True], [2], ["1/0"]):
            with self.assertRaises(ValueError):
                check(dict(self.data, ratios=v))
        for ray in ([0, -1], [1, -1], [0, 0]):
            with self.assertRaises(ValueError):
                check(dict(self.data, rays=[ray]))


if __name__ == "__main__":
    unittest.main()
