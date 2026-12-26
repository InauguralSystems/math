import csv
from fractions import Fraction as F
from itertools import pairwise, product
import json
import unittest

from collarablation import PAIRS, RESULTS, RULES, VARIANTS, case, render


class CollarAblationTests(unittest.TestCase):
    def test_complete_cohort_and_paths(self):
        with RESULTS.open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        keys = [((int(r["a"]), int(r["b"])), r["variant"], r["rule"],
                 int(r["grid"]), r["threshold"]) for r in rows]
        self.assertEqual(len(keys), 324)
        self.assertCountEqual(keys, product(PAIRS, VARIANTS, RULES, (8, 16, 32), ("A/16", "A/8")))
        for r in rows:
            if not r["path"]:
                self.assertNotEqual(r["decision"], "clear")
                self.assertEqual(r["max_prefix_discrepancy"], "")
                continue
            path = [(F(x), F(y)) for x, y in json.loads(r["path"])]
            self.assertEqual((path[0][0], path[-1][0]), (1, 2))
            integral = maximum = F(0)
            for (x, y), (u, v) in pairwise(path):
                self.assertTrue(x == u or y == v)
                integral += (x*v-y*u)/2
                # H(1,start_y) - H(u,v) cancels the constant anchor.
                maximum = max(maximum, abs(integral+(path[0][1]-v)/2+v*(u-1)/2))
            self.assertEqual(maximum, F(r["max_prefix_discrepancy"]))
            self.assertEqual(r["decision"] == "clear", maximum <= F(r["h"])/2)

    def test_anchor_and_barrier_rule(self):
        # Even when every raw cell is marked, no barrier is recorded
        # without the designated continuous diagonal witness.
        full, geometry, frozen = case(5, 7, "early", 16, 16)
        self.assertEqual((full["f0"], frozen["f0"]), (5, F(5, 8)))
        self.assertEqual((full["diagonal_min_gap"], frozen["diagonal_min_gap"]),
                         (F(7, 32), F(125, 32)))
        self.assertEqual(full["marked"], geometry["marked"])
        self.assertEqual(full["decision"], "unresolved")
        self.assertEqual(geometry["decision"], "barrier")
        self.assertEqual(frozen["decision"], "barrier")

    def test_recompute_first_pair(self):
        rows = [r for variant in VARIANTS for r in case(5, 7, variant, 16, 16)]
        self.assertTrue(RESULTS.read_bytes().startswith(render(rows)))
        for full, frozen in ((rows[0], rows[2]), (rows[6], rows[8])):
            self.assertEqual(dict(full, rule="frozen_anchor"), frozen)


if __name__ == "__main__":
    unittest.main()
