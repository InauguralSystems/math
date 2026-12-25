"""Proof draft A26. Exact slice checks, including ordered and unordered returns."""
from fractions import Fraction as F
import json
from pathlib import Path
import random
import subprocess
import sys
import unittest

from slices import check, crossings, read_arc


EXAMPLE = Path(__file__).resolve().parent/"examples"/"slices.json"


class SliceTests(unittest.TestCase):
    def test_nested(self):
        r = check(json.loads(EXAMPLE.read_text()))
        self.assertTrue(r["verified"])
        self.assertEqual(r["cells"][2]["levels_at_midpoint"], [0, 4, 1, 3])
        self.assertEqual([w["variation_area"] for w in r["cells"]], [0, 7, 9, 4])
        self.assertEqual(r["integrated_variation"], 20)
        self.assertEqual(r["integral_by_slices"], -13)
        self.assertEqual(r["bound"], 28)

    def test_vertical(self):
        r = check({"arc": [[7, 3], [7, 4], [7, 9]]})
        self.assertTrue(r["verified"])
        self.assertEqual(r["cells"], [])
        self.assertEqual(r["bound"], 0)

    def test_graph_with_offset(self):
        r = check({"arc": [[0, 3], [2, 5], [3, 5]], "offset": 4})
        self.assertEqual(r["integrated_variation"], 0)
        self.assertEqual(r["integral_by_edges"], 13)
        self.assertEqual((r["adjusted_integral"], r["bound"]), (1, 3))

    def test_oblique_return(self):
        data = {"arc": [[0, 0], [3, 3], [0, 6]]}
        for r in (check(data), check(dict(data, offset="1000001/7"))):
            self.assertTrue(r["verified"])
            self.assertEqual(r["integral_by_slices"], -9)
            self.assertEqual(r["bound"], 9)
        r = check(dict(data, interval=["1/3","5/3"]))
        self.assertEqual(r["adjusted_integral"], -4)
        self.assertEqual(r["bound"], 4)

    def test_orientation_and_subdivision(self):
        data = json.loads(EXAMPLE.read_text())
        data["arc"].insert(1, ["7/5", 0])
        before = check(data)
        self.assertEqual(before["integrated_variation"], 20)
        data["arc"].reverse()
        after = check(data)
        self.assertEqual(after["integrated_variation"], before["integrated_variation"])
        self.assertEqual(after["integral_by_slices"], -before["integral_by_slices"])

    def test_vertical_order(self):
        # Strictly increasing height. A shear by x preserves the order on fibers.
        rng = random.Random(49)
        for _ in range(40):
            xs = [rng.randint(-6, 6) for _ in range(18)]
            data = {"arc": [[x, 5*x+i] for i, x in enumerate(xs)]}
            r = check(data)
            self.assertTrue(r["verified"])
            self.assertLessEqual(r["integrated_variation"], (max(xs)-min(xs))*17)
            arc = read_arc(data)
            for w in r["cells"]:
                a, b = w["cell"]
                costs = []
                for k in [1, 2]:
                    y = [v for _, _, v, _ in crossings(arc, a+(b-a)*k/3)]
                    self.assertEqual(y, sorted(y))
                    costs.append(max(y)-min(y))
                self.assertEqual(w["variation_area"], (b-a)*sum(costs)/2)

    def test_input_errors(self):
        for data in [None, {}, {"arc": []}, {"arc": [[0,0],[1,1],[0,1],[1,0]]},
                     {"arc": [[0,0],[1,1]], "offset": True},
                     {"arc": [[0,0],[1,1]], "interval": [0,2]}]:
            with self.assertRaises(ValueError):
                check(data)

    def test_cli(self):
        for raw, expected in [(EXAMPLE.read_text(), 0), ("{}", 2)]:
            r = subprocess.run([sys.executable, "-B", str(EXAMPLE.parent.parent/"slices.py"), "-"],
                               text=True, input=raw, capture_output=True)
            self.assertEqual(r.returncode, expected, r.stderr)
            if not expected:
                self.assertEqual(json.loads(r.stdout)["integrated_variation"], "20")


if __name__ == "__main__":
    unittest.main()
