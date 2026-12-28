"""Check scalar comparisons in A299 §§3,5 using exact rational arithmetic.

The inequalities are sufficient bounds, not interval simulations of the turns.
Run with python3 closestbridge/check_spiral_bounds.py from the lab directory.
"""
from fractions import Fraction as Q
from math import factorial
import unittest


def exp_lower(x, degree):
    """Taylor lower sum for exp(x), with x > 0."""
    return sum(Q(x) ** j / factorial(j) for j in range(degree + 1))


class SpiralBounds(unittest.TestCase):
    # Use 3.14 < pi < 22/7 throughout.
    pi_lo = Q("3.14")
    pi_hi = Q(22, 7)
    h0 = Q(1, 20000)  # upper bound on f(2)
    H = 3 * h0

    def test_start(self):
        self.assertGreater(exp_lower(10, 20), 1 / self.h0)
        self.assertLessEqual(10 * self.h0, Q("0.0005"))
        self.assertLess((1 + self.h0) / 2, Q("0.51"))
        self.assertGreater(exp_lower(Q(1, 2), 2), Q("1.5"))
        self.assertLess(4 * self.h0, 1)  # f(2)^1.5 < f(2)/2

    def test_large_squares(self):
        self.assertLess(2 * self.pi_hi * self.H, Q("0.01"))
        self.assertGreater(2 - self.pi_hi / 2 - Q("0.01"), Q("0.4"))
        self.assertGreater(exp_lower(Q("0.4"), 2), Q("1.4"))
        self.assertLess(3**5 * self.H**2, 1)  # 6 H^1.4 < 2H

    def test_leading_group(self):
        self.assertLess(7 * self.H, Q("0.0011"))
        self.assertGreater(exp_lower(Q("1.9"), 6), 6)
        # Divide the two comparisons by H, respectively H^2.
        # Use sqrt(2) < 3/2 in the first.
        self.assertLess(3 * self.H**5 + (1 + self.H) / 5,
                        (1 - self.H**5) * Q(2, 3))
        self.assertLess(3 * self.H**4, Q(1, 20))

    def test_coordinates(self):
        # |f'| < 0.0005, 0 <= u <= 7H or 14k. Both u bounds are < 0.002.
        self.assertLess(14 * self.h0, Q("0.002"))
        u, deriv = Q("0.002"), 10 * self.h0
        self.assertGreater(1 - u**2 / 2 - deriv * u, Q("0.99"))
        self.assertLess(1 + self.h0 + deriv * u, Q("1.01"))
        self.assertLess(deriv + (1 + self.h0) * u, Q("0.005"))

    def test_join(self):
        self.assertGreater(10 * exp_lower(2 * self.pi_lo - 2, 8), 500)
        # L exp(-.98 L) <= 6/(.98^3 L^2), L > 500.
        b = 6 / (Q("0.98")**3 * 500**2)
        self.assertLess(14 * b, Q(1, 2))
        self.assertLess(6 * b, Q("0.99"))  # k^5 < k^.98
        self.assertGreater(Q("0.99") * 500 / 2 - 15, 10 * Q("1.01"))
        self.assertLess(2 * self.h0, Q("0.01"))

    def test_two_spirals(self):
        # Integer examples in units of pi. The proof uses 5M <= N-3.
        for n in (8, 13, 24, 999, 10**9):
            m = (n - 3) // 5
            p, q = 2*m + Q(1, 4), 6*m + Q(3, 4)
            r, s = 10*m + Q(5, 4), 8*m + Q(7, 4)
            self.assertTrue(0 < p < q < s < r < 2*n - 2)
            self.assertEqual([(v - p) % 2 for v in (p, q, r, s)],
                             [0, Q(1, 2), 1, Q(3, 2)])
            self.assertEqual(q - p + s - r, 2*m + 1)


if __name__ == "__main__":
    unittest.main()
