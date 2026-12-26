"""Proof draft A120 / L143. Exact tests for conformal triangle counts."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from thirdtime import check, _terms, _norm, _mul, I
from endpoint import point


DEMO = json.loads((Path(__file__).parent/"examples"/"thirdtime.json").read_text())


class ThirdTimeTests(unittest.TestCase):
    def test_confocal(self):
        result = check(DEMO)
        self.assertTrue(result["certified"])
        self.assertEqual((result["family"], result["roots_per_time"]), ("exterior", 2))
        self.assertEqual([row["positive_depth_roots"] for row in result["cuts"]], [2, 0])
        self.assertEqual(result["square_degree"], 2)
        a = point(DEMO["side"])
        # At the central time the square has Y opposite R and H opposite X.
        u, v = _terms(a, (-1, 0), -1, point(DEMO["coefficient"]))
        self.assertEqual(_norm(u)/_norm(v), F(4, 9))  # rho^2 = 3/2
        for row in result["cuts"]:
            u, v = _terms(a, row["rotation"], -1, point(DEMO["coefficient"]))
            self.assertEqual(_mul(v, row["power"]), tuple(-x for x in u))

    def test_both_signs_and_sides(self):
        r = check(dict(DEMO, exponent=2, coefficient=["9/20", 0], side=["5/13", "12/13"],
                       start=["-3/5", "4/5"], end=["-12/13", "5/13"]))
        self.assertEqual((r["family"], r["square_degree"]), ("interior", -1))
        self.assertEqual([v["inside"] for v in r["cuts"]], [False, True])
        r = check(dict(DEMO, exponent=2, coefficient=["9/20", 0], start=[-1, 0], end=["-3/5", "-4/5"]))
        self.assertEqual(r["square_degree"], 1)
        r = check(dict(DEMO, exponent=-2, coefficient=[0, "7/20"], side=["3/5", "4/5"],
                       start=["-3/5", "4/5"], end=["-12/13", "5/13"]))
        self.assertEqual((r["labelled_lower_bound"], r["square_degree"]), (3, 3))

    def test_additivity(self):
        middle = ["-399/401", "-40/401"]
        left, right = check(dict(DEMO, end=middle)), check(dict(DEMO, start=middle))
        self.assertEqual(left["cuts"][-1], right["cuts"][0])
        self.assertEqual((left["square_degree"], right["square_degree"]), (2, 0))

    def test_no_false_certificate(self):
        for update in (dict(start=[-1, 0]), dict(coefficient=["1/6", 0])):
            r = check(dict(DEMO, **update))
            self.assertFalse(r["certified"])
            self.assertNotIn("square_degree", r)

    def test_invalid(self):
        for change in (dict(exponent=True), dict(exponent=0), dict(exponent=1), dict(exponent=-2),
                       dict(coefficient=[0, 0]), dict(side=I), dict(side=[1, 1]),
                       dict(side=[-1, 0]), dict(start=DEMO["end"], end=DEMO["start"]),
                       dict(start=["3/5", "-4/5"], end=["3/5", "4/5"])):
            with self.assertRaises(ValueError):
                check(dict(DEMO, **change))


if __name__ == "__main__":
    unittest.main()
