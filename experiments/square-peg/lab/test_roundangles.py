"""A336. High-precision diagnostics for lifted angles on two tight profiles."""
from decimal import Decimal as D, localcontext
import unittest


def tight_pair(L):
    # The unperturbed inverse time is log(L/100), with H = exp(-L).
    # At that time the perturbed height solves y = exp(-L exp(-y/8)).
    H = (-L).exp()
    y = H
    for _ in range(4):
        y = (-L * (-y/8).exp()).exp()
    return H, y


class RoundAnglesTest(unittest.TestCase):
    def test_inverse_at_equal_time(self):
        with localcontext() as ctx:
            ctx.prec = 1800
            for L in map(D, (2500, 3000, 3500)):
                H, y = tight_pair(L)
                t = (L/100).ln()
                self.assertTrue(D("3.2") < t < 4)
                self.assertLess(abs(((-y.ln())/100).ln() + y/8 - t), D("1e-1750"))
                self.assertGreater(y, H)
                self.assertLess(abs((y-H)/H**2 - L/8), D("1e-240"))

    def test_four_edges_at_equal_height(self):
        with localcontext() as ctx:
            ctx.prec = 1800
            for L in map(D, (2500, 3000, 3500)):
                H = (-L).exp()
                h = (1+H)**2 - 1
                # Divide the allowance above cos(pi/4) by cos(pi/4).
                slack = (2 + 3*h)/(2*(1+h)) - 1
                self.assertLess(abs(slack/H - 1), D("1e-240"))
                base = (L/100).ln()
                for shift in (0, 2):
                    times = [base - shift + a*H/8 for a in (0, 1, 0, 1)]
                    gaps = [x-y for x, y in zip(times[1:]+times[:1], times)]
                    self.assertEqual(sum(gaps), 0)
                    for gap in gaps:
                        self.assertLess(abs(gap), slack)
                        self.assertLess(abs(abs(gap)/H - D(".125")), D("1e-240"))
                        self.assertGreater(abs(gap), h*h)
