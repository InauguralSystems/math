"""Rational certificates for whole loops, including between vertex pairs."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from hullwalk import _safe, certify, replay


LAB = Path(__file__).resolve().parent
BOX = json.loads((LAB / "examples/box.json").read_text())


class HullWalkTests(unittest.TestCase):
    def test_replay_at_positive_error(self):
        result = json.loads(json.dumps(certify(BOX)))
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["error"], "1/10")
        path = result["walk"]
        self.assertEqual(abs(result["winding"]), 1)
        self.assertEqual(replay(BOX, path), result["winding"])
        self.assertEqual(replay(BOX, path[::-1]), -result["winding"])
        self.assertEqual(replay(BOX, path+path[1:]), 2*result["winding"])
        with self.assertRaisesRegex(ValueError, "hull test"):
            replay(BOX, path, 1)
        self.assertEqual(certify(BOX, 1)["status"], "inconclusive")

    def test_clock_direction_and_scaling(self):
        triangle = [(0, 0), (1, 0), (0, 1)]
        for points in (triangle, triangle[::-1], triangle[1:]+triangle[:1]):
            data = dict(xy=[(F(2-y, 3), F(x, 3)) for x, y in points+[points[0]]])
            r = certify(data, "1/300")
            self.assertEqual(abs(replay(data, r["walk"], "1/300")), 1)

    def test_intersection_in_step(self):
        # Both endpoints pass separately, but at exactly t=1/2
        # both targets meet the closed half-plane x >= 0.
        line = [((0, 0), (0, -1), 0)]
        start = ((-1, 0), (1, 0))
        self.assertFalse(_safe(line, start, start[::-1]))
        self.assertTrue(_safe(line, start, ((1, 0), (-2, 0))))

    def test_malformed_or_trivial(self):
        path = certify(BOX)["walk"]
        for bad in ([], path[:-1], path+path[-2::-1], [(0, 0)], [(0, 5)],
                    [(0, 1), (1, 2), (0, 1)], [(0, 1), (0, 3), (0, 1)]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                replay(BOX, bad)
        for bad in (-1, "1/0", True):
            with self.assertRaises(ValueError):
                certify(BOX, bad)
        with self.assertRaises(ValueError):
            certify(dict(xy=[[0, 0], [1, 1], [0, 1], [1, 0]]))

    def test_blocked_hull(self):
        data = json.loads((LAB / "examples/openhull.json").read_text())
        self.assertEqual(certify(data)["status"], "inconclusive")

    def test_observer_tubes(self):
        curves = json.loads((LAB.parent / "observer/curves.json").read_text())
        self.assertEqual(len(curves), 20)
        for data in curves:
            with self.subTest(curve=data["id"]):
                length = max(max(c)-min(c) for c in zip(*data["xy"]))
                error = F(length, 100)
                result = certify(data, error)
                self.assertEqual(result["status"], "certified")
                self.assertEqual(replay(data, result["walk"], error), result["winding"])


if __name__ == "__main__":
    unittest.main()
