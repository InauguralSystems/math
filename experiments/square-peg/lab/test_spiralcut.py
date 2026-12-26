"""Independent exact checks for the local progression on two spirals."""
from fractions import Fraction as F
from itertools import product
import unittest

from spiralcut import _angles, _atan, _log_ratio, _rates, _squares, check


def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


class SpiralCutTest(unittest.TestCase):
    def test_brackets(self):
        report = check()
        self.assertEqual(report["local_degree"], 1)
        a, b = map(F, report["height"])
        self.assertLess(_rates(a)[0][1], _rates(a)[1][0])
        self.assertGreater(_rates(b)[0][0], _rates(b)[1][1])

    def test_quadrants_and_radii(self):
        for h in [F(".920"), F(".9215"), F(".923")]:
            r = _squares(h)
            self.assertTrue(0 < r["S"] < r["V"] < r["Q"] < r["R"] < 4)
            a = _angles(h)
            self.assertTrue(a["S"][1] < a["Q"][0] < 0 < a["R"][0])
            self.assertLess(a["R"][1], a["V"][0])
            self.assertLess(a["Q"][1]-a["S"][0], F("3.14"))

    def test_normal_derivatives(self):
        # Direct multiplication, independent of the factored polynomial.
        c, s = F(7, 25), F(24, 25)
        self.assertEqual(c*c+s*s, 1)
        for h, w in product(map(F, [".920", ".9215", ".923"]),
                            map(F, ["5.78", "5.81", "5.84"])):
            S, Q, R = (F("-.58"), h-s), (F(".98"), h-s), (F(".70"), h)
            ds, dq, dr = [mul((1, w), z) for z in (S, Q, R)]
            a, b = det(ds, mul((-c, -s), dr)), det(ds, (s, -c))
            x, y = det(dq, mul((1+c, -s), dr)), det(dq, (-s, -c))
            self.assertEqual(a, x)
            self.assertEqual(a/(1+w*w), -24*h*h/25+32*h/25+F(126, 625))
            self.assertEqual(y-b, 48*h/25+48*w/125-F(57, 25))
            self.assertGreater(a*y-b*x, 0)

    def test_series_bounds(self):
        self.assertEqual(_atan(F(0)), (0, 0))
        self.assertEqual(_log_ratio(F(3), F(3)), (0, 0))
        with self.assertRaises(ValueError):
            _log_ratio(F(1), F(2))
        with self.assertRaises(ValueError):
            _atan(F(1))
        a, b = _log_ratio(F(4), F(1))
        self.assertTrue(F(".69314717") < a < b < F(".69314719"))
        u, v = _atan(F(1, 2))
        self.assertTrue(F(".46364760") < u < v < F(".46364762"))


if __name__ == "__main__":
    unittest.main()
