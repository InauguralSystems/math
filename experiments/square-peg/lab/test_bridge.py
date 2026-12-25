"""Proof draft A74 / L97. Angular labels, the cutoff and conditional parity."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import bridge
import prism
import search

HERE = Path(__file__).resolve().parent
EXAMPLE = HERE / "examples" / "bridge.json"
DATA = json.loads(EXAMPLE.read_text())


class BridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.case = bridge.check(DATA)

    def test_example(self):
        result = self.case
        self.assertTrue(result["regular"])
        self.assertEqual(result["winding"], -1)
        self.assertEqual(result["parities"], dict(
            x_zero=0, z_zero=0, x_common=0, z_common=0, y_G=1,
            selected_common=0, complementary_common=0))
        x, = [h for h in result["hits"] if h["gap"] == "x"]
        self.assertEqual(x["labels"], (0, 0, 0, 0, 0, 1))
        self.assertFalse(x["G"])
        self.assertEqual(x["indices"], (0, 1))
        self.assertEqual((x["X"], x["Y"]), (0, 1))
        self.assertEqual(result["violations"], ["refined three-gap balance",
                                                "common-index cuts"])
        path = DATA["polygon"]+DATA["polygon"][:1]
        squares = search.search(dict(P=path, Q=path, T=path))
        self.assertEqual(squares["counts"]["ambiguous"], 0)
        self.assertEqual(len(squares["squares"]), 9)

    def test_both_orders_and_ties(self):
        hits = self.case["hits"]
        self.assertEqual({h["order"] for h in hits}, {"UPQ", "UQP"})
        ties = [h for h in hits if h["gap"] == "z" and h["X"] == h["Y"]]
        self.assertEqual(len(ties), 5)
        self.assertTrue(all(not h["selected"] for h in ties))
        self.assertEqual(sum(h["entry"] for h in ties if h["common"]), 0)
        other = bridge.check(dict(DATA, gap="2/17"))
        ties = [h for h in other["hits"] if h["gap"] == "x" and h["X"] == h["Y"]]
        self.assertTrue(ties and all(h["selected"] for h in ties))
        self.assertIn("zero-defect or diagonal parity", other["violations"])

    def test_prism_agreement_and_shifted_cuts(self):
        base = prism.check(DATA)
        plain = [{k: h[k] for k in ("gap", "times", "component", "entry", "order")}
                 for h in self.case["hits"]]
        self.assertEqual(plain, base["hits"])
        for h in self.case["hits"]:
            if h["gap"] == "y":
                continue
            r, u, p, v = h["side_defects"]
            self.assertEqual(h["indices"], (v-r, p-u))
            X, Y = h["X"], h["Y"]
            for q in range(-5, 6):
                diag = X-Y >= q-r-p if h["gap"] == "x" else Y-X >= 1+q-r-p
                self.assertEqual(h["L"] <= -1-2*q, diag)

    def test_lift_intervals(self):
        for hit in self.case["hits"]:
            a, b, c, d, n, g = hit["labels"]
            m = -a-c
            self.assertEqual(hit["G"], (a-c in (0, 1) and hit["diagonal_level"] == m))
            self.assertEqual(hit["diagonal_level"], g-2*n)

    def test_balanced_control(self):
        result = bridge.check(dict(polygon=[[0, 0], [7, 0], [-1, 3]], gap="7/19"))
        self.assertTrue(result["regular"])
        self.assertFalse(result["violations"])
        self.assertEqual(result["parities"]["x_zero"], 1)
        self.assertEqual(result["parities"]["y_G"], 0)

    def test_clock_and_similarity(self):
        p = DATA["polygon"]
        moved = [[F(2*x-y, 3)-7, F(x+2*y, 3)+5] for x, y in p[1:]+p[:1]]
        other = bridge.check(dict(xy=moved+moved[:1], gap=DATA["gap"]))
        self.assertEqual(other["parities"], self.case["parities"])
        def states(v):
            return sorted((h["gap"], h["entry"], h["labels"], h["X"], h["Y"])
                          for h in v["hits"])
        self.assertEqual(states(other), states(self.case))

    def test_route_across_notch(self):
        path = [(0, 0), (6, 0), (6, 6), (4, 6), (4, 2),
                (2, 2), (2, 6), (0, 6), (0, 0)]
        poly = [tuple(map(F, p)) for p in path]
        # Cross the notch from the left interior to an opposite boundary.
        self.assertEqual(bridge._first(poly, (F(1), F(4)), (F(6), F(4))), F(11, 2))
        # Along a collinear shelf the first contact is a vertex.
        self.assertEqual(bridge._first(poly, (F(1), F(2)), (F(6), F(2))), 5)
        self.assertEqual(bridge._first(poly, (F(1), F(1)), (F(0), F(0))), 0)

    def test_irregular_and_invalid(self):
        report = bridge.check(dict(polygon=[[0, 0], [7, 0], [0, 3]], gap="7/19"))
        self.assertFalse(report["regular"])
        self.assertIn("reason", report)
        self.assertNotIn("violations", report)
        for d in ({}, None, dict(DATA, gap=0), dict(DATA, polygon=DATA["polygon"][::-1])):
            with self.assertRaises(ValueError):
                bridge.check(d)

    def test_cli(self):
        def run(*args, data=""):
            return subprocess.run([sys.executable, "-B", str(HERE/"bridge.py"), *args],
                                  input=data, text=True, capture_output=True)
        file_result = run(str(EXAMPLE))
        self.assertEqual(file_result.returncode, 0)
        self.assertEqual(file_result.stdout, run("-", data=EXAMPLE.read_text()).stdout)
        self.assertEqual(run("-", data="[]").returncode, 2)


if __name__ == "__main__":
    unittest.main()
