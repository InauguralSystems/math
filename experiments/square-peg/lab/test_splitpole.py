"""Proof draft A110. Signed two-angle comparison and its algebraic limits."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

import outside
from splitpole import check, _controls, _key


DEMO = json.loads((Path(__file__).parent/"examples"/"splitpole.json").read_text())


class TwoWindings(unittest.TestCase):
    def test_controls(self):
        controls = _controls()
        self.assertEqual([v["passes"] for v in controls], [True, False, True])
        self.assertEqual([(v["S"], v["signed"]["D"]) for v in controls],
                         [(1, 0), (0, -1), (0, 1)])
        self.assertEqual([v["D_out"] for v in controls], [0, 0, 0])
        self.assertEqual(controls[1]["signed"]["exterior_bad"], 0)
        self.assertEqual([len(controls[1]["failed_coefficients"][k]) for k in "xzy"], [0, 4, 4])

    def test_counts(self):
        r = check(DEMO, True)
        self.assertTrue(r["regular"])
        self.assertEqual(r["signed"], dict(D=2, K=1, exterior_good=-2, exterior_bad=2,
                                           nonzero_sum=1, cancellation=1))
        self.assertEqual(set(r["tables"]), set("xzy"))
        for cells in r["tables"].values():
            self.assertTrue(cells)
            for cell in cells:
                self.assertEqual(cell["exterior"], cell["interior"])
        self.assertEqual([(v["h"], v["j"], v["entry"]) for v in r["exterior_diagonal"]
                          if v["h"] or v["j"]], [(0, -1, 1), (1, -1, 1)])

    def test_same_interval(self):
        r = check(DEMO, True)
        start, = [v for v in r["exterior_diagonal"] if v["times"] == [F(114, 13), F(57, 13), 0]]
        end, = [v for v in r["interior_diagonal"] if v["times"] == [0, F(15, 2), F(19, 2)]]
        for v in (start, end):
            self.assertEqual(_key(v, "y"), (1, -1, 1, 0))
            self.assertEqual((v["leg"], v["entry"]), (3, 1))
        self.assertFalse(end["P_ok"])
        self.assertEqual(end["t"], 0)

    def test_other_loops(self):
        for supports, counts in [([0, 2, 11], (0, 1)), ([0, 3, 4], (0, 0)), ([0, 4, 11], (2, 1))]:
            data = dict(DEMO, supports=supports)
            r = check(data)
            s = r["signed"]
            self.assertEqual((s["D"], s["K"]), counts)
            self.assertEqual(s["nonzero_sum"], -outside.check(data)["signed"]["J"])
            self.assertNotIn("tables", r)

    def test_rotation_and_clock(self):
        p = DEMO["polygon"]
        q = [[F(5-2*y, 3), F(3+2*x, 3)] for x, y in p[4:]+p[:4]]
        self.assertEqual(check(DEMO), check(dict(polygon=q, supports=[7, 8, 11])))

    def test_square_or_bad_indices(self):
        r = check(dict(xy=[[0, 0], [1, 0], [1, 1], [0, 1]], supports=[0, 1, 2]))
        self.assertFalse(r["regular"])
        self.assertNotIn("signed", r)
        with self.assertRaises(ValueError):
            check(dict(DEMO, supports=[0, 5, 11]))
