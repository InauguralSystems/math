"""Exact action bounds checked by clipping and closed-form ray minima."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import subprocess
import sys
import unittest

from anchored import _overlap_area
from convexaction import _body, _events, measure, ray_minimum
from directional import det
from endpoint import dot, sub


LAB = Path(__file__).resolve().parent
BOX = json.loads((LAB / "examples/box.json").read_text())
TRIANGLE = dict(xy=[[0, 0], [3, 0], [0, 2]])
PENTAGON = dict(polygon=[[2, 0], [4, 2], [1, 4], [-1, 3], [-1, 1]])


def clipped(poly, u):
    return _overlap_area(poly, [sub(p, u) for p in poly])


class ConvexActionTests(unittest.TestCase):
    def checked(self, data, k=1, bits=16):
        report = measure(data, k=k, bits=bits)
        lo, hi = report["lower"], report["upper"]
        poly, area, _ = _body(data)
        self.assertTrue(0 < lo <= hi <= area)
        self.assertLessEqual((hi-lo)*2**bits, area)
        u = report["lower_displacement"]
        self.assertEqual(ray_minimum(data, u, k=k), (lo, u))
        self.assertEqual(lo, clipped(poly, u)+F(k)*dot(u, u)/2)
        v = report["translation"]
        self.assertEqual(v, (-F(k)*u[1], F(k)*u[0]))
        score = area-clipped(poly, v)-dot(v, v)/(2*F(k))
        self.assertEqual(score, report["translation_score"])
        self.assertTrue(lo <= score <= hi)
        self.assertEqual(report["corners"] is not None, score == hi)
        if score == hi:
            p, q, r, t = report["corners"]
            self.assertEqual([sub(q, p), sub(r, t), sub(r, q), sub(t, p)], [u, u, v, v])
            for z in (p, q, r, t):
                self.assertEqual(min(det(sub(b, a), sub(z, a)) for a, b in pairwise(poly)), 0)
        return lo, hi

    def test_boxes_and_parallel_faces(self):
        for k, expected in [(1, F(1, 2)), ("1/2", F(1, 3)), (4, F(7, 8))]:
            self.assertEqual(self.checked(BOX, k), (expected, expected))
        long = dict(xy=[[0, 0], [4, 0], [4, 1], [0, 1]])
        self.assertEqual(self.checked(long), (F(7, 2), F(7, 2)))
        # On the long axis the minimum reaches the end of the overlap.
        self.assertEqual(ray_minimum(long, [-9, 0], k="1/8"), (1, (-4, 0)))
        self.assertEqual(ray_minimum(long, [0, 1]), (F(1, 2), (0, 1)))

    def test_nearly_square_box(self):
        a = F(101, 100)
        data = dict(xy=[[0, 0], [a, 0], [a, 1], [0, 1]])
        self.assertEqual(self.checked(data), (a-F(1, 2),)*2)
        self.assertEqual(measure(data)["lower_displacement"], (1, 0))

    def test_triangle_and_error_control(self):
        # A triangle has directional overlap A*(1-s/L)_+^2 for the
        # largest chord L. The minimizing value increases with L, so
        # its maximum occurs on the hypotenuse, of squared length 13.
        for k in (F(1, 7), F(1), F(19, 5)):
            exact = 3*13*k/(6+13*k)
            self.assertEqual(ray_minimum(TRIANGLE, [-3, 2], k=k)[0], exact)
            for bits in (1, 8, 24):
                lo, hi = self.checked(TRIANGLE, k, bits)
                self.assertTrue(lo <= exact <= hi)

    def test_overlap_spline_against_independent_clipping(self):
        for data in (BOX, TRIANGLE, PENTAGON):
            poly, _, _ = _body(data)
            for u, d in [((0, 0), (1, 0)), ((-1, 1), (0, -1)),
                         ((1, -2), (3, 1)), ((-8, -5), (2, 3)),
                         ((9, 9), (0, 1)), ((F(1, 3), 1), (F(2, 7), -1))]:
                events = _events(poly, u, d)
                knots = sorted(set(events) | {F(-4), F(0), F(1), F(4)})
                tests = knots+[(a+b)/2 for a, b in pairwise(knots)]
                for t in tests:
                    shift = tuple(x+t*y for x, y in zip(u, d))
                    area = sum((t-r)*(a*(t-r)+b)
                               for r, (a, b) in events.items() if t > r)
                    self.assertEqual(area, clipped(poly, shift))

    def test_nondyadic_rotation_and_subdivision(self):
        # A closed clockwise square with an extra vertex, translated by
        # a much larger distance than its side.
        scale = F(1, 10**24)
        raw = [(0, 0), (3, 4), (-1, 7), (F(-5, 2), 5), (-4, 3)]
        points = [(2+scale*F(x), -3+scale*y) for x, y in reversed(raw)]
        lo, hi = self.checked(dict(xy=points+[points[0]]), bits=20)
        self.assertTrue(lo <= 25*scale**2/2 <= hi)

    def test_sector_bounds_cover_other_rays(self):
        _, hi = self.checked(PENTAGON, k="2/3", bits=12)
        for i in range(-9, 10):
            for d in ([9, i], [i, 9]):
                value, _ = ray_minimum(PENTAGON, d, k="2/3")
                self.assertLessEqual(value, hi)

    def test_cli_array_and_decimal(self):
        raw = '[{"id":"box","xy":[[0,0],[0.1,0],["1/10",0.1],[0,0.1]]},'+json.dumps(BOX)+']'
        out = subprocess.check_output(
            [sys.executable, "-B", str(LAB / "convexaction.py"), "-", "--bits", "12",
             "--k", "1/2"], input=raw, text=True)
        a, b = json.loads(out)
        self.assertEqual((a["id"], b["id"]), ("box", 1))
        self.assertEqual((a["lower"], a["upper"]), ("1/300", "1/300"))
        self.assertEqual(b["bits"], 12)
        self.assertEqual(ray_minimum(BOX, b["lower_displacement"], k=b["k"])[0],
                         F(b["lower"]))

    def test_invalid(self):
        for data in (None, {}, dict(xy=[[0, 0], [3, 0], [1, 1], [0, 3]]),
                     dict(xy=[[0, 0], [1, 1], [0, 1], [1, 0]]),
                     dict(polygon=[[0, 0], [1, 0], [2, 0]])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                measure(data)
        for args in (dict(k=0), dict(k="-2/7"), dict(k=True),
                     dict(bits=0), dict(bits="3"), dict(bits=True)):
            with self.assertRaises(ValueError):
                measure(BOX, **args)
        with self.assertRaises(ValueError):
            ray_minimum(BOX, [0, 0])


if __name__ == "__main__":
    unittest.main()
