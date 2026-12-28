"""Finite algebra and interval checks for the connected arms of A328."""
from fractions import Fraction as Q
from itertools import product
import unittest

from test_criticalspiral import I, coords, norm2, phase_b


class ConnectedExitsTest(unittest.TestCase):
    def test_tangent_angle_fold(self):
        rate = I("4.90775668", "4.90775669")
        lo, hi = "1.03114178", "1.031142"
        self.assertGreater(phase_b(I(lo), rate).lo, 1)
        self.assertLess(phase_b(I(hi), rate).hi, 1)
        vertices = [(I(1), I(0)), *coords(I(lo, hi), rate)]
        for j, (x, y) in enumerate(vertices):
            u, v = vertices[j-1]
            # sqrt(2) times the real part after rotation by -π/4.
            signed = (x*u+y*v) + (y*u-x*v)
            self.assertGreater((signed*(-1 if j == 2 else 1)).lo, 0)
            diff = signed*signed - 2*Q(".07")**2*norm2((x, y))*norm2((u, v))
            self.assertGreater(diff.lo, 0)

    def test_completed_positions(self):
        def sq(p):
            return p.real**2 + p.imag**2

        points = [complex(a, b) for a, b in product(range(-5, 6), repeat=2)]
        for x, w in product(points, repeat=2):
            y, z = (1+1j)*x-1j*w, 1j*x+(1-1j)*w
            self.assertEqual(x, (1-1j)*y+1j*z)
            self.assertEqual(x+z, y+w)
            self.assertEqual(sq(y)-sq(z), sq(x)-sq(w))
            cross = ((1+1j)*w*x.conjugate()).real
            self.assertEqual(sq(y), 2*sq(x)+sq(w)-2*cross)

    def test_numerical_slack(self):
        self.assertGreater(299**2, 8*101**2)
        self.assertGreater(2*Q("1e-24")**2*Q("1e-20"), 3*Q("1e-100"))
        # Divide by sqrt(b) before bounding the three terms.
        self.assertLess(3*Q("1e-24")/Q("1e-9")+3*Q("1e-4"), Q(".049"))
        self.assertGreater(2*Q("2.5e-9")**2/10, Q("1e-20"))


if __name__ == "__main__":
    unittest.main()
