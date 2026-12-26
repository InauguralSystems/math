from fractions import Fraction as F
from itertools import pairwise, product
from math import ceil
import unittest

from spiralpairs import (GROWTH, TOL, U, band_bounds, box, chain, check,
                         circle_comparison, sqrt_bounds)


class SpiralPairsTests(unittest.TestCase):
    def test_rational_enclosures(self):
        data = check()
        self.assertEqual(data["integers"], [10000, 10200, 10404, 10613, 10826, 11043])
        q = circle_comparison()
        self.assertLess(q["height_error_upper"], TOL)
        self.assertLess(q["slope_error_upper"], TOL)
        self.assertLess(data["abs_B_plus_two_pi_N_upper"], 32)
        bounds = data["full_interval"]
        for key, maximum in (("J_prime", -19), ("d_h_prime_plus_h", -1),
                             ("determinant", -5), ("a", -F(1, 4))):
            self.assertLess(bounds[key][1], maximum)
        self.assertGreater(bounds["b"][0], F(1, 4))
        for key, ideal in (("J_at_one_quarter", 96), ("J_at_one_half", 91)):
            a, b = data[key]
            self.assertTrue(ideal-F(1, 5000) < a < ideal < b < ideal+F(1, 5000))

    def test_rational_unit_circle_and_extreme_errors(self):
        # Rational u, sqrt(1-u^2) from tangent half-angle parameters.
        for t in (F(1, 7), F(1, 6), F(1, 5), F(1, 4)):
            u, v = 2*t/(1+t*t), (1-t*t)/(1+t*t)
            self.assertEqual(u*u+v*v, 1)
            bounds = box(u, u)
            for dy, dx, da, db in product((-TOL, TOL), repeat=4):
                h = v+(dy-dx)/2
                a, b = -u/v+da, u/v+db
                hp, d = (a-b)/2, 10-u
                for key, value in (("J", d*d+h*h), ("J_prime", 2*(h*hp-d)),
                                   ("d_h_prime_plus_h", d*hp+h),
                                   ("determinant", d*(a-b)+2*h*a*b)):
                    lo, hi = bounds[key]
                    self.assertTrue(lo <= value <= hi, key)

    def test_normalized_order_and_root_sizes(self):
        data = check()["ratio_test"]
        self.assertEqual(data["relative_error"], F(99, 80000))
        self.assertLess(data["R_left_normalized"][1], data["previous_target_normalized"][0])
        self.assertLess(data["previous_target_normalized"][1], F(1, 93))
        self.assertLess(F(1, 93), data["R_right_normalized"][0])
        a, b = data["lower_scale_J"]
        x, y = data["upper_scale_J"]
        self.assertTrue(F("92.5") < a < b < F("93.5") < F("94.5") < x < y < F("95.5"))
        self.assertTrue(F(".97") < data["next_scale_squared_ratio"][0])
        self.assertLess(data["next_scale_squared_ratio"][1], F(".99"))

    def test_extreme_ratio_inputs(self):
        report = check()
        band = report["ratio_test"]
        for prev, n in pairwise(chain(10001, 200)):
            self.assertEqual(n, ceil(GROWTH*prev))
            self.assertTrue(band["N_over_previous"][0] <= F(n, prev)
                            <= band["N_over_previous"][1])
            # Test box corners with pi replaced even by its crude endpoints.
            for period, err, beta in product((6, 8), (-50, 50), (0, F(1, 4))):
                for key, count in (("lower_scale_J", n), ("upper_scale_J", prev)):
                    r = (period*n-err)/(F(period*count, 93)+beta)
                    lo, hi = band[key]
                    self.assertTrue(lo <= r <= hi, key)

    def test_sqrt_rounding(self):
        self.assertEqual(sqrt_bounds(F(9, 16)), (F(3, 4), F(3, 4)))
        lo, hi = sqrt_bounds(F(15, 16))
        self.assertTrue(lo**2 < F(15, 16) < hi**2)
        self.assertEqual(hi-lo, F(1, 10**8))

    def test_negative_controls(self):
        for seed, bands in ((9999, 2), (10000, 0), (10000, True)):
            with self.assertRaises(ValueError):
                check(seed, bands)
        with self.assertRaises(ValueError):
            box(0, U[1])
        with self.assertRaises(ValueError):
            sqrt_bounds(-1)
        data = check()
        left, right = data["J_at_one_quarter"], data["J_at_one_half"]
        ratio = data["ratio_test"]["N_over_previous"]
        for args in ((right, left, ratio), (left, right, (1, 1)),
                     (left, right, (F(51, 50), F(11, 10))),
                     (left, right, ratio, 1000)):
            with self.assertRaises(ArithmeticError):
                band_bounds(*args)


if __name__ == "__main__":
    unittest.main()
