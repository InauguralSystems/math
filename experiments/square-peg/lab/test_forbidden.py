"""Proof draft A104 / L127. Checks of the two radial obstructions."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from forbidden import _criteria, _cuts, _dot_sign, _points, check


DEMO = json.loads((Path(__file__).parent / "examples/forbidden.json").read_text())
SQUARE = [[0, 0], [1, 0], [1, 1], [0, 1]]


class AngleTests(unittest.TestCase):
    def test_alternating(self):
        r = check(DEMO)
        self.assertEqual(r["status"], "Proof draft")
        self.assertEqual(r["no_acute"], [3, 9])
        self.assertEqual(r["no_obtuse"], [0, 6])
        self.assertEqual(r["criteria"]["alternating"], [3, 6, 9, 0])
        self.assertEqual(r["marks"][1]["max_squared"], F(401, 100))

    def test_reverse(self):
        p = DEMO["polygon"]
        rev = check(dict(xy=[p[0], *p[:0:-1]], vertices=[9, 6, 3, 0, 3]))
        self.assertEqual(rev["orientation"], "cw")
        self.assertEqual(rev["criteria"], check(DEMO)["criteria"])

    def test_radius_cut_and_overlaps(self):
        # At a square corner two incident edges coincide after a quarter
        # turn. Acute pairs exist only beyond the radial cutoff.
        r = check(dict(xy=SQUARE+[SQUARE[0]]))
        self.assertEqual(r["no_acute"], r["no_obtuse"])
        self.assertEqual(r["no_acute"], list(range(4)))
        self.assertTrue(all(not m["pair_witnesses"] for m in r["marks"]))
        self.assertEqual(r["criteria"]["three_each"], [[0, 1, 2]]*2)
        self.assertEqual(r["criteria"]["local_graphs"], [0, 0])

    def test_rectangle(self):
        r = check(dict(polygon=[[0, 0], [2, 0], [2, 1], [0, 1]]))
        self.assertEqual(r["no_acute"], [])
        self.assertEqual(r["no_obtuse"], list(range(4)))
        self.assertEqual(r["criteria"], {})
        w = r["marks"][0]["pair_witnesses"]["acute"]
        self.assertEqual(w["squared_radius"], F(7, 4))
        self.assertEqual(w["dot_sign"], 1)

    def test_exact_sign(self):
        # (sqrt(2),1) dot (sqrt(8), -4) cancels in two different presentations.
        a = (0, 1), (1, 0), 2
        for n in (-1, 0, 1):
            b = (0, -4+F(n, 10**50)), (1, 0), 8
            self.assertEqual(_dot_sign(a, b), n)
            self.assertEqual(_dot_sign(b, a), n)

    def test_critical_values(self):
        # An interior quarter-turn contact at (1,2) and (-2,1).
        edges = [((1, 0), (0, 3)), ((-2, 0), (0, 3))]
        self.assertIn(5, _cuts(edges, 13))
        self.assertIn(4, _cuts([((2, -1), (0, 2))], 5))
        self.assertEqual(len(list(_points([((2, -1), (0, 2))], 4))), 1)
        self.assertEqual(len(list(_points([((2, -1), (0, 2))], 5))), 1)

    def test_criteria(self):
        self.assertNotIn("alternating", _criteria([0, 1], [2, 3]))
        self.assertNotIn("alternating", _criteria([0, 2], [0, 1, 2]))
        self.assertEqual(_criteria([1, 3], [0, 2])["alternating"], [1, 2, 3, 0])

    def test_bad_input(self):
        for indices in ([-1], [4], [False], [], ["1"], None):
            with self.assertRaises(ValueError):
                check(dict(xy=SQUARE, vertices=indices))
        with self.assertRaises(ValueError):
            check(dict(xy=[[0, 0], [1, 1], [0, 1], [1, 0]]))


if __name__ == "__main__":
    unittest.main()
