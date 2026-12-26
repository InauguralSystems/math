"""Exact checks of independent defect coordinates and complete leaf certificates."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from defect import _cells, _gap_bounds, _segments, check
from itinerary import _at
from squarephase import _prefix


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

    def test_phase_endpoint_and_zero_witness(self):
        data = dict(self.data, radius="1/8", depth=0)
        out = check(dict(data, min_gap="69/8"), True)
        self.assertEqual((out["decision"], out["area"]), ("covered", 23))
        leaf, = out["certificate"]
        self.assertEqual(leaf["phase"]["gap_range"], (F(69, 8), F(75, 8)))
        self.assertEqual(leaf["phase"]["slopes"], [0, F(-3, 4), F(-3, 2), F(3, 4)])
        self.assertEqual(check(dict(data, min_gap=0))["decision"], check(data)["decision"])
        out = check(dict(data, min_gap="90001/10000"))
        self.assertEqual((out["decision"], out["witness"]), ("uncovered", [0]*4))

    def test_signed_phase_on_wrapping_arc(self):
        # Reverse orientation and move the seam inside the chosen arc.
        p = self.data["polygon"]
        path = p[1::-1]+p[:1:-1]
        out = check(dict(polygon=path, arcs=[[6, 1]], radius="1/8", min_gap=8), True)
        leaf, = out["certificate"]
        vertices = [tuple(map(F, v)) for v in path+path[:1]]
        prefix = _prefix(vertices)
        self.assertEqual(prefix[-1], -23)
        for e in product((-F(1, 8), F(1, 8)), repeat=4):
            def evaluate(form):
                return form["intercept"]+sum(x*y for x, y in zip(e, form["slopes"]))
            value = 0
            for sign, form in zip((-1, 1, -1, 1), leaf["clocks"]):
                t = evaluate(form)
                # Direct shoelace on the lifted path to this point.
                partial = (vertices[:-1]*2)[:int(t)+1]+[_at(vertices, t)]
                value += sign*_prefix(partial)[-1]
            self.assertEqual(value, evaluate(leaf["phase"]))
            gap = min(value % 23, (-value) % 23)
            self.assertEqual(gap, min(map(evaluate, leaf["gap_planes"])))
            self.assertGreaterEqual(gap, 8)

    def test_singular_phase_interior(self):
        path = [tuple(map(F, p)) for p in [[0,0], [4,0], [4,4], [0,4], [0,0]]]
        cell = next(c for c in _cells([_segments(path, [0,3])], 1)
                    if [a for a, _ in c.intervals] == [0, 2, 0, 2])
        self.assertFalse(cell.inverse)
        # For e=((0,4),(0,4)), P=R=(x,0), Q=S=(x,4), 0<=x<=4.
        # B=32-4x, so the endpoint gaps are zero but the interior reaches 8.
        cell.set_phase(_prefix(path), F(8))
        self.assertTrue(cell.contains((0, 8, 0, 8)))
        cell.set_phase(_prefix(path), F(801, 100))
        self.assertFalse(cell.contains((0, 8, 0, 8)))

    def test_gap_interval_turns(self):
        for lo, hi, expected in [(-1, 1, (0, 1)), (4, 6, (4, 5)), (-15, -14, (4, 5)),
                                 (5, 5, (5, 5)), (-10, 0, (0, 5)), (8, 10, (0, 2))]:
            self.assertEqual(_gap_bounds(F(lo), F(hi), F(10)), expected)

    def test_absolute_phase_and_open_end(self):
        p = self.data["polygon"]
        for geometry, sign in [(dict(path=p[:4]), 1), (dict(path=p[:4][::-1]), -1),
                               (dict(path=p[:4], arcs=[["1/8","23/8"]]), 1),
                               (dict(polygon=p[1:]+p[:1], arcs=[[7,2]]), 1)]:
            data = dict(geometry, min_absolute="69/8", radius="1/8", depth=0)
            out = check(data, True)
            self.assertEqual(out["decision"], "covered")
            self.assertNotIn("area", out)
            leaf, = out["certificate"]
            self.assertNotIn("gap_planes", leaf)
            self.assertEqual(leaf["phase"]["intercept"], sign*9)
            self.assertEqual(leaf["phase"]["absolute_range"], (F(69, 8), F(75, 8)))
        out = check(dict(path=p[:4], min_absolute=10, radius="1/8"))
        self.assertEqual(out["decision"], "uncovered")

    def test_zero_crossing_absolute_phase(self):
        # Translating the raw coordinates changes the off-square phase.
        p = [(F(x+100), F(y)) for x, y in self.data["polygon"][:4]]
        cell = next(c for c in _cells([_segments(p, [0, 3])], 4)
                    if [a for a, _ in c.intervals] == [0, 1, 1, 2])
        cell.set_phase(_prefix(p), F(1), absolute=True)
        zero = (0,)*4
        self.assertGreaterEqual(cell.clearance(zero), 1)
        lo, hi = cell.phase_interval(zero, 1)
        self.assertTrue(lo < -1 < 1 < hi)
        self.assertFalse(cell.covers(zero, 1))  # all values must pass
        self.assertTrue(cell.contains(zero))

        p = [tuple(map(F, z)) for z in [(-6,0), (-2,0), (-2,4), (-6,4)]]
        singular = next(c for c in _cells([_segments(p, [0, 3])], 1)
                        if [a for a, _ in c.intervals] == [0, 2, 0, 2])
        # Same fiber as the periodic test translated by -6. B fills [-8,8].
        singular.set_phase(_prefix(p), F(8), absolute=True)
        self.assertTrue(singular.contains((0, 8, 0, 8)))  # one value suffices
        singular.set_phase(_prefix(p), F(81, 10), absolute=True)
        self.assertFalse(singular.contains((0, 8, 0, 8)))

    def test_invalid_local_options(self):
        p = self.data["polygon"][:4]
        for options in [dict(arcs=[[2, 1]]), dict(arcs=[[0, 4]]), dict(min_gap=0),
                        dict(min_absolute=-1), dict(min_absolute=0, min_gap=0),
                        dict(polygon=self.data["polygon"]), dict(path=p+p[:1])]:
            with self.subTest(options=options), self.assertRaises(ValueError):
                check(dict(dict(path=p, radius="1/8"), **options))

    def test_invalid_inputs(self):
        for kwargs in [dict(arcs=[]), dict(arcs=[[0, 8]]), dict(arcs=[[1]]),
                       dict(arcs=[[False, 1]]), dict(radius=0), dict(radius="1/0"),
                       dict(min_gap=-1), dict(min_gap=False), dict(min_gap="1/0"),
                       dict(depth=-1), dict(depth=True)]:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                check(dict(self.data, **kwargs))
