"""Proof draft A166. Action through horizontal turns and flat root cells."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from cuspaction import _area, check
from cuspray import _banks


class CuspActionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"cuspaction.json").read_text())
        cls.rows = check(cls.data, True)["rows"]

    def test_backtracking(self):
        self.assertEqual([r["reversed_edges"] for r in self.rows], [2, 2, 6, 2])
        self.assertEqual([r["edges"] for r in self.rows], [13, 5, 12, 11])

    def test_equal_product(self):
        row = self.rows[1]
        self.assertEqual((row["lower"], row["upper"]), (F(1, 2), 2))
        p, = [v for v in row["points"] if v["record"] and v["gap"] > 0]
        self.assertEqual((p["s"], p["action"], p["bound"]), (8, F(170, 3), F(242, 45)))

    def test_zero_bound(self):
        row = self.rows[-1]
        self.assertEqual(row["flat_cells"], 2)
        self.assertTrue(any(p["gap"] > 0 and p["record"] and p["bound"] == 0
                            and p["action"] == 4 for p in row["points"]))

    def test_interval_reversal(self):
        rows = _banks(self.data["cases"][-1])
        self.assertEqual(_area(rows, 2, F(7), F(4)), F(-25, 2))

    def test_all_records(self):
        self.assertEqual([r["strict_records"] for r in self.rows], [7, 1, 1, 2])
        for r in self.rows:
            for p in r["points"]:
                if p["gap"] > 0 and p["record"]:
                    self.assertGreater(p["action"], p["bound"])

    def test_reject_excess_product(self):
        with self.assertRaisesRegex(ValueError, "product"):
            check(dict(cases=[dict(banks=[[0, 0, 0], [4, 3, 6]])]))


if __name__ == "__main__":
    unittest.main()
