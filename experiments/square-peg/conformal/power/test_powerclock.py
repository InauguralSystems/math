"""Regression checks for L193 and L194, using standard-library arithmetic."""
import unittest
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from itertools import combinations

if __package__:
    from . import spiral_certificate as certificate
    from . import spiral_observer as observer
else:
    import spiral_certificate as certificate
    import spiral_observer as observer


class PowerClockTests(unittest.TestCase):
    def test_uniform_boxes_and_angle_tests(self):
        # All six ranges include the limiting system and every depth up
        # to the specified endpoint. Check the enclosures in powerclock.md.
        cases = [
            ("0.002", "1e-14", (266931179, 267704246), (48284591, 48678121)),
            ("1e-5", "1e-16", (267315635, 267319502), (48480371, 48482340)),
            ("2e-9", "1e-20", (267317568, 267317569), (48481355, 48481356)),
        ]
        for radius, depth, tip, far in cases:
            for mode, expected in (("small", tip), ("large", far)):
                with self.subTest(mode=mode, depth=depth):
                    lo, hi = certificate.certify(mode, Q(radius), Q(depth), verbose=False)
                    self.assertGreaterEqual(lo, Q(expected[0], 10**8))
                    self.assertLessEqual(hi, Q(expected[1], 10**8))
                    self.assertLess(lo, hi)

    def test_too_small_box_fails(self):
        # A box fitting the small-depth band need not certify the full band.
        with self.assertRaises(AssertionError):
            certificate.certify("small", Q("2e-9"), Q("1e-14"), verbose=False)

    def test_angular_sector_rejects_a_bad_pair(self):
        # The first pair has |Im w| = 2.065 < 2.2, but its secant
        # violates the narrower real/imaginary sector comparison.
        x = [certificate.I(t) for t in (0, "1.5", 25, "-1.5", 2, 0, 4, 0)]
        with self.assertRaises(AssertionError) as err:
            certificate.angular_test(x)
        self.assertEqual(err.exception.args[0][:2], (1, 0))

    def test_observer_certificate(self):
        # Includes the actual trajectory, all recentering bounds, the
        # limiting pair comparison, and the determinant of the repeated arc.
        with redirect_stdout(StringIO()):
            observer.main()

    def test_disk_automorphism(self):
        # Exact rational check, independent of the interval implementation.
        a, r = Q(3, 5), Q(4, 5)
        c = a*(1-r*r)/(1-a*a*r*r)
        radius = r*(1-a*a)/(1-a*a*r*r)
        marks = [(r, 0), (0, r), (-r, 0), (0, -r)]

        def transform(point):
            x, y = point
            d = (1+a*x)**2 + (a*y)**2
            return ((a+x)*(1+a*x)+a*y*y)/d, (1-a*a)*y/d

        def norm2(p):
            return p[0]**2+p[1]**2

        def chord2(u, v):
            return (u[0]-v[0])**2+(u[1]-v[1])**2

        def reading2(u, v):
            return chord2(u, v)/((1-norm2(u))*(1-norm2(v)))

        def balance2(a, b, c, d):
            return chord2(d, a)*chord2(b, c)/(chord2(a, c)*chord2(b, d))

        moved = list(map(transform, marks))
        for z in moved:
            self.assertEqual(chord2(z, (c, 0)), radius**2)
        for i, j in combinations(range(4), 2):
            self.assertEqual(reading2(marks[i], marks[j]), reading2(moved[i], moved[j]))
        self.assertEqual(balance2(*moved), Q(1, 4))
        self.assertEqual(balance2(*marks), balance2(*moved))

    def test_shrinking_denominator(self):
        for n in (2, 10, 100):
            d = Q(1, 10**n)
            r, a = 1-d, 1-d*d
            radius = r*(1-a*a)/(1-a*a*r*r)
            relative_size = radius/(r*(1-a*a))
            self.assertLess(radius, 2*d)
            self.assertGreater(relative_size, 1/(3*d))
            # This path fails the exhaustion hypothesis.
            self.assertGreater(a*(1-r*r)/(1-a*a*r*r), Q(9, 10))


if __name__ == "__main__":
    unittest.main()
