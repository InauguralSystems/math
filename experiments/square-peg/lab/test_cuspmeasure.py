"""Proof draft A165. Equal pullbacks, flat cells and reversed area."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from cuspmeasure import check


class CuspMeasureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = json.loads((Path(__file__).parent/"examples"/"cuspmeasure.json").read_text())["cases"]
        cls.rows = check(dict(cases=cls.cases), True)["rows"]

    def test_areas_and_moments(self):
        for row, area, moment in zip(self.rows, [33, F(51, 2), 36], [192, F(761, 6), 176]):
            self.assertEqual(row["masses"], [area]*2)
            self.assertEqual(row["moments"], [moment]*2)

    def test_ordered_slopes(self):
        # A drop from 2/3 to -1 is allowed, reversing those slopes is not.
        row = self.rows[0]
        self.assertEqual(row["min_J"], 0)
        self.assertEqual(row["signed_common"], F(2256, 103))
        cells = {(p["x"], p["X"]): p["jacobian"] for p in row["patches"]}
        self.assertEqual(cells[2, 1], 2)
        self.assertNotIn((1, 2), cells)

    def test_exact_critical_pair(self):
        row = self.rows[1]
        self.assertEqual([(p["x"], p["X"]) for p in row["patches"]
                          if not p["jacobian"]], [(2, 1)])
        self.assertGreater(row["signed_shift"], 0)

    def test_signed_cancellation(self):
        self.assertEqual(self.rows[2]["min_J"], -2)
        self.assertEqual(self.rows[2]["negative_mass"], [24, 12])

    def test_subdivision(self):
        rows = self.cases[1]["banks"]
        split = rows[:2]+[[4, "-1/2", "5/2"]]+rows[2:]
        refined = check(dict(cases=[dict(banks=split)]))["rows"][0]
        for key in ("area", "moment", "signed_shift", "signed_common", "negative_mass"):
            self.assertEqual(refined[key], self.rows[1][key])

    def test_reject_steep_graph(self):
        with self.assertRaisesRegex(ValueError, "1-Lipschitz"):
            check(dict(cases=[dict(banks=[[0, 0, 0], [2, -3, 1]])]))


if __name__ == "__main__":
    unittest.main()
