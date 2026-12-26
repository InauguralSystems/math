"""Proof draft A143. Signed coverage and multiplicity by exact vertical slabs."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from pairarea import _area, _histogram, _input, _pieces, check


class PairAreaTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"pairarea.json").read_text())
        cls.ref = check(cls.data, True)

    def test_three_labels(self):
        self.assertEqual(self.ref["pocket"], F(36233, 2))
        self.assertEqual(self.ref["interior"], F(218489, 2))
        self.assertEqual([x["pair"] for x in self.ref["labels"]], [(-1, 0), (0, -1), (0, 0)])
        for row in self.ref["labels"]:
            for key in ("mass", "signed", "positive", "negative"):
                self.assertEqual(row["P"][key], row["R"][key])
            for key in "PR":
                report = row[key]
                for name, sign in [("positive", 1), ("negative", -1)]:
                    value = sum(z["area"]*((z["sheets"]+sign*z["degree"])//2)
                                for z in report["coverage"])
                    self.assertEqual(value, report[name])

    def test_different_overlap(self):
        row = self.ref["labels"][1]
        p, r = row["P"], row["R"]
        self.assertGreater(p["area"], 2*r["area"])
        self.assertEqual((p["peak"], r["peak"]), (2, 4))
        self.assertEqual(r["absolute_degree"], -r["signed"])
        self.assertGreater(p["absolute_degree"], 100*r["absolute_degree"])
        self.assertTrue(12454 < r["positive"] < 12455)
        self.assertTrue(12525 < r["negative"] < 12526)

    def test_sign_on_every_piece(self):
        signs = set()
        for _, left, right in _pieces(*_input(self.data)):
            self.assertEqual(_area(left), _area(right))
            self.assertTrue(_area(left))
            signs.add(_area(left) > 0)
        self.assertEqual(signs, {True, False})

    def test_reindex(self):
        p = self.data["polygon"]
        self.assertEqual(check(dict(polygon=p[3:]+p[:3], gap=[1, 4]), True), self.ref)

    def test_rational_similarity(self):
        scaled = [[str(F(2-y, 11)), str(F(x-3, 11))] for x, y in self.data["polygon"]]
        small = check(dict(self.data, polygon=scaled), True)
        for a, b in zip(small["labels"], self.ref["labels"], strict=True):
            self.assertEqual(a["pair"], b["pair"])
            for key in "PR":
                for z in a[key]["coverage"]:
                    z["area"] *= 121
                self.assertEqual(a[key]["coverage"], b[key]["coverage"])

    def test_crossed_triangles_and_opposite_sheets(self):
        lower = [(F(0), F(0)), (F(2), F(0)), (F(2), F(2))]
        upper = [(F(0), F(2)), (F(2), F(2)), (F(2), F(0))]
        self.assertEqual(_histogram([lower, upper]), {(1, 1): 1, (1, -1): 1, (2, 0): 1})
        self.assertEqual(_histogram([lower, lower[::-1]]), {(2, 0): 2})

    def test_inputs(self):
        for item in [dict(gap=[1, 4]), dict(gap=[1, 2.5]), dict(gap=None),
                     dict(polygon=self.data["polygon"][::-1])]:
            with self.assertRaises(ValueError):
                check(dict(self.data, **item))


if __name__ == "__main__":
    unittest.main()
