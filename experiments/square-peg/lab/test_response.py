"""Finite geometry and differential checks, independent of level selection."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import unittest

from response import _range2, measure


UNIT = {"polygon": [(0, 0), (1, 0), (1, 1), (0, 1)]}
LAB = Path(__file__).resolve().parent


def minus(a, b):
    return a[0]-b[0], a[1]-b[1]


def cross(a, b):
    return a[0]*b[1]-a[1]*b[0]


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]


def arc_change(a, b, da, db):
    # Differentiate the forward primitive and determinant separately.
    return F(cross(b, db)-cross(a, da)+cross(da, b)+cross(a, db), 2)


class ResponseTests(unittest.TestCase):
    def test_nonradial_match_differential(self):
        p, q, r, s = (1, 2), (4, 6), (1, 10), (-2, 6)
        u, step = minus(q, p), minus(s, p)
        self.assertEqual(minus(r, s), u)
        v, grad, value = F(1, 2), (2, -2), F(7, 3)
        self.assertNotEqual(dot(step, u), 0)
        self.assertEqual((step[1], -step[0]), tuple(x+v*y for x, y in zip(u, grad)))
        p_out = F(p[1]+q[1], 2), -F(p[0]+q[0], 2)
        for k in range(9):  # Four independent planar velocities and dv.
            w = [int(j == k) for j in range(9)]
            dp, dq, dr, ds = (w[i:i+2] for i in range(0, 8, 2))
            di, do = minus(dr, ds), minus(dq, dp)
            dh = (arc_change(s, r, ds, dr)-arc_change(p, q, dp, dq)
                  + dot(u, di) + v*dot(grad, di) + value*w[-1])
            self.assertEqual(dh-value*w[-1], -dot(p_out, minus(di, do)))

    def test_clockwise_rotation_and_three_separate_constraints(self):
        def point(x, y):
            return x, x, y, y

        # The exact vector (3,4) must remain feasible before taking norms.
        p, q, r, s = point(1, 2), point(4, 6), point(0, 9), point(-3, 5)
        self.assertEqual(_range2(p, q, r, s, 0), (25, 25))
        for wrong in [(p, point(4, 7), r, s), (p, q, point(-1, 9), s),
                      (p, q, point(8, 3), point(5, -1))]:
            self.assertIsNone(_range2(*wrong, 0))

    def test_exhaustive_integer_box_oracle(self):
        boxes = [(0, 1, -1, 0), (1, 2, 0, 1), (-2, 0, 1, 1)]
        for p, q, r, s in product(boxes, repeat=4):
            for e in (0, 1):
                # Enumerate independent possible endpoint differences per
                # constraint, exactly matching the outer relaxation.
                def values(a, b, rotate=False):
                    for x in range(a[0]-b[1]-e, a[1]-b[0]+e+1):
                        for y in range(a[2]-b[3]-e, a[3]-b[2]+e+1):
                            yield (y, -x) if rotate else (x, y)
                possible = set(values(q, p)) & set(values(r, s)) & set(values(s, p, True))
                lengths = [dot(u, u) for u in possible]
                expected = (min(lengths), max(lengths)) if lengths else None
                self.assertEqual(_range2(p, q, r, s, e), expected)

    def test_boundary_and_factor_two(self):
        # At the four unit corners u=(1+e,0) meets all three tolerances.
        g, d = F(1, 100), F(1, 50)
        radius = 1+g+2*d
        result = measure(UNIT, g, d, radius, radius, parts=2)
        self.assertEqual(result["error"], F(1, 20))
        self.assertEqual(result["side_squared_upper"], radius**2)
        self.assertEqual(result["action_change_squared_upper"], (g*radius)**2)
        self.assertEqual(measure(UNIT, 0)["action_change_squared_upper"], 0)

    def test_refinement_and_nonvertex_square(self):
        triangle = {"xy": [(0, 0), (3, 0), (0, 4)]}
        bounds = [measure(triangle, 0, parts=n)["side_squared_upper"]
                  for n in (1, 2, 4, 8)]
        self.assertEqual(bounds, sorted(bounds, reverse=True))
        self.assertGreater(bounds[0], bounds[-1])
        self.assertGreaterEqual(bounds[-1], F(12, 7)**2)
        scale = F(2, 13)
        other = {"xy": [(5-scale*y, scale*x) for x, y in reversed(triangle["xy"])]}
        base = measure(triangle, F(1, 5), F(1, 10), parts=2)
        moved = measure(other, scale/5, scale/10, parts=2)
        self.assertEqual(moved["action_change_squared_upper"],
                         scale**4*base["action_change_squared_upper"])

    def test_fixed_support_cli(self):
        self.assertGreater(measure(UNIT, "1/100", "1/100", "6/5")["side_squared_upper"], 0)
        raw = subprocess.check_output([sys.executable, "-B", str(LAB/"response.py"),
                                       str(LAB/"examples/box.json"), "--gradient", "1/100",
                                       "--delta", "1/100", "--inner", "6/5", "--parts", "2"],
                                      text=True)
        out = json.loads(raw)
        self.assertEqual(out["error"], "3/100")
        self.assertEqual(out["action_change_squared_upper"], "0")

    def test_invalid_bounds_and_polygon(self):
        for args in ((-1,), (1, -1), (1, 0, -1), (1, 0, 2, 1), (1, 0, 0, 1, 0)):
            with self.assertRaises(ValueError):
                measure(UNIT, *args)
        with self.assertRaises(ValueError):
            measure({"xy": [(0, 0), (1, 1), (0, 1), (1, 0)]}, 1)


if __name__ == "__main__":
    unittest.main()
