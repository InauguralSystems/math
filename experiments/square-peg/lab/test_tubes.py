"""Regression tests for both uniform-tube certificates."""
from fractions import Fraction as F
import json
import unittest
from pathlib import Path

import directional as d


BOX = json.loads((Path(__file__).parent/"examples"/"box.json").read_text())


class Directions(unittest.TestCase):
    def test_closed_sectors(self):
        data = dict(BOX, error="1/5")
        self.assertEqual(d.check(data, depth=0)["status"], "inconclusive")
        result = d.check(data, include_sectors=True)
        self.assertEqual(result["side_squared_at_least"], "9/50")
        for q in range(4):
            intervals = []
            for s in result["sectors"]:
                if s["quarter_turns"] != q:
                    continue
                a, b, c, e = [F(s[key]) for key in ("lower_a","upper_b","upper_c","lower_d")]
                self.assertTrue(b <= a+e or c <= a+2*e)
                intervals.append(tuple(map(F, s["slopes"])))
            edge = -1
            for lo, hi in sorted(intervals):
                self.assertEqual(lo, edge)
                self.assertLess(lo, hi)
                edge = hi
            self.assertEqual(edge, 1)

    def test_winding(self):
        for k in (1, 2, 3):
            result = d.check(dict(BOX, polygon=BOX["polygon"][::-1]*k))
            self.assertEqual(result["winding"], -k)
            self.assertEqual(result["side_squared_at_least"], "8/25")
        self.assertEqual(d.check(dict(BOX, origin=[2, 0]))["reason"], "zero winding")

    def test_spike(self):
        result = d.check({"xy": [[-1,-1],[1,-1],[9,0],[1,1],[-1,1]]})
        self.assertEqual(result["side_squared_at_least"], "2")

    def test_clearance(self):
        pts = [tuple(map(F, t)) for t in [(1,0),(0,1),(1,0)]]
        self.assertEqual(d.distance2(pts), F(1, 2))
        self.assertEqual(d.check(dict(BOX, error="1/2"))["reason"], "tube meets observer")
        self.assertEqual(d.check(dict(BOX, error="9/20"))["reason"], "unresolved sector")
        with self.assertRaises(ValueError):
            d.check(dict(BOX, error=-1))


if __name__ == "__main__":
    unittest.main()
