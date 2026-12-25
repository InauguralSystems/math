"""Proof draft A112. Exact checks independent of any rectangle existence claim."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from areaprofile import _envelope, check


DEMO = json.loads((Path(__file__).parent/"examples"/"areaprofile.json").read_text())


class AreaProfileTests(unittest.TestCase):
    def test_example(self):
        r = check(DEMO, True)
        self.assertEqual(r["radius_squared_lower"], F(3, 2))
        self.assertEqual(r["integral_only_lower"], 0)
        self.assertEqual(r["deleted_capacity"], 2)
        self.assertEqual([v["intercept"] for v in r["costs"]], [28, 26, 24])
        self.assertEqual(r["maximal_profile_at_bound"][-1], F(9, 4))

    def test_circle(self):
        for i, j in product(range(1, 6), repeat=2):
            caps = [4]*i+[None]*j+[4]*i
            self.assertEqual(check(dict(caps=caps, area_over_pi=4))["radius_squared_lower"], 4)

    def test_spare_capacity(self):
        r = check(dict(caps=[3, None, 3], area_over_pi=2), True)
        self.assertEqual(r["radius_squared_lower"], 0)
        self.assertEqual(r["maximal_profile_at_bound"], [0, 1, 1, 2])

    def test_inconsistent(self):
        r = check(dict(caps=[1, None, 1], area_over_pi=2))
        self.assertFalse(r["compatible"])
        self.assertNotIn("radius_squared_lower", r)

    def test_reverse(self):
        a = dict(caps=[4, 3, None, 2, 6], area_over_pi=2)
        self.assertEqual(check(a), check(dict(a, caps=[4, 2, None, 2, 4])))

    def test_numeric_recurrence(self):
        for caps in product((0, None, 2), repeat=5):
            formulas = _envelope(caps)
            for q in (F(0), F(3, 7), F(9, 2)):
                costs = [F(0)]
                for i, cap in enumerate(caps, 1):
                    v = min([costs[-1]+(q if cap is None else cap)]
                            + [costs[j]+costs[i-j] for j in range(1, i)])
                    costs.append(v)
                    self.assertEqual(min(k*q+c for k, c in formulas[i].items()), v)

    def test_invalid(self):
        for caps in ([None], [1, None], [1, None, 0, None, 1], [], [1, 2, 3],
                     [1, None, -1], [True, None, 1], ["1/0", None, 2]):
            with self.assertRaises(ValueError):
                check(dict(area_over_pi=1, caps=caps))
