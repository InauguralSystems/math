"""A44 / L67. Status: Proof draft. Exact tests of synthetic trace occupancy."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
from random import Random
import subprocess
import sys
import unittest

from occupancy import check


HERE = Path(__file__).resolve().parent
EXAMPLE = json.loads((HERE / "examples/occupancy.json").read_text(encoding="utf8"))
HALF = {"mesh": [0, 1], "area": [[0, 1]], "target": [[0, "1/2"]],
        "curl": [[0, 0], ["1/2", 1], [1, 0]], "subdivisions": [2]}


class OccupancyTests(unittest.TestCase):
    def test_synthetic_example(self):
        r = check(EXAMPLE)
        self.assertTrue(r["verified"])
        self.assertEqual(r["area_mass"], F(13, 6))
        self.assertEqual(r["target_mass"], F(16, 15))
        self.assertEqual(r["limits"]["l1"], F(13, 20))
        self.assertEqual(r["limits"]["green"], -F(7769, 5775))
        self.assertFalse(r["limits"]["strong_convergence"])
        first, last = r["levels"][0], r["levels"][-1]
        self.assertEqual(first["interval_error"], F(23, 30))
        self.assertEqual(last["interval_error"], F(1, 48))
        self.assertLess(abs(last["green_error"]), F(1, 3000))
        self.assertEqual(last["l1"], F(13, 20))
        self.assertNotEqual(r["levels"][3]["l1_error"], 0)

    def test_wrapped_maximum_and_curl(self):
        report = check(HALF, details=True)
        row = report["levels"][0]
        self.assertTrue(report["verified"])
        self.assertEqual([c["on"] for c in row["schedule"]], [[0, F(1, 4)], [F(3, 4), 1]])
        self.assertEqual(row["maximizing_arc"], [F(3, 4), F(1, 4)])
        self.assertTrue(row["wraps"])
        self.assertEqual(row["prefix_error"], F(1, 8))
        self.assertEqual(row["interval_error"], F(1, 4))
        self.assertEqual(row["green"], F(1, 8))
        self.assertEqual(row["green_error"], -F(1, 8))
        self.assertEqual(report["limits"]["green"], F(1, 4))

    def test_weak_without_strong(self):
        r = check(dict(HALF, subdivisions=[2, 4, 8, 16, 32, 64]))
        for row in r["levels"]:
            n = row["subdivisions"]
            self.assertEqual(row["l1"], F(1, 2))
            self.assertEqual(row["interval_error"], F(1, 2*n))
            self.assertEqual(row["prefix_error"], F(1, 4*n))
            self.assertLessEqual(abs(row["green_error"]), row["interval_error"])

    def test_binary_target_and_sharp_l1_bound(self):
        d = dict(HALF, target=[[0, 0], ["1/3", 1]], subdivisions=[1, 2, 3, 4], pattern="early")
        r = check(d)
        self.assertTrue(r["limits"]["strong_convergence"])
        self.assertEqual([row["l1"] for row in r["levels"]], [F(2, 3), F(1, 3), 0, F(1, 6)])
        for row in r["levels"]:
            self.assertEqual(row["l1"], row["l1_bound"])
        self.assertTrue(all(row["l1"] == 0 for row in check(dict(d, pattern="late"))["levels"]))

    def test_zero_density_plateau_and_nonunit_period(self):
        d = {"mesh": [0, 1, 3, 5], "area": [[0, 2], [1, 0], [3, 1]],
             "target": [[0, 1], [1, 0], [3, 1]], "inner": [[0, 0], [2, 3], [5, 1]],
             "bulk": "-2/3", "subdivisions": [1, 3, 5]}
        r = check(d, details=True)
        self.assertTrue(r["verified"])
        for row in r["levels"]:
            self.assertEqual(row["l1"], 1)
            self.assertEqual(row["green"], F(7, 3))
            self.assertEqual(row["green_error"], 0)
        zero = check(dict(d, area=[[0, 0]], target=[[0, 0]]))
        self.assertTrue(zero["verified"])
        self.assertTrue(zero["limits"]["strong_convergence"])
        self.assertTrue(all(row["interval_error"] == 0 for row in zero["levels"]))

    def test_random_observables_by_direct_overlap(self):
        rng = Random(6744)
        for _ in range(12):
            p = [rng.randrange(6) for _ in range(7)]
            q = [rng.randrange(m+1) for m in p]
            t = [F(j, 7) for j in range(8)]
            area = list(zip(t, p))
            target = list(zip(t, q))
            d = dict(HALF, area=area, target=target, subdivisions=[1, 5, 11],
                     pattern=rng.choice(["early", "late", "alternating"]))
            r = check(d, details=True)
            self.assertTrue(r["verified"])
            for row in r["levels"]:
                # Integrate the triangular test function on each on-interval.
                def primitive(x):
                    return x*x if x <= F(1, 2) else F(1, 2)-(1-x)**2

                green = l1 = F(0)
                for (a, b), mass, wanted in zip(pairwise(t), p, q):
                    length = F(0)
                    for c in row["schedule"]:
                        u, v = c["on"]
                        lo, hi = max(a, u), min(b, v)
                        if hi > lo:
                            length += hi-lo
                            green += mass*(primitive(hi)-primitive(lo))
                    l1 += (mass-wanted)*length + wanted*(b-a-length)
                self.assertEqual(l1, row["l1"])
                self.assertEqual(green, row["green"])
                values = [z for _, z in row["prefix_discrepancy"]]
                self.assertEqual(row["interval_error"], max(abs(x-y) for x in values for y in values))

    def test_domination_and_invalid_data(self):
        d = dict(HALF, target=[[0, 1], ["1/4", 2], ["3/4", -1]])
        r = check(d)
        self.assertFalse(r["verified"])
        self.assertEqual(len(r["density_violations"]), 2)
        self.assertEqual(r["levels"], [])
        for bad in (None, {}, dict(HALF, subdivisions=[]), dict(HALF, subdivisions=[2, 1]),
                    dict(HALF, subdivisions=[0]), dict(HALF, subdivisions=[True]),
                    dict(HALF, curl=[[0, 1], [1, 0]]), dict(HALF, curl=[[0, 1], [2, 1]]),
                    dict(HALF, bulk="1/0"), dict(HALF, pattern="unknown")):
            with self.subTest(data=bad), self.assertRaises(ValueError):
                check(bad)

    def test_cli(self):
        bad = '{"mesh":[0,1],"area":[[0,1]],"target":[[0,1.000000000000000001]]}'
        for raw, code in ((json.dumps(HALF), 0), (bad, 1), ("{}", 2), ("{", 2)):
            p = subprocess.run([sys.executable, "-B", str(HERE / "occupancy.py"), "-", "--details"],
                               input=raw, text=True, capture_output=True)
            self.assertEqual(p.returncode, code, p.stderr)
            if code == 0:
                report = json.loads(p.stdout)
                self.assertEqual(report["status"], "Proof draft")
                self.assertEqual(report["levels"][0]["interval_error"], "1/4")
                self.assertIn("schedule", report["levels"][0])


if __name__ == "__main__":
    unittest.main()
