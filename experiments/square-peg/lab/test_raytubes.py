"""Checks for L291's uniform size and tolerance calculator."""

from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from hullwalk import certify
from raytubes import bounds


LAB = Path(__file__).resolve().parent


class RayTubeTests(unittest.TestCase):
    def test_box(self):
        result = bounds(json.loads((LAB / "examples/box.json").read_text()))
        self.assertEqual(result["tube_radius_squared"], F(1, 24))
        self.assertEqual(result["side_squared_at_least"], F(1, 8))

    def test_triangle(self):
        result = bounds(dict(xy=[[0, 0], [3, 0], [0, 4]]))
        self.assertEqual(result["feature_squared"], F(144, 25))
        self.assertEqual(result["side_squared_at_least"], F(2, 25))
        self.assertEqual(result["tube_radius_squared"], F(27, 625))
        self.assertEqual([item["q_squared"] for item in result["corners"]],
                         [F(1, 2), F(4, 25), F(9, 100)])

    def test_hull_obstruction(self):
        data = json.loads((LAB / "examples/openhull.json").read_text())
        self.assertEqual(certify(data)["status"], "inconclusive")
        result = bounds(data)
        self.assertEqual(result["feature_squared"], 1)
        self.assertEqual(result["tube_radius_squared"], F(1, 120))
        self.assertEqual(result["side_squared_at_least"], F(1, 8))

    def test_nonlocal_separation(self):
        narrow = [(0, 0), (9, 0), (9, 9), (6, 9), (6, 1), (3, 1), (3, 9), (0, 9)]
        r = bounds(dict(polygon=narrow))
        self.assertEqual(r["feature_squared"], 1)
        self.assertEqual(r["tube_radius_squared"], F(1, 16))
        self.assertGreater(min(c["local_radius_squared"] for c in r["corners"]), F(1, 16))

    def test_straight_and_rescaled(self):
        points = [(0, 0), (1, 0), (2, 0), (2, 1), (0, 1)]
        scale = F(1, 10**30)
        scaled = [(scale*y+4, 5-scale*x) for x, y in reversed(points)]
        r = bounds(dict(xy=scaled+[scaled[0]]))
        self.assertEqual(r["corners"][3]["q_squared"], F(1, 2))
        self.assertEqual(r["tube_radius_squared"], scale**2/24)
        self.assertEqual(r["side_squared_at_least"], scale**2/8)

    def test_invalid(self):
        for points in ([(0, 0), (3, 0), (2, 0), (1, 1)],
                       [(0, 0), (1, 1), (0, 1), (1, 0)]):
            with self.assertRaises(ValueError):
                bounds(dict(xy=points))


if __name__ == "__main__":
    unittest.main()
