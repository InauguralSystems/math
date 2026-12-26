"""A63 / L86. Status: Proof draft. Exact transfer controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from endpoint import direct_winding, point
from transfer import check, mul, strictly_inside, sub


HERE = Path(__file__).resolve().parent
SAMPLE = HERE / "examples" / "transfer.json"
DATA = json.loads(SAMPLE.read_text(encoding="utf-8"))
RECT = [[0, 0], [5, 0], [5, 2], [0, 2]]


def run(poly, lam=("1/2", "1/2")):
    return check({"polygon": poly, "lambda": lam})["arcs"]


class TransferTests(unittest.TestCase):
    def test_sample_witnesses(self):
        poly = list(map(point, DATA["polygon"]))
        half = F(1, 2)
        result = check(DATA)
        self.assertEqual(result["polygon_orientation"], "ccw")
        lower, upper = result["arcs"]
        self.assertEqual(lower["indices"], [1, 2, 3])
        self.assertEqual(upper["indices"], [6, 7, 8])
        self.assertEqual(lower["excluded_gaps"], ["UV", "VX", "XU"])
        self.assertEqual(upper["excluded_gaps"], ["UV", "VX"])
        self.assertFalse(upper["fixed_R"]["fits"])
        for row in (lower, upper):
            self.assertTrue(row["all_degrees_zero"])
            for name, scale in (("fixed_L", (half, -half)), ("fixed_R", (0, 1))):
                test = row[name]
                self.assertEqual(test["multiplier"], scale)
                self.assertEqual(set(test["witnesses"]), {"inside", "outside"} if test["fits"] else set())
                for location, witness in test["witnesses"].items():
                    fixed = witness["fixed_point"]
                    moving = witness["moving_path"]
                    self.assertTrue(strictly_inside(poly, moving))
                    self.assertEqual(bool(direct_winding(poly, fixed)), location == "inside")
                    for i, y in zip(row["indices"], moving, strict=True):
                        u = poly[i]
                        left, right = (fixed, y) if name == "fixed_L" else (y, fixed)
                        self.assertEqual(sub(right, u), mul((half, half), sub(left, u)))

    def test_interior_only_and_reversal(self):
        p = [[0,0],[1,0],[1,4],[4,0],[8,0],[8,5],[0,5]]
        for ring in (p, p[::-1]):
            row, = run(ring, (0, 1))
            self.assertEqual(set(row["fixed_R"]["witnesses"]), {"inside"})
            self.assertFalse(row["fixed_L"]["fits"])
            self.assertEqual(row["excluded_gaps"], ["VX"])
            self.assertFalse(row["all_degrees_zero"])
        reflected = [[-x, y] for x, y in p]
        row, = run(reflected, (0, -1))
        self.assertEqual(set(row["fixed_R"]["witnesses"]), {"inside"})
        self.assertFalse(row["fixed_L"]["fits"])

    def test_exterior_only_and_reciprocal(self):
        p = [[0,0],[1,0],[6,4],[7,0],[8,0],[8,5],[0,5]]
        first, = run(p)
        second, = run(p, (1, -1))
        self.assertEqual(first["excluded_gaps"], ["UV"])
        self.assertEqual(second["excluded_gaps"], ["XU"])
        self.assertEqual(first["fixed_L"], second["fixed_R"])
        self.assertFalse(first["fixed_R"]["fits"])

    def test_no_fit_and_seam(self):
        p = DATA["polygon"]
        small, large = run(p, (0, 1))
        self.assertTrue(small["all_degrees_zero"])
        self.assertEqual(large["excluded_gaps"], [])
        self.assertFalse(large["fixed_L"]["fits"])
        self.assertFalse(large["fixed_R"]["fits"])
        ring = p[7:] + p[:7]
        out = check({"xy":ring + ring[:1], "lambda":[0,1]})
        self.assertEqual(out["arcs"][-1]["indices"], [9, 0, 1])
        self.assertFalse(out["arcs"][-1]["fixed_R"]["fits"])
        self.assertEqual(run(RECT), [])

    def test_strict_fit_in_arbitrarily_thin_slab(self):
        def with_height(h):
            row, = run([[0,0],[1,0],[2,1],[3,0],[5,0],[5,h],[0,h]])
            return row["fixed_R"]["fits"]
        self.assertFalse(with_height(2))
        self.assertTrue(with_height("2000000001/1000000000"))

    def test_whole_arc_and_boundary(self):
        p = [[0,0],[6,0],[6,6],[4,6],[4,2],[2,2],[2,6],[0,6]]
        for arc in ([[1,4],[5,4]], [[1,2],[5,2]], [[1,3],[3,1]],
                    [[1,1],[1,0]], [[1,0],[2,0]], [[3,3],[3,4]]):
            with self.subTest(arc=arc):
                self.assertFalse(strictly_inside(p, arc))
        self.assertTrue(strictly_inside(p, [[1,4],[1,1],[5,1],[5,4]]))

    def test_invalid(self):
        for data in (None, {}, {"polygon":RECT}, dict(DATA, xy=RECT),
                     dict(DATA, polygon=[[0,0],[1,1],[0,1],[1,0]]),
                     dict(DATA, polygon=RECT + [RECT[-1]]),
                     *(dict(DATA, **{"lambda":x}) for x in
                       ([0,0], [1,0], ["1/0",1], [True,1], [0], 1))):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli(self):
        for raw, code in ((json.dumps(DATA), 0), ("{}", 2), ("{", 2)):
            process = subprocess.run([sys.executable, "-B", str(HERE / "transfer.py"), "-"],
                                     text=True, input=raw, capture_output=True)
            self.assertEqual(process.returncode, code, process.stderr)
            if not code:
                report = json.loads(process.stdout)
                self.assertEqual(report["status"], "Proof draft")
                self.assertEqual(report["coefficient"], ["1/2", "1/2"])


if __name__ == "__main__":
    unittest.main()
