"""Exact controls for endpoint sectors (Proof draft L75)."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from sectors import sectors


HERE = Path(__file__).resolve().parent


def example():
    return json.loads((HERE/"examples"/"sectors.json").read_text(encoding="utf-8"))


def square():
    return dict(polygon=[[0, 0], [1, 0], [1, 1], [0, 1]],
                intervals=[[0, 2], [1, 3], [2, 0], [3, 1]])


class SectorsTest(unittest.TestCase):
    def test_closed_right_angles_and_nonvertex_minimum(self):
        r = sectors(example(), witness=True)
        self.assertTrue(r["passes"])
        self.assertTrue(all(t["min_dot"] == "0" for t in r["endpoint_tests"]))
        self.assertEqual(r["marks"], [0, 2, 4, 6])
        self.assertEqual(r["tau_laps"], "1/4")
        self.assertEqual(r["minimizing_times"], ["66/13", "92/13"])
        self.assertEqual(r["separation_squared"], "256/13")
        self.assertEqual(r["side_lower_bound_squared"], "128/13")
        sample = r["square"]
        self.assertGreaterEqual(F(sample["side_squared"]), F(128, 13))
        points = [tuple(map(F, sample["vertices"][k])) for k in "XZYW"]
        edges = [(x-a, y-b) for (a, b), (x, y) in zip(points, points[1:]+points[:1])]
        self.assertEqual(edges[1:]+edges[:1], [(-y, x) for x, y in edges])
        self.assertEqual(F(sample["side_squared"]), sum(z*z for z in edges[0]))

    def test_cutoff_on_unit_square(self):
        r = sectors(square(), witness=True)
        self.assertEqual(r["cutoff_edge_time"], "1")
        self.assertEqual(r["separation_squared"], "1/2")
        self.assertEqual(r["minimizing_times"], ["1/2", "3/2"])
        self.assertEqual(r["square"]["side_squared"], "1")

    def test_three_marks(self):
        data = dict(polygon=[[0, 0], [3, 0], [0, 4]], intervals=[[0, 2], [1, 0], [2, 1]])
        r = sectors(data, witness=True)
        self.assertTrue(r["passes"])
        self.assertEqual(r["tau_laps"], "1/3")
        self.assertEqual(r["side_lower_bound_squared"], "72/73")
        times = list(map(F, r["square"]["times"]))
        for i in range(3):
            self.assertTrue(any(i <= t <= i+1 for t in times))

    def test_clockwise_rational_closure(self):
        data = square()
        data["xy"] = [[str(F(x, 3)), str(F(y, 3))]
                      for x, y in reversed(data.pop("polygon"))]
        data["xy"].append([0, "1/3"])
        r = sectors(data, witness=True)
        self.assertEqual(r["polygon_orientation"], "cw")
        self.assertEqual(r["side_lower_bound_squared"], "1/36")
        self.assertEqual(r["square"]["side_squared"], "1/9")
        times = list(map(F, r["square"]["times"]))
        offsets = [(times[0]-t) % 4 for t in times]
        self.assertEqual(offsets, sorted(offsets))

    def test_nonlocal_minimum(self):
        data = dict(polygon=[[0, 0], [5, "4.99"], [10, 0], [10, 10],
                             [5, "5.01"], [0, 10]],
                    intervals=[[0, 5], [2, 0], [3, 2], [5, 3]])
        r = sectors(data)
        self.assertEqual(r["minimizing_times"], ["1", "4"])
        self.assertEqual(r["separation_squared"], "1/2500")

    def test_obtuse_view(self):
        data = example()
        data["polygon"][1][1] = -1
        r = sectors(data)
        self.assertFalse(r["passes"])
        self.assertFalse(r["uncovered_vertices"])
        self.assertEqual(r["endpoint_tests"][0]["min_dot"], "-8")
        self.assertNotIn("side_lower_bound_squared", r)

    def test_closed_endpoints_do_not_cover(self):
        data = square()
        data["intervals"] = [[0, 2], [2, 0]]
        r = sectors(data)
        self.assertFalse(r["passes"])
        self.assertEqual(r["uncovered_vertices"], [0, 2])
        self.assertTrue(all(t["passes"] for t in r["endpoint_tests"]))

    def test_malformed_intervals(self):
        for intervals in (None, [], [[1, 1]], [[-1, 2]], [[0, 4]], [[0, True]],
                          [[0, "1"]], [[0, 1, 2]]):
            with self.subTest(intervals=intervals), self.assertRaises(ValueError):
                sectors(dict(square(), intervals=intervals))

    def test_self_contacts_rejected(self):
        for poly in ([[0, 0], [1, 1], [0, 1], [1, 0]],
                     [[0, 0], [2, 0], [1, 0], [0, 1]]):
            with self.subTest(poly=poly), self.assertRaises(ValueError):
                sectors(dict(square(), polygon=poly))

    def test_standard_input(self):
        result = subprocess.run([sys.executable, str(HERE/"sectors.py"), "-"],
                                input=json.dumps(example()), text=True,
                                capture_output=True, check=True)
        self.assertEqual(json.loads(result.stdout), sectors(example()))


if __name__ == "__main__":
    unittest.main()
