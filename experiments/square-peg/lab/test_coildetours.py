"""Finite checks for A313's lock and the detour estimates in A314, A317."""
from cmath import exp
from fractions import Fraction as Q
from itertools import product
from math import ceil, cos, floor, sin, sqrt
import unittest

from graded import _determinant


def vector(z):
    return z.real, z.imag


class CoilDetours(unittest.TestCase):
    def test_support_bounds(self):
        # Enclose sqrt(2) and 1 - cos(.001) from above and below.
        lo, hi = Q("1.41421"), Q("1.41422")
        self.assertLess(lo**2, 2)
        self.assertGreater(hi**2, 2)
        a, b, e, eps = Q(".95"), Q("1.05"), Q(".1"), Q("1e-6")
        loss = Q(".001")**2/2
        h_min = a*(1-loss)+2*a/hi
        self.assertGreater(h_min, Q("2.29"))
        self.assertLess((2*b+e)*(1+eps), h_min)
        deficit = eps*(2+hi)*b+hi*b*loss
        self.assertLess(deficit, Q("5e-6"))
        self.assertLess(2*b*(1+eps)*deficit, (Q(".004")-b*eps)**2)
        self.assertLess(3*Q(".004")+b*Q(".001"), Q(".02"))
        self.assertLess(Q(".02"), e*(1-eps))

    def test_targets_and_degrees(self):
        # Circular limit at 27 triples, including equal sizes. The last
        # tangent points left. Flipping the first leg flips the sign.
        n = (1+1j)/sqrt(2)
        theta = .001
        for a, b, d in product((.95, 1., 1.05), repeat=3):
            y0 = b*sin(theta)
            h = b*cos(theta)+(a+d)/sqrt(2)
            w = y0+(a-d)/sqrt(2)+1j*h
            dx, dy, dz = a*n, -1j*b*exp(1j*theta), 1j*d*n
            x, y, z = y0-h+dx, dy, y0+h+dz
            self.assertLess(abs(x-(1-1j)*y-1j*z), 1e-14)
            self.assertLess(abs(x+z-y-w), 1e-14)
            for sy, sz in product((1, -1), repeat=2):
                rest = vector(1j*sy*dy), vector(1j*sz*dz), (-1, 0)
                det = _determinant(vector(1j*dx), *rest)
                self.assertGreater(abs(det), 1e-4)
                self.assertEqual(_determinant(vector(-1j*dx), *rest), -det)

    def test_shared_lap_integer(self):
        # A313 (3) with algebraic leading terms and P = π. A legitimate
        # offset must simultaneously fit the signed turns and the area.
        for a2, b2, d2 in product((Q(".95")**2, 1, Q("1.05")**2), repeat=3):
            coeff = lambda u, v: (u+v)*b2-u*a2-v*d2
            if a2 == b2 == d2:
                self.assertEqual((coeff(1, 1), coeff(1, 2)), (0, 0))
                continue
            c = coeff(1, 1) or coeff(1, 2)
            self.assertNotEqual(c, 0)
            k, tau2 = (11 if c > 0 else -11), Q("1e-10")
            for goal in (Q(1, 10), Q(1, 2), Q(9, 10)):
                for t0 in (Q(-5, 3), Q(3, 8), Q(11, 5)):
                    # t0 is in full turns before adding the quarter turn.
                    ell = k-floor(t0+Q(1, 4)+Q(1, 2))
                    self.assertLess(abs(t0+Q(1, 4)+ell-k), Q(1, 2))
                    depth = round((k-goal)/(tau2*c))
                    self.assertGreater(depth, abs(ell))
                    area = tau2*(depth*c+ell*b2)
                    self.assertEqual(ceil(area), k)
                    self.assertLess(abs(k-area-goal), Q("1e-7"))

    def test_horizontal_null_and_detour(self):
        # For horizontal tangents in (1), all four abscissas must agree.
        # A positive displacement in height at W cannot be absorbed.
        for x, y, z in product(range(-3, 4), repeat=3):
            error = x-(1-1j)*y-1j*z
            self.assertEqual(error == 0, x == y == z)
            if error == 0:
                w = x+z-y
                self.assertEqual(w, x)
                self.assertGreater(w*w+Q(1, 100), 0)

    def test_inward_weight_and_join(self):
        self.assertLess(3*Q("3.4")/64, Q(".2"))
        width = Q("2.02")*(1+Q(".001"))/(1-Q(".001"))
        self.assertLess(width, Q("2.03"))
        self.assertLess(width, 4*Q(".999")-Q("1.01"))
