"""Proof draft A39 (L62). Exact tests for the switching model on one period."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
from random import Random
import subprocess
import sys
import unittest

from primitives import check


BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "primitives.json"


def sample():
    return json.loads(SAMPLE.read_text(encoding="utf8"), parse_float=F)


def constant(target, mass=1):
    return {"mesh": [0, 1], "area": [[0, mass]], "target": [[0, target]]}


def integral(density, a, b):
    # Direct intersection lengths, independent of cumulative interpolation.
    return sum(rate*max(0, min(right, b)-max(left, a))
               for (left, rate), (right, _) in pairwise(density+[(1, 0)]))


class PrimitivesTests(unittest.TestCase):
    def test_sample(self):
        out = check(sample())
        self.assertEqual(out["status"], "Proof draft")
        self.assertTrue(out["verified"])
        self.assertTrue(all(out["checks"].values()))
        self.assertEqual(out["area_mass"], F(5, 2))
        self.assertEqual(out["target_mass"], F(7, 6))
        self.assertEqual(out["period_increments"],
                         {"inner": -2, "outer": F(-9, 2), "target": F(-19, 6),
                          "switched": F(-19, 6), "late_target": F(-19, 6)})
        self.assertEqual(out["cells"][0]["switch_interval"], [F(1, 8), F(1, 4)])
        self.assertEqual([c["switch"] for c in out["cells"]],
                         [F(1, 8), F(11, 18), F(17, 18)])
        self.assertEqual([c["max_error"] for c in out["cells"]],
                         [F(1, 4), F(1, 3), F(1, 9)])
        self.assertEqual(out["error"], {"sup": F(1, 3), "time": F(11, 18),
                                       "largest_mesh_mass": 1, "half_mesh_mass": F(1, 2),
                                       "sharp_bound": F(1, 2)})
        self.assertEqual(out["extrema"]["target"],
                         {"maximum": F(3, 4), "maximum_time": F(1, 5),
                          "minimum": F(-19, 6), "minimum_time": 1})
        self.assertEqual(out["extrema"]["switched"]["maximum"], F(1, 2))

    def test_sharp_bound_both_sides_and_equality(self):
        for mass in (F(1, 5), F(1, 2), F(4, 5)):
            data = dict(constant(0), target=[[0, 0], [1-mass, 1]])
            out = check(data)
            self.assertEqual(out["cells"][0]["switch"], mass)
            self.assertEqual(out["cells"][0]["late_target_start"], 1-mass)
            self.assertEqual(out["error"]["sup"], min(mass, 1-mass))
            self.assertEqual(out["error"]["sup"], out["error"]["sharp_bound"])
            self.assertEqual(out["error"]["half_mesh_mass"], F(1, 2))
            self.assertTrue(all(row["target"] == row["late_target"] for row in out["knots"]))

    def test_target_already_switches(self):
        data = dict(constant(0), target=[[0, 1], ["1/3", 0]])
        out = check(data)
        self.assertEqual(out["error"]["sup"], 0)
        self.assertEqual(out["error"]["sharp_bound"], F(1, 3))

    def test_inner_outer_and_zero_mass(self):
        for mass, target, name in ((3, 0, "inner"), (3, 3, "outer"), (0, 0, "inner")):
            out = check(constant(target, mass))
            self.assertEqual(out["error"]["sup"], 0)
            self.assertEqual(out["error"]["sharp_bound"], 0)
            self.assertTrue(all(row["target"] == row["switched"] == row[name]
                                for row in out["knots"]))
        self.assertEqual(check(constant(0, 0))["cells"][0]["switch_interval"], [0, 1])

    def test_clipping_plateaus_at_mesh_boundaries(self):
        data = {"mesh": [0, 2, 3, 5], "area": [[0, 1], [1, 0], [4, 1]],
                "target": [[0, 1], [1, 0]]}
        out = check(data)
        self.assertEqual([c["switch_interval"] for c in out["cells"]],
                         [[1, 2], [2, 3], [3, 4]])
        self.assertEqual(out["period_increments"]["target"], -1)
        self.assertEqual(out["error"]["sup"], 0)

    def test_monotone_discrepancy_is_stronger_than_pointwise_bounds(self):
        data = dict(constant(0), target=[[0, "1/2"], ["1/4", "3/2"],
                                         ["3/8", "-1/2"], ["1/2", "1/2"]])
        out = check(data)
        self.assertFalse(out["verified"])
        self.assertTrue(out["checks"]["target_within_extremes"])
        self.assertTrue(out["checks"]["period_in_range"])
        self.assertFalse(out["checks"]["inner_minus_target_nondecreasing"])
        self.assertFalse(out["checks"]["target_minus_outer_nondecreasing"])
        self.assertEqual(len(out["density_violations"]), 2)
        self.assertEqual(out["cells"], [])
        self.assertIsNone(out["error"])

    def test_incompatible_densities(self):
        for q in (-1, F(1)+F(1, 10**50)):
            out = check(constant(q))
            self.assertFalse(out["verified"])
            self.assertFalse(out["checks"]["period_in_range"])
            self.assertEqual(out["density_violations"][0]["target_density"], q)
        out = check(dict(constant(1), area=[[0, 2], ["1/2", 0]]))
        self.assertEqual(out["density_violations"][0]["interval"], [F(1, 2), 1])

    def test_uniform_refinement(self):
        for n in (1, 2, 4, 8, 16):
            mesh = [F(i, n) for i in range(n+1)]
            out = check(dict(constant("1/3"), mesh=mesh))
            self.assertEqual(out["error"]["sup"], F(2, 9*n))
            self.assertEqual(out["error"]["sharp_bound"], F(1, 3*n))
            self.assertEqual(out["error"]["largest_mesh_mass"], F(1, n))
            self.assertEqual(out["period_increments"]["switched"], F(-1, 3))

    def test_random_step_densities_against_intersection_lengths(self):
        rand = Random(3962)
        for _ in range(30):
            area, target = [], []
            for i in range(6):
                p = rand.randint(0, 6)
                area.append((F(i, 6), p))
                target.append((F(i, 6), rand.randint(0, p)))
            mesh = [0]+sorted(F(i, 17) for i in rand.sample(range(1, 17), 3))+[1]
            out = check(dict(area=area, target=target, mesh=mesh))
            self.assertTrue(out["verified"])
            for c in out["cells"]:
                a, b = c["interval"]
                wanted = integral(target, a, b)
                self.assertEqual(c["target_mass"], wanted)
                for t in c["switch_interval"]:
                    self.assertEqual(integral(area, a, t), wanted)
                self.assertEqual(integral(area, c["late_target_start"], b), wanted)
            for r in out["knots"]:
                t = r["time"]
                switched = sum(integral(area, c["interval"][0], min(c["switch"], t))
                               for c in out["cells"])
                self.assertEqual(r["target"], -integral(target, 0, t))
                self.assertEqual(r["switched"], -switched)
                self.assertEqual(r["error"], r["target"]-r["switched"])

    def test_invalid_input(self):
        base = constant("1/2")
        for data in (None, [], {}, dict(base, mesh=[0]), dict(base, mesh=[1, 2]),
                     dict(base, mesh=[0, 1, 1]), dict(base, mesh=[0, "1/0"]),
                     dict(base, area=[]), dict(base, area=[[0, -1]]),
                     dict(base, target=[[0, False]]), dict(base, target=[[0, 1], [1, 0]]),
                     dict(base, inner=[[0, 1], [1, 2]]), dict(base, inner=[[0, 0], [2, 0]]),
                     dict(base, target=[[0], [1, 1]])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli_and_decimal_exactness(self):
        def run(source, raw=None):
            return subprocess.run([sys.executable, "-B", str(BASE/"primitives.py"), source],
                                  input=raw, text=True, capture_output=True)

        out = run(str(SAMPLE))
        self.assertEqual(out.returncode, 0)
        self.assertEqual(json.loads(out.stdout)["error"]["sup"], "1/3")
        raw = '{"mesh":[0,1], "area":[[0,1]], "target":[[0,1.0000000000000000000001]]}'
        fail = run("-", raw)
        self.assertEqual(fail.returncode, 1)
        self.assertFalse(json.loads(fail.stdout)["verified"])
        self.assertEqual(run("-", json.dumps(constant("1/3"))).returncode, 0)
        self.assertEqual(run("-", "{").returncode, 2)
        self.assertEqual(run("-", "null").returncode, 2)


if __name__ == "__main__":
    unittest.main()
