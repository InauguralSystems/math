"""Proof draft A146. Angular overlap, threshold equality and exact signs."""
from itertools import combinations_with_replacement
import json
import math
from pathlib import Path
import unittest

from spanjoin import check


class SpanJoinTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"spanjoin.json").read_text())

    def test_thresholds(self):
        rows = check(self.data, True)["corners"]
        self.assertEqual([z["threshold_vs_width"] for z in rows],
                         [[1, -1], [0, 0], [0, 0], [1, 0], [0, 0], [1, -1]])
        self.assertEqual(rows[0]["threshold"], (3, 1))
        self.assertEqual(rows[4]["threshold"], (0, 2))

    def test_trigonometry(self):
        rays = [[1, 0]]+[[x, 3] for x in range(6, -4, -1)]
        for a, e, f, d in combinations_with_replacement(rays, 4):
            for b, c in [(e, f), (f, e)]:
                row = [a, b, c, d]
                angles = [math.atan2(y, x) for x, y in row]
                low, out, inc, high = angles
                w = high-low
                if w <= math.pi/2:
                    g = math.atan(math.sin(w)**2/(1+math.sin(w)*math.cos(w)))
                else:
                    g = w-math.pi/4
                actual, = check(dict(corners=[row]), True)["corners"]
                for diff, sign in zip((g-(out-low), g-(high-inc)), actual["threshold_vs_width"]):
                    self.assertEqual(sign, 0 if abs(diff) < 1e-12 else (1 if diff > 0 else -1))

    def test_exchange_and_scale(self):
        corners = self.data["corners"]
        other = [[[str(-x*i), str(y*i)] for i, (x, y) in enumerate(reversed(row), 1)]
                 for row in corners]
        for a, b in zip(check(self.data)["corners"], check(dict(corners=other))["corners"]):
            self.assertEqual(a["incoming"], b["outgoing"])
            self.assertEqual(a["outgoing"], b["incoming"])

    def test_strict_to_forty_places(self):
        k = 10**40
        a, _, c, d = self.data["corners"][1]
        rows = [[a, [3*k+i, k], c, d] for i in (-1, 0, 1)]
        self.assertEqual([r["passes"] for r in check(dict(corners=rows))["corners"]],
                         [False, False, True])

    def test_tangent_and_identical_rays(self):
        a, _, _, d = self.data["corners"][0]
        rows = [[a, a, a, a], [a, a, a, d], [a, d, d, d]]
        self.assertEqual([r["passes"] for r in check(dict(corners=rows))["corners"]],
                         [False, True, True])

    def test_invalid(self):
        a, b, c, d = self.data["corners"][0]
        for row in ([a], [d, b, c, a], [a, b, c, [-2, 1]], [a, d, c, b],
                    [c, b, a, d], [a, b, [True, 0], d], [a, [0, 0], c, d]):
            with self.assertRaises(ValueError):
                check(dict(corners=[row]))


if __name__ == "__main__":
    unittest.main()
