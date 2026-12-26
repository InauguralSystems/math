"""Proof draft A147. Independent line and endpoint degrees, with cancellation."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from itinerary import Irregular
from lidjump import check


class LidJumpTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"lidjump.json").read_text())

    def test_shift_and_cancellation(self):
        out = check(self.data, True)
        self.assertTrue(out["equal_endpoint_degrees"])
        self.assertEqual([(r["endpoint"], r["pair"], r["sign"]) for r in out["endpoints"]],
                         [("A", (0, -1), -1), ("B", (0, -1), -1)])
        self.assertEqual([r["direct"] for r in out["comparison"]], [[0, -1, 1], [-1, 1, 0]])
        self.assertEqual([h["sign"] for h in out["hits"]], [-1, 1, -1, 1, -1, 1])
        self.assertEqual([h["position"] for h in out["hits"] if h["part"] == "lid"],
                         [F(39, 54380), F(166, 171)])

    def test_unmatched_endpoints(self):
        self.data["polygon"][8][0] = -20
        out = check(self.data)
        self.assertFalse(out["equal_endpoint_degrees"])
        self.assertEqual([r["direct"] for r in out["comparison"]], [[0, 0, 0], [-1, 1, 0]])

    def test_zero_increment_before_first_endpoint(self):
        polygon = [[0, 0], [-15, 5], [-18, 31], [11, 30], [10, 15], [30, 0],
                   [68, 40], [25, 70], [-85, 63], [-93, 9]]
        out = check(dict(polygon=polygon, gap=[0, 5]), True)
        self.assertEqual(out["endpoints"][0]["pair"], (-1, 0))
        self.assertEqual(out["comparison"][0]["direct"], [-1, None, None])
        hit, = out["hits"]
        self.assertEqual((hit["position"], hit["pair"]), (F(-167, 1146), (0, 0)))

    def test_wrap_and_similarity(self):
        base = check(self.data, True)
        pts = self.data["polygon"]
        moved = [[str(F(3*x-4*y+1, 7)), str(F(4*x+3*y-5, 7))]
                 for x, y in (map(F, p) for p in pts[5:]+pts[:5])]
        after = check(dict(polygon=moved, gap=[13, 8]), True)
        self.assertEqual(after["comparison"], base["comparison"])
        self.assertEqual(after["hits"], base["hits"])

    def test_empty(self):
        data = json.loads((Path(__file__).parent/"examples"/"pairarea.json").read_text())
        out = check(data)
        self.assertEqual(out["contacts"], 0)

    def test_vertex_and_invalid_data(self):
        polygon = [[0, 0], [12, 24], [0, 9], [-30, "51/5"], [-34, 30], [21, 30],
                   [30, 0], [58, 11], [43, 70], [-76, 56], [-91, 11]]
        with self.assertRaises(Irregular):
            check(dict(polygon=polygon, gap=[0, 6]))
        for gap in ([0, 9], [False, 13], [13, 0], None):
            with self.assertRaises(ValueError):
                check(dict(self.data, gap=gap))
        with self.assertRaises(ValueError):
            check(dict(self.data, polygon=self.data["polygon"][::-1]))


if __name__ == "__main__":
    unittest.main()
