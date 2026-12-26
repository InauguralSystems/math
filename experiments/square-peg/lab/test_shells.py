"""Controls for outer-annulus windows, Proof draft A59 / L82."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from shells import _shell, _wrong_side, shells


HERE = Path(__file__).resolve().parent


def example():
    return json.loads((HERE/"examples"/"shells.json").read_text(encoding="utf-8"))


class ShellTests(unittest.TestCase):
    def test_cover_backtracking_and_bound(self):
        report = shells(example(), witness=True)
        self.assertTrue(report["passes"])
        self.assertFalse(report["uncovered_vertices"])
        left, right = report["windows"][0]["branches"]
        self.assertEqual(left["core_decreases"], [[3, 2]])
        self.assertEqual(right["core_decreases"], [[5, 6], [6, 7]])
        self.assertNotIn(4, report["marks"])
        self.assertEqual(report["tau_laps"], "1/16")
        self.assertEqual(report["cutoff_edge_time"], "1")
        self.assertEqual(report["minimizing_times"], ["34/13", "47/13"])
        self.assertEqual(report["separation_squared"], "1/13")
        self.assertEqual(report["side_lower_bound_squared"], "1/26")
        self.assertGreaterEqual(F(report["square"]["side_squared"]), F(1, 26))

    def test_outer_square_is_distinguished(self):
        from fiber import check
        row = check({"polygon": example()["polygon"], "gap": "13/16"})
        expected = [0, F(1, 2), F(11, 16), F(13, 16)]
        hit, = (c for c in row["contacts"] if c["boundary_square"] and
                c["boundary_square"]["times"] == expected)
        self.assertEqual(hit["boundary_word"], "")
        self.assertEqual(hit["boundary_square"]["vertices"],
                         ((0, 0), (20, 0), (20, 20), (0, 20)))

    def test_clockwise_and_rational(self):
        data = example()
        n = len(data["polygon"])
        data["xy"] = [[str(F(x, 3)), str(F(y, 3))]
                      for x, y in reversed(data.pop("polygon"))]
        data["xy"].append(data["xy"][0])
        data["windows"] = [[n-1-j for j in reversed(w)] for w in data["windows"]]
        result = shells(data, witness=True)
        self.assertEqual(result["polygon_orientation"], "cw")
        self.assertEqual(result["side_lower_bound_squared"], "1/234")
        self.assertGreaterEqual(F(result["square"]["side_squared"]), F(1, 234))

    def test_off_curve_center(self):
        data = example()
        data["windows"][0] = {"indices": [0, 4, 8], "center": [10, 1]}
        report = shells(data)
        self.assertTrue(report["passes"])
        self.assertEqual(report["windows"][0]["radius_squared"], "101")

    def test_inner_threshold_is_exact(self):
        self.assertFalse(_shell(F("0.17157287525380990239"), 1))
        self.assertTrue(_shell(F("0.17157287525380990240"), 1))
        self.assertTrue(_shell(1, 1))
        self.assertFalse(_shell(0, 1))

    def test_radial_drop_on_the_shell(self):
        data = example()
        data["polygon"][3] = ["19/2", 5]
        report = shells(data)
        self.assertFalse(report["passes"])
        branch = report["windows"][0]["branches"][0]
        self.assertEqual(branch["shell_decreases"], [[3, 2]])
        self.assertFalse(branch["dot_violations"])
        self.assertNotIn("side_lower_bound_squared", report)

    def test_wrong_side_inside_edge(self):
        # First endpoint misses the shell, last endpoint has negative dot.
        a, b = (F("1/10"), F("1/10")), (F("-1/100"), F("4/5"))
        self.assertTrue(_wrong_side(a, b, (1, 0), 1))
        self.assertTrue(_wrong_side(b, a, (1, 0), 1))
        self.assertFalse(_wrong_side(a, (-1, 0), (1, 0), 1))
        self.assertFalse(_wrong_side((0, 1), (0, -1), (1, 0), 1))

    def test_first_hit_and_split(self):
        data = example()
        for center, field in (([9, 0], "first_hits"), ([10, 5], "split_inside_core")):
            data["windows"][0] = {"indices": [0, 4, 8], "center": center}
            self.assertFalse(shells(data)["windows"][0][field])
        data["windows"] = [[0, 4, 8]]
        data["polygon"][3] = [10, 10]
        self.assertFalse(shells(data)["windows"][0]["first_hits"])

    def test_missing_corner_windows(self):
        data = example()
        data["windows"] = data["windows"][:4]
        result = shells(data)
        self.assertTrue(all(row["passes"] for row in result["windows"]))
        self.assertEqual(result["uncovered_vertices"], [0, 8, 11, 13])
        self.assertFalse(result["passes"])
        self.assertNotIn("side_lower_bound_squared", result)

    def test_bad_inputs(self):
        for window in ([0, 0, 1], [0, 2, 1], [0, 1, 16], [0, True, 8],
                       [0, 8], {"indices": [0, 4, 8], "center": [1]}, {}):
            data = example()
            data["windows"] = [window]
            with self.subTest(window=window), self.assertRaises(ValueError):
                shells(data)
        data = example()
        data["polygon"][3] = [8, 0]
        with self.assertRaises(ValueError):
            shells(data)

    def test_standard_input(self):
        result = subprocess.run([sys.executable, str(HERE/"shells.py"), "-"],
                                text=True, input=json.dumps(example()),
                                capture_output=True, check=True)
        self.assertEqual(json.loads(result.stdout), shells(example()))


if __name__ == "__main__":
    unittest.main()
