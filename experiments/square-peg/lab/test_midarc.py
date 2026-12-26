"""Proof draft A158. Marking the open arc between the two far vertices."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from midarc import _inside_clock, _nearest, check


class MidArcTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"midarc.json").read_text())
        cls.rows = check(cls.data, True)["rows"]

    def test_three_cuts(self):
        self.assertEqual([[p["angular_degree"] for p in r["readings"]] for r in self.rows],
                         [[1, 0, 0], [0, 0, 0], [0, 1, 0],
                          [0, 0, 0], [0, 0, 0], [0, 0, 1]])
        for row in self.rows:
            for p in row["readings"]:
                self.assertEqual(sum(h["sign"] for h in p["contacts"]), sum(p["square_signs"]))

    def test_nonempty_zero(self):
        for p in self.rows[4]["readings"]:
            self.assertEqual(sorted(p["square_signs"]), [-1, 1])
            self.assertEqual(sorted(h["sign"] for h in p["contacts"]), [-1, 1])

    def test_tied_nearest(self):
        poly = [tuple(map(F, z)) for z in [(0, 0), (4, 0), (4, 4), (0, 4), (0, 0)]]
        self.assertEqual(_nearest(poly, (2, 2)), (4, [F(i, 2) for i in (1, 3, 5, 7)]))
        self.assertEqual(_nearest(poly, (1, 1)), (1, [F(1, 4), F(15, 4)]))

    def test_wrapped_clock(self):
        poly = [tuple(map(F, z)) for z in [(0, 0), (4, 0), (4, 4), (0, 4), (0, 0)]]
        for scale in (-3, 2):
            pts = [(0, 0), (0, 2*scale), (2*scale, 0), (0, 0)]

            def inside(x):
                return _inside_clock(poly, (2, 3, 4, 5), pts, F(scale),
                                     lambda z: (z > 0)-(z < 0), x)

            self.assertTrue(inside(F(0)))
            self.assertTrue(inside(F(15, 4)))
            self.assertTrue(inside(F(1, 4)))
            self.assertFalse(inside(F(1, 2)))
            self.assertFalse(inside(F(7, 2)))
            self.assertFalse(inside(F(3)))

    def test_exterior(self):
        for x in ([], [[0, 0]], [[484, 532]]):
            with self.assertRaises(ValueError):
                check(dict(self.data, observers=x))


if __name__ == "__main__":
    unittest.main()
