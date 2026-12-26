"""Exact checks of independent defect coordinates and complete leaf certificates."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from defect import _cells, _segments, check
from itinerary import _at


def defect(p, q, r, s):
    mx, my = ((x+y)/2 for x, y in zip(p, r))
    wx, wy = ((x-y)/2 for x, y in zip(p, r))
    return q[0]-mx+wy, q[1]-my-wx, s[0]-mx-wy, s[1]-my+wx


class DefectTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"defect.json").read_text())

    def verify_clocks(self, polygon, leaf, low, high):
        path = [tuple(map(F, point)) for point in polygon+polygon[:1]]
        for offset in product((-leaf["radius"], leaf["radius"]), repeat=4):
            e = tuple(x+y for x, y in zip(leaf["center"], offset))
            points = []
            for formula in leaf["clocks"]:
                t = formula["intercept"] + sum(a*b for a, b in zip(formula["slopes"], e))
                a, b = formula["interval"]
                self.assertTrue(low <= a <= t <= b <= high)
                points.append(_at(path, t))
            self.assertEqual(defect(*points), e)

    def test_union_of_closed_boxes(self):
        out = check(self.data, True)
        self.assertEqual((out["decision"], out["cells"], out["singular"]), ("covered", 81, 11))
        self.assertEqual(out["covered_boxes"], 16)
        half = F(3, 8)
        centers = {tuple(leaf["center"]) for leaf in out["certificate"]}
        self.assertEqual(centers, set(product((-half, half), repeat=4)))
        for leaf in out["certificate"]:
            self.assertEqual((leaf["arc"], leaf["radius"]), (0, half))
            self.verify_clocks(self.data["polygon"], leaf, 0, 3)

    def test_no_subdivision_is_inconclusive(self):
        out = check(dict(self.data, depth=0))
        self.assertEqual((out["decision"], out["unresolved_boxes"]), ("undecided", 1))
        self.assertNotIn("witness", out)

    def test_uncovered(self):
        out = check(dict(self.data, radius="9/4"))
        self.assertEqual(out["decision"], "uncovered")
        self.assertEqual(out["witness"], [F(-9, 4), F(9, 4), F(9, 4), F(9, 4)])
        out = check(dict(self.data, radius=5))
        self.assertEqual(out["decision"], "uncovered")
        # The two vertical defects sum to Q_y+S_y-P_y-R_y, in [-8,8].
        self.assertGreater(abs(out["witness"][1]+out["witness"][3]), 8)

    def test_singular_image(self):
        path = [tuple(map(F, p)) for p in [[0,0], [4,0], [1,3], [0,0]]]
        cell, = _cells([_segments(path, [0,1])], 1)
        self.assertFalse(cell.inverse)
        self.assertTrue(cell.contains((0, 0, 0, 0)))
        self.assertTrue(cell.contains((8, 0, 8, 0)))
        # The two vertical outputs cancel on this edge. A coordinate box
        # test alone cannot separate this point from the actual image.
        self.assertTrue(cell.intersects((0, 1, 0, 1), 0))
        self.assertFalse(cell.contains((0, 1, 0, 1)))
        # Consistent affine equations but no solution inside the parameter cube.
        self.assertTrue(cell.intersects((8, 0, -8, 0), 0))
        self.assertFalse(cell.contains((8, 0, -8, 0)))

    def test_partial_wrapped_clock_intervals(self):
        p = self.data["polygon"]
        rotated = p[1:]+p[:1]
        data = dict(polygon=rotated, arcs=[["1/2", 1], ["57/8", "15/8"]], radius="1/8", depth=0)
        out = check(data, True)
        self.assertEqual(out["decision"], "covered")
        leaf, = out["certificate"]
        self.assertEqual(leaf["arc"], 1)
        self.verify_clocks(rotated, leaf, F(57, 8), F(79, 8))

    def test_separate_arcs(self):
        out = check(dict(self.data, arcs=[[0, 1], [1, 2], [2, 3]], radius="1/8"))
        self.assertEqual((out["decision"], out["cells"]), ("uncovered", 3))

    def test_invalid_inputs(self):
        for kwargs in [dict(arcs=[]), dict(arcs=[[0, 8]]), dict(arcs=[[1]]),
                       dict(arcs=[[False, 1]]), dict(radius=0), dict(radius="1/0"),
                       dict(depth=-1), dict(depth=True)]:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                check(dict(self.data, **kwargs))
