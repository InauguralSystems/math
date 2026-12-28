"""A326. Finite algebra, ray bounds and the choice of tangent angles."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
import unittest

from test_criticalspiral import I, atan


def sincos(t):
    assert t.inside(0, 3)
    x, y = I(0), I(0)
    for k in range(34, -1, -1):
        x, y = Q(1, factorial(k))-t*y, t*x
    error = Q(3**35, factorial(35))
    tail = I(-error, error)
    return y+tail, x+tail


class ExitClashTest(unittest.TestCase):
    def test_tangent_angles(self):
        root = I("1.414213562373095048", "1.414213562373095049")
        self.assertLess(root.lo**2, 2)
        self.assertGreater(root.hi**2, 2)
        s, c = sincos(I(1))
        t = atan(s/(root-c))
        self.assertTrue(t.inside(".766", ".767"))
        st, ct = sincos(t)
        sx, cx = sincos(2*t+1)
        self.assertTrue(cx.inside("-.83", "-.82"))
        self.assertTrue(ct.inside(".72", ".73"))
        self.assertTrue(c.inside(".54", ".55"))
        # Exact determinant cancellation follows from sin(t+1)=sqrt(2) sin t.
        # Test enclosure of the determinant as an independent sign check.
        det = sx*s-st*st
        self.assertTrue(det.lo < 0 < det.hi)
        self.assertTrue(det.inside("-1e-9", "1e-9"))

    def test_ray_angles(self):
        xi = Q(1, 10**4000)
        # Intervals for a,b without subtracting a tiny perturbation in floats.
        self.assertTrue((2*Q(".8535")-1)**2 < (1-4*xi)/2 < (2*Q(".8536")-1)**2)
        a, b = Q(".8535"), Q(".1465")
        self.assertGreater((Q("1.5")-Q(".605")*b/a)**2, 2*Q(".98")**2)
        self.assertGreater((a/2+Q(".395")*Q(".1464"))**2,
                           (Q(".79")*Q("1.21"))**2*2*Q(".8536")*b)
        self.assertGreater((a/2-Q("1.815")*b)**2,
                           (Q(".63")*Q("1.21"))**2*2*b*b)
        for gap, shift in product((Q(".766"), Q(1), Q("2.533")), (-2, 0, 2)):
            self.assertGreater(min(abs(gap+shift+n*Q("6.28")) for n in (-1, 0, 1)),
                               Q(".405"))

    def test_discriminant(self):
        # Signed excess expansion after eliminating E_Y. Exact rationals on a
        # grid with at least three values per variable for a quadratic identity.
        for k, x, z, w in product(map(Q, ["-.7", "0", ".1", ".8"]), repeat=4):
            y = x+z-w
            d = ((1+x+z)**2-(k+x-z)**2-(k+y-w)**2)/4
            expansion = ((1-2*k*k)/4+(Q(1, 2)-k)*x+z/2+k*w +
                         ((x+z)**2-(x-z)**2-(x+z-2*w)**2)/4)
            self.assertEqual(d, expansion)
            if z == w == 0:
                self.assertEqual(d, (1-2*k*k)/4+(Q(1, 2)-k)*x-x*x/4)

    def test_heights(self):
        # f(2) < 10^-300, f(pi) > 10^-1100 and a clock delay of .1
        # multiplies the height by less than 10^-10 at every clock >= 2.
        def exp_bounds(t):
            lo = sum(t**k/factorial(k) for k in range(32))
            return lo, lo+t**32/factorial(32)/(1-t/33)

        self.assertLess(exp_bounds(Q("2.3"))[1], 10)
        self.assertGreater(exp_bounds(Q("2.4"))[0], 10)
        self.assertGreater(100*exp_bounds(Q(2))[0], 300*Q("2.4"))
        self.assertLess(100*exp_bounds(Q(22, 7))[1], 1100*Q("2.3"))
        self.assertGreater(100*exp_bounds(Q(2))[0]/10, 10*Q("2.4"))
        self.assertGreater(100*exp_bounds(Q("3.14"))[0] *
                           (1-1/exp_bounds(Q(".009"))[0]), 16)


if __name__ == "__main__":
    unittest.main()
