"""Finite identities and margins used by A329 and A330."""
from fractions import Fraction as Q
from itertools import product
import unittest

from test_criticalspiral import I, PI
from test_exitclash import sincos


class ExitAngleTest(unittest.TestCase):
    def test_fourier_and_bend_formulas(self):
        # Gaussian dyadics keep the identities exact, including all label shifts.
        for a, b in product(range(-10, 11), repeat=2):
            w = (a+1j*b)/64
            p = [1+1j**j*w for j in range(4)]
            for j in range(4):
                x, y, z, t = [p[(j+k) % 4] for k in range(4)]
                # Clear all the denominators of the ratio of differences
                # of conjugate R's in A329 §3.
                self.assertEqual(1j**(j+2)*t-1j**(j+3)*z,
                                 -(1j**j*y-1j**(j+1)*x))
                c = x.conjugate()*y
                self.assertEqual(c.real-c.imag, 1-(a*a+b*b)/4096)
            cross = [((p[j].conjugate()*p[(j+1) % 4]).imag, j) for j in range(4)]
            val, k = min(cross)
            l1 = (abs(a)+abs(b))/64
            self.assertEqual(val, (a*a+b*b)/4096-l1)
            self.assertEqual((p[k].conjugate()*p[(k+1) % 4]).real, 1-l1)

    def test_mixed_ray_margin(self):
        self.assertGreater(Q(".5")*Q(".9")*(Q(".76")**2*Q(".001")-Q("3e-6")),
                           Q("12e-6"))
        self.assertGreater(sincos(I(".25"))[0].lo, Q(".24"))
        self.assertGreater(sincos(I(1))[1].lo, Q(".5"))
        self.assertLess(6*(Q(".00248")+Q("1e-6"))+Q(".002"), Q(".1"))

    def test_three_choices_and_amplitude(self):
        for h, bound in ((PI-2, ".38"), (I(1), ".23")):
            s, c = sincos(h-PI/4)
            self.assertLess(s.hi, Q(bound)*c.lo)
        self.assertGreater((1-Q(".38"))/(1+Q(".38")), Q(".4"))
        self.assertGreater(2*Q(".4")**2*Q("1e-60"), 3*Q("1e-100"))
        self.assertLess(PI.hi**2*Q("1e-60")/2, Q("3e-30")**2)
        self.assertGreater(sincos(I(".99"))[0].lo, Q(".8"))
        self.assertLess(sincos(I(".99"))[1].hi, Q(".56"))

    def test_reversed_edges(self):
        # Each signed choice of positive exits gives an even number of reversals.
        for signs in product((1, -1), repeat=4):
            edges = [j for j in range(4) if signs[j] != signs[j-1]]
            self.assertEqual(len(edges) % 2, 0)
            cap = (PI.hi-2)/2+Q("1e-27")
            if len(edges) == 4:
                self.assertLess(4*cap, PI.lo)
            if len(edges) == 2:
                # Cancel π before evaluating the allowed slack.
                self.assertLess(2*Q("1e-27"), Q("1e-26"))
                self.assertLess(cap, Q(".6"))
        self.assertLess(10001*Q("1e-23"), Q("1e-17"))


if __name__ == "__main__":
    unittest.main()
