"""Exact finite bounds for A321. No floats on the exponentially thin gaps."""
from fractions import Fraction as Q
from itertools import product
import unittest

from graded import _determinant


class MatchedCapsTest(unittest.TestCase):
    def test_slots_and_patterns(self):
        h = Q(1, 10**6)
        x, y, z = 1, (1+3*h)**2, (1+h)**2
        w = x+z-y
        lower = Q(".99999")
        self.assertTrue(lower**2 < w < x < z < y < Q("1.00001")**2)
        self.assertLess(Q("1.1")**2*y, Q("1.10002")**2)
        for upper, error in ((Q("1.10002"), Q(".11")),
                             (Q("1.00001"), Q(".001"))):
            # The shorter vector has length at most the squared-radius
            # spread divided by twice the lower bound on the radii.
            small = (upper**2-lower**2)/(2*lower)
            self.assertLess(small, lower*(error-error**3/6))
        self.assertLess(Q(".35")+Q(11, 7)+Q(".002"), 2-Q(".07"))

    def test_both_shortened(self):
        # Time left on the other strand is affine in u-t. The two
        # candidate hits give exactly opposite margins.
        for w, x in product(range(2), repeat=2):
            # In units of whole turns, h = (u-t-phi)/(2π).
            for h in (0, 1):
                x_remaining = h + (x if w == 0 else 0)
                w_remaining = -h + (0 if x == 0 else w-1)
                self.assertEqual(x_remaining, -w_remaining)
        for phi in (Q(".35"), Q(".35")+Q(11, 7)):
            for clock, lo, hi in ((phi, 0, 2), (2+phi, 2, 6),
                                  (2-phi, 0, 2), (2*Q("3.14")-phi, 2, 2*Q("3.14"))):
                self.assertTrue(lo+Q(".072") < clock < hi-Q(".072"))

    def test_both_patterns_and_either_cap(self):
        for base, sign in (((1j, 1j, 1j, 1), -1), ((-1, -1j, 1, 1), 1)):
            for rotated in (False, True):
                dirs = base[-1:]+base[:-1] if rotated else base
                for flips in product((-1, 1), repeat=4):
                    x, y, z, w = [a*b for a, b in zip(dirs, flips)]
                    vertices = [(int(a.real), int(a.imag)) for a in (x, y, z, w)]
                    det = _determinant(*vertices)
                    self.assertEqual(det, 2*sign*(-1)**(rotated+flips.count(-1)))
                    # exp(i(T + π/2)) equals one exactly for the chosen sign.
                    self.assertEqual(y*w*1j == x*z, det < 0)


if __name__ == "__main__":
    unittest.main()
