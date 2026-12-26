"""Proof draft A53 / L76. Controls for ordered endpoint sweeps."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from sectors import sectors
from sweeps import endpoint, sweeps


def example():
    return json.loads((Path(__file__).parent / "examples/sweeps.json").read_text())


class SweepsTests(unittest.TestCase):
    def test_clockwise_sweep_and_full_gap(self):
        data = example()
        old = sectors(data)
        self.assertFalse(old["passes"])
        self.assertEqual(old["endpoint_tests"][0]["min_dot"], "-11")
        result = sweeps(data, witness=True)
        self.assertTrue(result["passes"])
        self.assertFalse(result["a52_passes"])
        self.assertTrue(result["strict_at_equal_radii"])
        self.assertEqual(result["tau_laps"], "1/7")
        self.assertEqual(result["cutoff_edge_time"], "1")
        self.assertEqual(result["separation_squared"], "9/50")
        self.assertEqual(result["side_lower_bound_squared"], "9/100")
        square = result["square"]
        self.assertGreaterEqual(F(square["side_squared"]), F(9, 100))
        pts = [tuple(map(F, square["vertices"][k])) for k in "XZYW"]
        sides = [(u-x, v-y) for (x, y), (u, v) in zip(pts, pts[1:]+pts[:1])]
        self.assertEqual(sides[1:]+sides[:1], [(-y, x) for x, y in sides])

    def test_rotation_and_scaling(self):
        data = example()
        tests = sweeps(data)["endpoint_tests"]
        data["polygon"] = [[3*x-4*y+5, 4*x+3*y+7] for x, y in data["polygon"]]
        r = sweeps(data)
        self.assertEqual(r["endpoint_tests"], tests)
        self.assertEqual(r["side_lower_bound_squared"], "9/4")

    def test_clockwise_input(self):
        data = example()
        data["polygon"].reverse()
        n = len(data["polygon"])
        data["intervals"] = [[n-1-b, n-1-a] for a, b in data["intervals"]]
        result = sweeps(data, witness=True)
        self.assertEqual(result["polygon_orientation"], "cw")
        self.assertEqual(result["side_lower_bound_squared"], "9/100")
        times = list(map(F, result["square"]["times"]))
        offsets = [(times[0]-t) % n for t in times]
        self.assertEqual(offsets, sorted(offsets))

    def test_antipodal_direction(self):
        path = [(0, 0), (1, 0), (0, 1), (-1, 0)]
        up = endpoint(path, 1, [0, 1, 2, 3], 0)
        self.assertEqual(up["excessive_rise"], [1, 3])
        down = endpoint(path, 1, [0, 3, 2, 1], 0)
        self.assertTrue(down["passes"])
        self.assertEqual(down["semicircle_start"], 1)
        self.assertTrue(endpoint(path, 1, [3, 2, 1, 0], 0)["passes"])

    def test_no_semicircle(self):
        path = [(0, 0), (1, 0), (0, 1), (-1, -1)]
        result = endpoint(path, 1, [0, 1, 2, 3], 0)
        self.assertFalse(result["passes"])
        self.assertIsNone(result["semicircle_start"])

    def test_contact_in_radial_segment(self):
        path = [(0, 0), (3, 0), (0, 2)]
        contact = endpoint(path, 1, [0, 1, 2], 0)["equal_radius_right_angle"]
        self.assertEqual(contact, dict(ray_vertices=[1, 2], radius_squared="4"))
        path[1] = (1, 0)
        self.assertIsNone(endpoint(path, 1, [0, 1, 2], 0)["equal_radius_right_angle"])

    def test_existence_only(self):
        data = example()
        data["polygon"][4][1] = data["polygon"][5][1] = 20
        data["intervals"].append([3, 6])
        result = sweeps(data, witness=True)
        self.assertTrue(result["passes"])
        self.assertFalse(result["strict_at_equal_radii"])
        self.assertNotIn("side_lower_bound_squared", result)
        self.assertIsNotNone(result["square"])

    def test_a52_fallback(self):
        square = dict(polygon=[[0, 0], [1, 0], [1, 1], [0, 1]],
                      intervals=[[0, 3], [1, 0], [2, 1], [3, 2]])
        result = sweeps(square)
        self.assertTrue(result["passes"])
        self.assertFalse(result["strict_at_equal_radii"])
        self.assertEqual(result["bound_source"], "A52")
        self.assertEqual(result["side_lower_bound_squared"], "1/4")

    def test_coverage_and_invalid_input(self):
        data = example()
        data["intervals"].pop()
        result = sweeps(data)
        self.assertEqual(result["uncovered_vertices"], [0])
        self.assertFalse(result["passes"])
        for change in [dict(intervals=[[0, True]]), dict(intervals=[[0, 0]]),
                       dict(polygon=[[0, 0], [1, 1], [0, 1], [1, 0]])]:
            with self.assertRaises(ValueError):
                sweeps(example() | change)
