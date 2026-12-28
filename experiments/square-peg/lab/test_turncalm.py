"""Finite checks for the turn-calm drafts. No sampling of deep exponential gaps."""
from fractions import Fraction as F
from itertools import product
from math import ceil
import unittest

from graded import _add, _angle, _determinant, _negative


def corrected_turn(vectors):
    """The base T + π/2 on one choice of lifts, in graded.py coordinates."""
    angle = (1, F(0))
    for j, v in enumerate(vectors):
        a = _angle(v)
        angle = _add(angle, a if j % 2 else _negative(a))
    return angle


class TurnCalmTest(unittest.TestCase):
    def test_return_and_single_pivot(self):
        # A299 gives actual angles in units of π. Use the angular depth
        # unchanged on U and let the geometric signs perform subtraction.
        for j in (20, 100, 1000):
            for n in (j*j, j**3):
                p, q = 2*n+F(1, 4), 6*n+F(3, 4)
                r, s = 10*n+F(5, 4), 8*n+F(7, 4)
                return_depth = (q-p+s-r)/2
                self.assertEqual(return_depth, n+F(1, 2))
                # C43 and a C44/C45 pivot n laps deep. Check A305 (2)
                # in full turns on the leading terms at scale 1/j, period π.
                # The error allowances here are examples, not uniform bounds
                # for arbitrary models. Either labeling has the same modulus.
                for depth in (return_depth, n):
                    min_turn = depth - 10
                    max_area_fraction = (depth + 10)*F(1, j*j)
                    self.assertGreater(min_turn, max_area_fraction + F(7, 4))

    def test_both_fold_branches(self):
        # A307 (4) permits all three old points to move. The first
        # inequality of (5) leaves .25 h of clearance on both grids.
        lo, hi = F(".54368"), F(".54370")
        polynomial = lambda u: u**3 + u**2 + u - 1
        self.assertLess(polynomial(lo), 0)
        self.assertGreater(polynomial(hi), 0)
        for denominator in (2*(1-hi), 2*lo):
            error = F("2.02")*(2*hi-1)/denominator
            for spacing in (1, F("1.45")):
                self.assertLess(error/spacing, F(".20"))
        self.assertLess(F("1.45")/2, F(".9"))
        self.assertGreater(1-F(".9")**2, F(".43")**2)

    def test_lock(self):
        # Height of the flattened lane determines every intersection in A308.
        for y, b in product(range(-5, 6), range(1, 5)):
            x, z = y+b, y-b
            X, Y = complex(x, 0), complex(100+y, b)
            Z, W = complex(100+z, 100), complex(y, 100-b)
            self.assertEqual(Z-Y, 1j*(Y-X))
            self.assertEqual(X+Z, W+Y)
            self.assertNotEqual(X+Z, (W+1j)+Y)

    def test_two_coil_margins(self):
        # Worst endpoints before the small perturbations in A309.
        self.assertGreater(9*F(49, 100)*F(160, 100)*F(64, 100), F(45, 10))
        self.assertGreater(F(45, 10), 4*F(101, 100))
        self.assertGreater(F(87, 1000)*F(80, 100)/4, F(15, 1000))
        self.assertLess(F(906, 100)*F(88, 1000)*F(160, 100), F(13, 10))
        self.assertGreater(2-F(13, 10)**2, F(55, 100)**2)

    def test_two_coil_lap_arithmetic(self):
        # Test the leading terms of A309 (4), period π. Circular input
        # directions at X,Z come from displacements p and -i p. The
        # reflected leg has opposite handedness. Try both legs at X.
        trials = 0
        for a, b in product(range(-3, 4), repeat=2):
            if a == b == 0:
                continue
            x, y, z, w = (-b, a), (1, 9), (-a, -b), (2, 1)
            d = _determinant(x, y, z, w)
            self.assertEqual(_determinant((b, -a), y, z, w), -d)
            if not d:
                continue
            if d > 0:
                x = b, -a
            self.assertLess(_determinant(x, y, z, w), 0)
            t, u = corrected_turn((x, y, z, w))
            for k, target in product((0, -11), (F(1, 5), F(1, 2), F(7, 8))):
                ell = k - (t+2)//4
                turn = t + 4*ell - 4*k, u
                self.assertTrue((-2, 0) < turn < (2, 0))
                mu2, ratio2 = F(1, 10**8), F(999, 1000)**2
                n = round((target-k)/(mu2*(1-ratio2)))
                m = n + ell
                area_fraction = -mu2*(n-ratio2*m)
                self.assertEqual(ceil(area_fraction), k)
                self.assertLessEqual(abs(k-area_fraction-target), mu2*(1+abs(ell)))
                # Equal radii remove the adjustable common-lap contribution.
                self.assertEqual(-mu2*(n-m), mu2*ell)
                trials += 1
        self.assertGreater(trials, 200)

    def test_sliding_cut_slack(self):
        b, radius, reach = F(11, 10), F(101, 100), F(31, 10)
        self.assertLess(3*radius, reach)
        self.assertLess(reach, 3*b)
        error = F(1, 200)
        self.assertLess((reach-b)/(2*b)*(1+2*error)/(1-reach*error), F(95, 100))
