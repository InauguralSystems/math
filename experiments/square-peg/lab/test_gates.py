"""A38 / L61. Status: Proof draft. Exact controls for both sides of a polygon."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from endpoint import direct_winding
from gates import check


HERE = Path(__file__).resolve().parent
EXAMPLE = json.loads((HERE / "examples" / "gates.json").read_text(encoding="utf-8"))
BOX = {"polygon": [[0, 0], [4, 0], [4, 4], [0, 4]], "interval": [0, 2],
       "interior": [[0, 0], [4, 4]], "exterior": [[0, 0], [0, -1], [5, -1], [5, 4], [4, 4]]}


class GateTests(unittest.TestCase):
    def test_spiral(self):
        r = check(EXAMPLE, details=True)
        self.assertTrue(r["verified"])
        self.assertEqual(r["hull_area"], 40794)
        self.assertEqual(r["winding"], 168240)
        self.assertEqual(r["interior_sum"], 200036)
        self.assertEqual(r["exterior_sum"], -166560)
        self.assertEqual(r["forced_cost"], F(1470556, 5))
        self.assertEqual(r["signed_lower_bound"], 155308)
        self.assertEqual(r["distance_lower_bound_squared"], (r["forced_cost"]/202)**2)
        self.assertGreater(r["distance_lower_bound_squared"], 1400**2)
        middle = next(c for c in r["cells"] if c["cell"][0] < 0 < c["cell"][1])
        self.assertEqual(middle["counts"], [6, 5, 4, 5])
        self.assertEqual(middle["minimum"], 4)
        self.assertEqual(middle["peak"], 6)
        self.assertEqual(middle["interior_cost"], 11*middle["hull_area"])
        self.assertEqual(middle["exterior_cost"], 9*middle["hull_area"])
        for row in r["cells"]:
            x = sum(row["cell"])/2
            for g in row["gates_at_midpoint"]:
                y = sum(g["heights"])/2
                inside = direct_winding(EXAMPLE["polygon"], (x, y))
                self.assertEqual(bool(inside), g["side"] == "interior")
                self.assertEqual(g["route_net"], g["sign"] if inside else -g["sign"])

    def test_reversal_and_wrap(self):
        ring = EXAMPLE["polygon"]
        d = dict(EXAMPLE, polygon=ring[:1]+ring[:0:-1], interval=[23, 46],
                 interior=EXAMPLE["interior"][::-1], exterior=EXAMPLE["exterior"][::-1])
        r = check(d)
        self.assertTrue(r["verified"])
        self.assertEqual(r["orientation"], -1)
        self.assertEqual(r["winding"], -168240)
        self.assertEqual(r["interior_sum"], 200036)
        self.assertEqual(r["forced_cost"], F(1470556, 5))

    def test_oblique_frame_scale(self):
        a = check(dict(EXAMPLE, axis=[3, 4]))
        b = check(dict(EXAMPLE, axis=["3/5", "4/5"]))
        self.assertTrue(a["verified"] and b["verified"])
        self.assertEqual(a["scale_squared"], 25)
        self.assertEqual(b["scale_squared"], 1)
        self.assertEqual(a["winding"], 168240)
        for key in ("interior_sum", "exterior_sum", "interior_cost", "exterior_cost",
                    "forced_cost", "hull_area", "span_squared", "distance_lower_bound_squared"):
            self.assertEqual(a[key], b[key])

    def test_minimum_width_and_cancellation(self):
        r = check(dict(EXAMPLE, axis="minimum"))
        self.assertTrue(r["verified"])
        self.assertEqual(r["span_squared"], 202**2)
        self.assertGreater(r["absolute_interior_sum"], abs(r["interior_sum"]))

    def test_moving_midpoint_cut(self):
        # The single gap midpoint is at y=2. The hull is 0 <= y <= x <= 4.
        # Thus the integral of S+ equals the area of 2 <= y <= x <= 4.
        r = check(BOX, details=True)
        self.assertTrue(r["verified"])
        self.assertEqual(r["interior_sum"], 2)
        self.assertEqual(r["forced_cost"], 0)
        self.assertIn(F(2), [c["cell"][1] for c in r["cells"]])
        self.assertEqual(r["interior_cost"], 8)
        self.assertEqual(r["exterior_cost"], 0)
        self.assertEqual(r["winding"], 0)

    def test_concave_and_fractional_endpoints(self):
        d = {"polygon": [[0, 0], [6, 0], [6, 6], [4, 6], [4, 2], [2, 2], [2, 6], [0, 6]],
             "interval": ["7/2", 5.5], "interior": [[4, 4], [5, 4], [5, 1], [1, 1], [1, 4], [2, 4]],
             "exterior": [[4, 4], [2, 4]]}
        r = check(d)
        self.assertTrue(r["verified"])
        self.assertEqual(r["hull_area"], 4)
        self.assertEqual(r["winding"], -12)
        self.assertEqual(r["interior_cost"], 0)
        self.assertEqual(r["exterior_cost"], 4)

    def test_degenerate_hull(self):
        r = check(dict(BOX, interval=[0, 1], axis="minimum",
                       interior=[[0, 0], [2, 1], [4, 0]], exterior=[[0, 0], [2, -1], [4, 0]]))
        self.assertTrue(r["verified"])
        self.assertEqual(r["hull_area"], 0)
        self.assertEqual(r["distance_lower_bound_squared"], 0)

    def test_bad_inputs(self):
        for d in (None, {}, dict(BOX, axis=[0, 0]), dict(BOX, axis=["1/0", 2]),
                  dict(BOX, polygon=[[0, 0], [4, 4], [4, 0], [0, 4]]),
                  dict(BOX, interval=[0, 4]), dict(BOX, interior=BOX["exterior"]),
                  dict(BOX, exterior=BOX["interior"]), dict(BOX, interior=BOX["interior"][::-1]),
                  dict(BOX, interior=[[0, 0], [2, 0], [4, 4]]),
                  dict(BOX, exterior=[[0, 0], [4, 1], [1, 4], [4, 4]])):
            with self.subTest(d=d), self.assertRaises(ValueError):
                check(d)

    def test_corrupted_integral(self):
        with patch("gates.line_integral", return_value=F(99)):
            r = check(BOX)
        self.assertFalse(r["verified"])
        self.assertFalse(r["checks"]["direct"])

    def test_cli(self):
        for raw, code in ((json.dumps(BOX), 0), ("{}", 2), ("{", 2)):
            p = subprocess.run([sys.executable, "-B", str(HERE / "gates.py"), "-", "--details"],
                               input=raw, text=True, capture_output=True)
            self.assertEqual(p.returncode, code, p.stderr)
            if not code:
                report = json.loads(p.stdout)
                self.assertEqual(report["status"], "Proof draft")
                self.assertIn("gates_at_midpoint", report["cells"][0])


if __name__ == "__main__":
    unittest.main()
