"""Proof draft A82 / L105."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from split import _cuts, _rectangle, check


class SplitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent / "examples/split.json").read_text())

    def test_two_odd_parts(self):
        r = check(self.data)
        self.assertEqual(r["choice"], "line")
        self.assertEqual(r["marks"], [0, 2, F(58, 15)])
        self.assertEqual([part["parity"] for part in r["rows"][2]["parts"]], [1, 1])
        self.assertTrue(r["excluded_by_parity"])
        other = check(dict(self.data, marks=[0, 2, "58/15"]))
        self.assertEqual(other["rows"], r["rows"])

    def test_odd_control(self):
        r = check(dict(polygon=[[0, 6], [8, 5], [2, 9], [3, 8], [2, 8]]))
        self.assertEqual(r["choice"], "bisector")
        self.assertEqual(r["parity"], 1)
        self.assertFalse(r["excluded_by_parity"])

    def test_both_diameters(self):
        p = [[0, 0], [4, -5], [10, 0], [4, 5]]
        self.assertEqual(check(dict(polygon=p))["marks"], [1, 2, 3])
        p = [[0, 0], [5, -5], [10, 0], [5, 5]]
        self.assertEqual(check(dict(polygon=p))["square"], list(map(tuple, p)))

    def test_split_square(self):
        p = [[0, 0], [7, 0], [5, 3]]
        r = check(dict(polygon=p))
        self.assertEqual(r["square"][0], (F(7, 2), F(21, 10)))
        self.assertNotIn("parity", r)


    def test_five_marks(self):
        p = [[0, 0], [6, 0], [8, 4], [4, 7], [-1, 4]]
        r = check(dict(polygon=p, marks=list(range(5))))
        self.assertEqual([row["opposite"] for row in r["rows"]],
                         [[2, 3], [3, 4], [4, 0], [0, 1], [1, 2]])
        self.assertEqual(r["parity"], 0)

    def test_overlap_and_tangent(self):
        self.assertEqual(list(_cuts((F(0), 0), (F(3), 0), [(1, 0), (2, 0)])),
                         [F(1, 3), F(2, 3)])
        self.assertEqual(_rectangle([(-1, 1), (0, 0), (1, 1)], [(-2, 0), (2, 0)]), 0)
        self.assertEqual(abs(_rectangle([(0, -1), (0, 0), (0, 1)], [(-2, 0), (2, 0)])), 1)

    def test_bad_marks(self):
        for marks in ([0, 1], [0, 1, 5], [0, 1, 1], [1, 0, 4], [0, 1, True]):
            with self.assertRaises(ValueError):
                check(dict(self.data, marks=marks))
        with self.assertRaisesRegex(ValueError, "exclusion"):
            check(dict(polygon=[[0, 0], [2, 0], [2, 2], [0, 2]], marks=[0, 1, 2]))


if __name__ == "__main__":
    unittest.main()
