"""Exact positive and negative controls for the L211 circle certificate."""
from fractions import Fraction as F
import json
import unittest

from circledefect import bracket, check


def unit(t):
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


class CircleDefectTests(unittest.TestCase):
    def assert_contains(self, bounds, value):
        self.assertTrue(bounds[0] <= value <= bounds[1], (bounds, value))

    def certified(self, u, v, **kwargs):
        result = check(u, v, **kwargs)
        self.assertEqual(result["status"], "certified")
        left, right, rate = (result[key] for key in ("F_left", "F_right", "dF_dtheta"))
        if left[1] < 0:
            self.assertGreater(min(right[0], rate[0]), 0)
        else:
            self.assertLess(max(right[1], rate[1]), 0)
            self.assertGreater(left[0], 0)
        self.assertGreater(result["abs_det_DE_lower"], 0)
        replay = json.loads(json.dumps(result, default=str))
        self.assertEqual(result, bracket(replay["u"], replay["v"], replay["chart"],
                                         replay["t"], replay["bits"]))
        return result

    def test_equal_errors_only_quadratic(self):
        for r in (F(1, 50), F(1, 10**90)):
            result = self.certified((r, 0), (r, 0), bits=12)
            for endpoint, key in zip(result["t"], ("F_left", "F_right")):
                c, s = unit(endpoint)
                self.assert_contains(result[key], 2*r*r*(c*c-s*s))
            for t in (*result["t"], sum(result["t"])/2):
                c, s = unit(t)
                self.assert_contains(result["dF_dtheta"], -8*r*r*c*s)

    def test_quarter_turn_errors_zero_second_harmonic(self):
        r = F(1, 100)
        self.certified((r, 0), (0, r))
        result = bracket((r, 0), (0, r), 1, (0, "1/2"))
        self.assertEqual(result["F_left"], (2*r, 2*r))
        self.assertLess(result["F_right"][1], 0)

    def test_tiny_unequal_and_opposite_chart_search(self):
        r = F(1, 10**90)
        self.certified((r, r), (r-r*r, r+r*r), bits=12)
        result = self.certified(("-2/5", "-2/5"), (0, 0))
        self.assertEqual(result["chart"], -1)

    def test_exact_root_at_chart_center(self):
        # In the rotating frame take P=i, Q=(-g,b), R=-i, S=1.
        # Their exact defect is ((1-g,b),0). Direct differentiation of
        # the four angular columns gives absolute determinant b/2.
        g, b = unit(F(1, 100))
        for chart in (1, -1):
            u = (chart*(1-g), chart*b)
            result = bracket(u, (0, 0), chart, ("-1/64", "1/64"))
            self.assert_contains(result["dF_dtheta"], 2*b/g)
            self.assertTrue(0 < result["abs_det_DE_lower"] <= b/2)
            for key, point in dict(P=(0, 1), Q=(-g, b), R=(0, -1), S=(1, 0)).items():
                for bounds, value in zip(result["rotating_frame"][key], point):
                    self.assert_contains(bounds, value)

    def test_nearly_singular_at_exact_root(self):
        t = F(1, 100)
        g, b = unit(t)
        u = (1-g, b)
        w = F(1, 2**100)
        # Same height on Q and S makes this particular root singular.
        self.assertIsNone(bracket(u, (g-1, b), 1, (-w, w), bits=240))
        h, d = unit(t+F(1, 10**25))
        result = bracket(u, (h-1, d), 1, (-w, w), bits=240)
        self.assert_contains(result["dF_dtheta"], 2*(b/g-d/h))
        self.assertLess(result["dF_dtheta"][1], 0)
        self.assertTrue(0 < result["abs_det_DE_lower"] <= abs(b*h-g*d)/2)
        self.certified(u, (h-1, d))

    def test_negative_controls(self):
        origin = (0, 0)
        for u in (origin, (1, 0), (1, 1), (True, 0), ("1/0", 0), (0.1, 0), (1,)):
            with self.subTest(u=u), self.assertRaises(ValueError):
                check(u, origin)
        u = ("1/100", 0)
        for options in (dict(bits=0), dict(depth=-1), dict(depth=True)):
            with self.assertRaises(ValueError):
                check(u, origin, **options)
        for chart, interval in ((0, (0, 1)), (1, (1, 0)), (-1, (0, "1/3"))):
            with self.assertRaises(ValueError):
                bracket(u, origin, chart, interval)
        self.assertEqual(check(u, u, depth=0)["status"], "inconclusive")


if __name__ == "__main__":
    unittest.main()
