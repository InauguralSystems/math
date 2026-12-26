"""Proof draft A148. Lifted headings, square corrections and exact crossings."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from endpoint import cross, sub
from itinerary import Irregular, _at
from raysweep import _above, _chart, check


class RaySweepTest(unittest.TestCase):
    def setUp(self):
        self.examples = Path(__file__).parent/"examples"
        self.data = json.loads((self.examples/"raysweep.json").read_text())

    def test_four_jumps(self):
        out = check(self.data, True)
        self.assertEqual(out["selected_squares"], 4)
        self.assertEqual([r["degrees"][0]["direct"] for r in out["rays"]],
                         [0, 0, 1, 1, 0, -1, 0, 0, 0])
        self.assertEqual([s["sign"] for s in out["squares"]], [1, -1, -1, 1])
        self.assertEqual({s["turns"] for s in out["squares"]}, {0})

    def test_two_sides_of_each_jump(self):
        rays = []
        squares = check(self.data, True)["squares"]
        for row in squares:
            x, y = row["vector"]
            for eps in [F(-1, 10**36), F(1, 10**36)]:
                rays.append([str(x-eps*y), str(y+eps*x)])
        out = check(dict(self.data, rays=rays))
        values = [r["degrees"][0]["direct"] for r in out["rays"]]
        for row, a, b in zip(squares, values[::2], values[1::2]):
            self.assertEqual(a-b, row["sign"])

    def test_interval_of_rays(self):
        rays = [[-50, t] for t in range(38, 88)]
        poly, _ = _chart(self.data)
        out = check(dict(self.data, rays=rays), True)
        for row in out["rays"]:
            for hit in row["hits"]:
                s, q, r = [_at(poly, t) for t in hit["clocks"]]
                v = sub(hit["p"], r)
                self.assertEqual(cross(row["ray"], v), 0)
                self.assertEqual(sub(s, q), v)
                self.assertEqual(sub(q, r), (-v[1], v[0]))

    def test_endpoint_terms_cancel(self):
        data = json.loads((self.examples/"lidjump.json").read_text())
        data["rays"] = [[1000, 1], [-1, -1000]]
        out = check(data, True)
        self.assertEqual(out["selected_squares"], 4)
        self.assertEqual({z["turns"] for z in out["squares"]}, {0, -1})
        for row in out["rays"]:
            value, = row["degrees"]
            self.assertEqual(value["direct"], 0)
            self.assertEqual(value["endpoint_A"], -1)
            self.assertEqual(value["endpoint_B"], -1)

    def test_reindex_and_rotate(self):
        pts = self.data["polygon"]
        other = dict(self.data, polygon=[[3*x-4*y+1, 4*x+3*y-2] for x, y in pts[4:]+pts[:4]],
                     gap=[0, 3])
        self.assertEqual(check(self.data, True)["rays"], check(other, True)["rays"])

    def test_angle_order(self):
        self.assertTrue(_above((-1, 0), 0, (0, 1)))
        self.assertTrue(_above((1, 0), 1, (0, -1)))
        self.assertFalse(_above((1, -1), -1, (1, 0)))
        self.assertFalse(_above((1, 0), 0, (0, -1)))
        with self.assertRaises(Irregular):
            _above((-1, 0), 0, (-5, 0))

    def test_invalid(self):
        for values in (None, [], [[1, -1]], [[0, 0]], [[True, 1]], [["1/0", 0]]):
            with self.assertRaises(ValueError):
                check(dict(self.data, rays=values))


if __name__ == "__main__":
    unittest.main()
