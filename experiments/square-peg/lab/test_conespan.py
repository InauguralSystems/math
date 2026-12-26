"""Exact controls for the rotating-cone estimate, including its equality case."""
from fractions import Fraction as F
import unittest

from conespan import _below, _cover, _far, _nearest, _separated, measure


def arm(h=F(9, 10)):
    return [(-1, -1), (1, -1), (1, -h), (F(5, 2), -h),
            (F(5, 2), h), (1, h), (1, 1), (-1, 1)]


class ConeSpanTests(unittest.TestCase):
    def test_separating_polygon(self):
        points = arm()
        # Both corners lie in the horizontal cone. Their span exceeds
        # 1 + 1/sqrt(2), already defeating the old condition at this observer.
        x, h = points[4]
        self.assertGreater(x*x + h*h, 6)
        self.assertLess((1+h/x)**2, 2)
        self.assertGreater(2*(2*h-1)**2, 1)
        coarse = measure(dict(polygon=points), (0, 0), bits=1)
        self.assertFalse(coarse["certified"])
        self.assertIsNone(coarse["side_lower_squared"])
        result = measure(dict(polygon=points), (0, 0), bits=8)
        self.assertEqual(result["clearance_squared"], 1)
        self.assertGreaterEqual(result["span_upper_squared"], (2*h)**2)
        self.assertLess(result["span_upper_squared"], F(10, 3))
        self.assertTrue(result["certified"])
        self.assertEqual(result["side_lower_squared"], 2)
        self.assertFalse(measure(dict(xy=arm(F(99, 100))), (0, 0))["certified"])

    def test_tilt_by_half_angle_identity(self):
        # p=1, (a-1)(b-1)=2 enforces the base angle. Compute the tilt
        # by the dot product of (c,a) and (c,b), without the arctan bound.
        for t in [F(1, 100), F(1, 2), F(7, 5), F(99, 70), F(10), F(200)]:
            a, b = 1+t, 1+2/t
            y = a+b
            self.assertEqual(a*b-1, y)
            r2 = min(1+a*a, 1+b*b)
            self.assertGreater(4*a*b-2*r2, 0)
            self.assertGreater((4*a*b-2*r2)**2, 2*r2**2)
            for ratio in [1+F(1, 10**25), F(3, 2), F(10**3)]:
                c = 1 + ratio*y
                cos2_squared = (c*c+a*b)**2 / ((c*c+a*a)*(c*c+b*b))
                # y^2 cos^2(alpha) >= 4ab iff cos(2alpha) >= 8ab/y^2 - 1.
                rhs = 8*a*b/y**2 - 1
                if rhs > 0:
                    self.assertGreater(cos2_squared, rhs**2)

    def test_symmetric_hit_attains_cutoff(self):
        # Exact arithmetic on pairs representing x + y sqrt(2).
        def mul(u, v):
            x, y = u
            z, w = v
            return x*z+2*y*w, x*w+y*z

        # a=b=1, y=2, p=sqrt(2)-1. The bisector has zero tilt for every x>2.
        p = (-1, 1)
        h, k = mul(p, p)
        self.assertEqual((1-h, -k), mul(p, (2, 0)))  # ab - p^2 = py
        self.assertEqual(mul((2, 1), (1+h, k)), (4, 0))  # (2+sqrt(2)) r^2 = y^2
        # Rational bracketing narrower than machine precision.
        u, v = 1, 1
        for _ in range(32):
            u, v = u+2*v, u+v
            self.assertEqual(_below(2+F(u, v), 1), u*u-2*v*v < 0)
            self.assertEqual(_far((1+F(u, v), 0), 1), u*u-2*v*v > 0)

    def test_whole_edges_and_angle_cut(self):
        # Both ends are far, but the midpoint is not. Enclose both components.
        edge = ((F(-4), F(1)), (F(4), F(1)))
        foot = _nearest(*edge)
        self.assertEqual(foot, (0, 1))
        parts = list(_cover(edge, foot, 1, 16))
        self.assertEqual(len(parts), 2)
        for near, far in parts:
            self.assertFalse(_far(near, 1))
            self.assertTrue(_far(far, 1))
        self.assertTrue(_separated(*parts))
        ray = ((3, 0), (4, 0))
        self.assertTrue(_separated(ray, ((3, 3), (0, 5))))
        self.assertFalse(_separated(ray, ((3, 3), (3, -3))))

    def test_similarity_and_reversal(self):
        scale = F(1, 10**15)
        moved = [(4+scale*(3*x-4*y), 7+scale*(4*x+3*y)) for x, y in arm()[::-1]]
        ref = measure(dict(xy=arm()), (0, 0))
        res = measure(dict(polygon=moved+[moved[0]], origin=[4, 7]))
        for field in ("clearance_squared", "span_upper_squared", "side_lower_squared"):
            self.assertEqual(res[field], 25*scale**2*ref[field])

    def test_empty_and_invalid(self):
        box = dict(xy=[(0, 0), (1, 0), (1, 1), (0, 1)])
        res = measure(box, ("1/2", "1/2"))
        self.assertEqual(res["span_upper_squared"], 0)
        self.assertEqual(res["side_lower_squared"], F(1, 2))
        for bad in [(0, 0), (0, "1/2"), (2, 3), None]:
            with self.assertRaises(ValueError):
                measure(box, bad)
        with self.assertRaises(ValueError):
            measure(dict(xy=[(0, 0), (1, 1), (1, 0), (0, 1)]), (0, 0))
        with self.assertRaises(ValueError):
            measure(box, ("1/2", "1/2"), bits=-1)
