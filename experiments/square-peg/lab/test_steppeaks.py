"""Exact C36 bounds and independent rational controls for the recovered vertices."""
from fractions import Fraction as F
import unittest

from steppeaks import CASES, FREQUENCY, RADIUS, check


class StepPeaksTest(unittest.TestCase):
    def test_boxes(self):
        out = check()
        self.assertEqual(out["phase_span_min"], F(500, 251))
        self.assertEqual(out["trough_max"], F(251, 250))
        self.assertEqual(out["peak_min"], F(988, 125))
        self.assertEqual(out["square_phase_drop_min"], F(19_999_501, 998))
        self.assertEqual(out["boxes"], [
            {"B": [1, 2], "center_U": [F(19, 10), F(81, 25)],
             "center_W": [F(347, 100), 4]},
            {"B": [2, 8], "center_U": [F(8, 5), F(73, 10)],
             "center_W": [F(97, 25), 7]},
        ])

    def test_phase_boundary(self):
        self.assertEqual(check(7_530_000)["phase_span_min"], F(3, 2))
        with self.assertRaisesRegex(ValueError, "phase span"):
            check(7_529_999)
        with self.assertRaisesRegex(ValueError, "phase span"):
            check(radius=RADIUS/2)
        self.assertEqual(check(2*FREQUENCY, RADIUS/2)["phase_span_min"], F(500, 251))

    def test_geometry_boundary(self):
        with self.assertRaisesRegex(ValueError, "cosine error"):
            check(radius=2*RADIUS)
        with self.assertRaisesRegex(ValueError, "box d"):
            check(radius=F(3, 10))

    def test_input(self):
        for value in (True, 0, 1e7, -1):
            with self.assertRaises(ValueError):
                check(frequency=value)
        for value in (False, -1, 0, 0.0001):
            with self.assertRaises(ValueError):
                check(radius=value)

    def test_rotation_inverse_and_cuts(self):
        # Rational points near each design angle on the unit circle.
        for case, p in zip(CASES, (F(208712, 10**6), F(101021, 10**6))):
            low, high, k, c0 = case
            c, sine = 2*p/(1+p*p), (1-p*p)/(1+p*p)
            self.assertEqual(c*c + sine*sine, 1)
            self.assertLess(abs(c - c0), F(1, 10**5))
            for b in (low, high):
                h = F(b+2)
                d = k*h
                s, z = -c*d-sine*h, d+c*d-sine*h
                self.assertEqual((z-s-d)/(2*d), c)
                self.assertEqual((d-s-z)/(2*sine), h)
                u, w = b+c*h-sine*d, 2+c*h+sine*d
                self.assertTrue(s < z < 0 < d)
                # Directions V->S, V->R and R->Q in normalized coordinates.
                left, base, right = (s, u-b), (d, -h), (z-d, -w+2)
                for first, second in ((left, base), (base, right)):
                    x, y = first
                    X, Y = second
                    self.assertEqual(x*x+y*y, d*d+h*h)
                    self.assertEqual(X*X+Y*Y, d*d+h*h)
                    self.assertEqual(x*X+y*Y, -c*(d*d+h*h) if first == left
                                     else c*(d*d+h*h))
                self.assertEqual(d*left[1]-s*base[1], -sine*(d*d+h*h))
                self.assertTrue(-s > 0 and z-s > 0)        # S
                self.assertTrue(w-2 > 0 and u+w > 0)       # Q
                self.assertTrue(-d < 0 and right[0] < 0)   # R
