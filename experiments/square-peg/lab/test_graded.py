"""Exact checks on the lifted tangent test for squares."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from graded import _angle, _add, _directions, _interval, _negative, check


def example(name):
    return json.loads((Path(__file__).parent/"examples"/(name+".json")).read_text())


class GradedTest(unittest.TestCase):
    def test_exact_angles(self):
        self.assertEqual(_add(_angle((1, 3)), _angle((3, 1))), (1, 0))
        self.assertEqual(_add((3, 1), (3, 1)), (7, 0))
        for v in ((2, -1), (1, 2), (-3, 4), (-1, -2), (0, -1)):
            a = _angle(v)
            self.assertEqual(_add(a, _negative(a)), (0, 0))
        self.assertLess(_angle((10**100, -1)), (4, 0))

    def test_clock_seam(self):
        p = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
        directions = _directions(p)
        self.assertEqual(_interval(0, *directions)[:2], ((-1, 0), (0, 0)))
        self.assertEqual(_interval(F(1, 5), *directions)[:2], ((0, 0), (0, 0)))
        with self.assertRaises(ValueError):
            _directions(p[::-1])

    def test_independent_rejections(self):
        result = check(example("fourgood"))
        self.assertEqual((result["isolated_positive_phase"], result["isolated_pass"],
                          result["isolated_reference_pass"]), (13, 10, 7))
        self.assertEqual(result["family_samples_only"], [])
        labels = [l for r in result["isolated_squares"] for l in r["labels"]]
        self.assertTrue(all(l["transverse_on_edges"] for l in labels))
        self.assertEqual({(l["angle_ok"], l["sign_ok"]) for l in labels},
                         {(True, True), (False, True), (True, False), (False, False)})
        self.assertTrue(any(l["passes"] and l["k"] < 0 for l in labels))
        for row in result["isolated_squares"]:
            phases = [l["c_over_pi"] for l in row["labels"]]
            self.assertEqual(sum(phases), 1)
            self.assertEqual(min(phases), row["gap_fraction"])

    def test_reparameterizations_and_scale(self):
        p = example("fourgood")["polygon"]

        def invariant(poly):
            rows = check(dict(polygon=poly))["isolated_squares"]
            return sorted((r["gap_fraction"], r["passes"], r["passes_as_reference"]) for r in rows)

        ref = invariant(p)
        for q in (p[::-1], p[2:]+p[:2], [[17-3*y, 11+3*x] for x, y in p]):
            self.assertEqual(invariant(q), ref)

    def test_boundary_and_family(self):
        row = check(example("squarephase"))["isolated_squares"][0]
        self.assertTrue(row["passes_as_reference"])
        self.assertEqual(row["gap_fraction"], F(1, 2))
        self.assertFalse(any(l["transverse_on_edges"] for l in row["labels"]))
        out = check(dict(polygon=[[0, 0], [4, 0], [4, 1], [0, 1]]))
        self.assertEqual(out["isolated"], 0)
        self.assertEqual(len(out["family_samples_only"]), 1)

    def test_invalid_clock(self):
        with self.assertRaises(ValueError):
            check(dict(polygon=[[0, 0], [1, 1], [0, 1], [1, 0]]))
