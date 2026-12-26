"""Proof draft A141. Strict aperture, including exact equality and degenerate rays."""
from fractions import Fraction as F
from itertools import combinations
import json
import math
from pathlib import Path
import unittest

from cornercone import check


class CornerConeTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"cornercone.json").read_text())

    def test_strict_equality_and_reverse(self):
        result = check(self.data, True)
        self.assertFalse(result["all_supplied_bounds_pass"])
        rows = result["corners"]
        self.assertEqual([r["drop_vs_two"] for r in rows], [-1, 0, 1])
        self.assertEqual([r["passes"] for r in rows], [True, False, False])
        self.assertEqual([r["cot_smaller_width"] for r in rows], [F(99, 20), F(9, 2), F(4)])
        self.assertEqual(rows[0]["cot_gap"], F(15, 8))

    def test_invariance(self):
        rows = self.data["corners"]
        transformed = [[[str(F(-x, i)), str(F(y, i))]
                        for i, (x, y) in enumerate(reversed(row), 1)] for row in rows]
        self.assertEqual(check(self.data, True), check(dict(corners=transformed), True))

    def test_single_rays_and_half_turn(self):
        cases = [[[1, 0], [3, 0], [-1, 0], [-7, 0]], [[1, 0], [1, 1], [0, 1], [0, 2]]]
        self.assertTrue(check(dict(corners=cases))["all_supplied_bounds_pass"])

    def test_touch_or_overlap(self):
        cases = [[[1, 0], [1, 2], [2, 4], [0, 1]], [[1, 0], [0, 1], [2, 1], [-1, 0]]]
        for row in check(dict(corners=cases))["corners"]:
            self.assertFalse(row["passes"])
            self.assertNotIn("drop_vs_two", row)

    def test_one_unit_at_forty_digits(self):
        k = 10**40
        rows = [self.data["corners"][1][:3]+[[-42*k+4*i, 19*k-3*i]] for i in (-1, 0, 1)]
        self.assertEqual([r["drop_vs_two"] for r in check(dict(corners=rows))["corners"]],
                         [-1, 0, 1])

    def test_trigonometric_cross_check(self):
        rays = [[1, 0]]+[[i, 2] for i in range(6, -7, -1)]+[[-1, 0]]
        for bounds in combinations(rays, 4):
            a, b, c, d = (math.atan2(y, x) for x, y in bounds)
            half, m = (c-b)/2, min(b-a, d-c)
            drop = 1/math.tan(half)-1/math.tan(half+m)
            exact, = check(dict(corners=[list(bounds)]))["corners"]
            sign = 0 if abs(drop-2) < 1e-9 else (1 if drop > 2 else -1)
            self.assertEqual(exact["drop_vs_two"], sign)

    def test_bad_bounds(self):
        for ray in ([0, 0], [1, -1], [True, 1], [0.5, 1], ["5/0", 1], [0, 1], [-1, 0]):
            with self.assertRaises(ValueError):
                check(dict(corners=[[ray, [1, 0], [0, 1], [-1, 0]]]))
        for value in (None, [], [7], [[[0, 1]]]):
            with self.assertRaises(ValueError):
                check(dict(corners=value))


if __name__ == "__main__":
    unittest.main()
