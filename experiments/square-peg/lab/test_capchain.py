"""Proof draft A160. Accessible and inaccessible contacts, including a neck."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from capchain import check


class CapChainTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"capchain.json").read_text())
        self.neck = dict(polygon=[[-10, -6], [0, -1], [10, -6], [10, 6], [0, 1], [-10, 6]],
                         root=[-6, 0], clock=2, paths=[[[0, 0]]])

    def test_nested_wrap(self):
        rows = check(self.data, True)["gaps"]
        self.assertEqual([r["radius_squared"] for r in rows], [36, 9, F(9, 4), F(9, 16)])
        for row, k in zip(rows, (8, 4, 2, 1)):
            self.assertEqual((row["start"], row["end"]), (-F(k, 25), F(k, 25)))
            self.assertIn("slab", row["exclusions"])

    def test_diameter_tie(self):
        row, = check(self.neck, True)["gaps"]
        self.assertEqual(row["contacts"], [1, 4])
        self.assertEqual(row["radius_squared"], 1)
        self.assertFalse(row["exclusions"])

    def test_inaccessible_across_neck(self):
        with self.assertRaisesRegex(ValueError, "path interior"):
            check(dict(self.neck, paths=[[[5, 0]]]))
        with self.assertRaisesRegex(ValueError, "vertex"):
            check(dict(self.neck, paths=[[[0, 0], [5, 0]]]))

    def test_wrong_arc(self):
        with self.assertRaisesRegex(ValueError, "contains the root"):
            check(dict(self.neck, clock=0))
        with self.assertRaisesRegex(ValueError, "is a contact"):
            check(dict(self.neck, clock="4"))

    def test_order_and_multipath(self):
        with self.assertRaisesRegex(ValueError, "strictly decrease"):
            check(dict(self.data, paths=self.data["paths"][::-1]))
        row, = check(dict(self.neck, paths=[[[-4, "1/2"], [-2, 0], [0, 0]]]))["gaps"]
        self.assertEqual((row["start"], row["end"]), (1, 4))


if __name__ == "__main__":
    unittest.main()
