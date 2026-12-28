"""A327. Exact vertex checks and outward rational intervals at the first rate."""
from fractions import Fraction as Q
from itertools import combinations, permutations
import unittest

from test_criticalspiral import I, PI, atan, coords, exp_neg, norm2, phase_b


def feasible_vertices():
    # The rows represent a=1-c, b, c, d=1-b in coordinates (b,c,1).
    rows = ((0, -1, 1), (1, 0, 0), (0, 1, 0), (-1, 0, 1))
    lower = (1000, 658, 300, 810)
    upper = (1000, 659, 301, 811)
    planes = [
        tuple(16*lower[j]**2*x - 25*upper[i]**2*y for x, y in zip(rows[i], rows[j]))
        for i, j in permutations(range(4), 2)
    ]
    vertices = set()
    for (x, y, z), (u, v, w) in combinations(planes, 2):
        det = x*v-y*u
        if det:
            b, c = Q(y*w-z*v, det), Q(z*u-x*w, det)
            if all(r*b+s*c+t <= 0 for r, s, t in planes):
                vertices.add((b, c))
    return vertices


class SpiralClocksTest(unittest.TestCase):
    def test_polygon(self):
        vertices = feasible_vertices()
        self.assertEqual(len(vertices), 8)
        for b, c in vertices:
            self.assertTrue(Q(".2964") < b < Q(".5085"))
            self.assertTrue(Q(".0544") < c < Q(".1241"))
            self.assertGreater(1-(1-2*b)**2-(1-2*c)**2, Q(".06549"))
            self.assertLess((b+c-Q(1, 2))**2, 2*b*c*Q(".75")**2)
        self.assertGreater(Q(".06549"), ((1-Q(".77")**2)/(1+Q(".77")**2))**2)
        self.assertGreater(Q(".06549"), (2*Q(".127"))**2)
        self.assertGreater(Q(".0544"), Q(".23")**2)
        t = Q(".72")
        self.assertGreater(1-t**2/2+t**4/24-t**6/720, Q(".75"))

    def test_proportional_and_control(self):
        rate = I("4.90775668", "4.90775669")
        lo, hi = "1.03114178", "1.031142"
        self.assertGreater(phase_b(I(lo), rate).lo, 1)
        self.assertLess(phase_b(I(hi), rate).hi, 1)
        B, C, _ = coords(I(lo, hi), rate)
        beta = atan(B[1]/B[0])
        gamma = PI+atan((-C[1])/(-C[0]))
        delta = gamma-beta-PI/4
        self.assertTrue(delta.inside("1.6478538", "1.647857"))
        self.assertTrue((2*PI-2*delta).inside("2.987471", "2.987478"))
        self.assertTrue((2*delta-PI).inside(".154115", ".154122"))
        self.assertTrue((norm2(B)/norm2(C)).inside("4.8014", "4.8015"))

        # Range reduction keeps the A316 intervals above their rounding
        # scale. Raise the rational endpoints to the last power exactly.
        s = I(1)/exp_neg(I("2.154115", "2.154122")/8)
        for _ in range(3):
            s = s*s
        e = exp_neg(100*s/4096)
        self.assertGreater(e.lo**4096 * 10**375, Q("4.20"))
        self.assertLess(e.hi**4096 * 10**375, Q("4.25"))
        self.assertGreater(Q("4.8014")*Q("4.20"), Q("20.1"))
        self.assertLess(Q("4.8015")*Q("4.25"), Q("20.5"))

        # Four gaps below 2 on each branch of the residual example.
        centers = [I(0), beta, gamma, 2*PI-I(lo, hi), 2*PI]
        a, b = atan(I(2)/5), atan(I(2))
        offsets = [a, b, -b, -a, a]
        targets = [["-.3630", "1.6356", "-1.0026", "-.2701"],
                   ["-.2454", "1.3518", "-.8850", "-.2214"]]
        for j in range(4):
            phi = centers[j+1]-centers[j]
            ang = offsets[j+1]-offsets[j]
            gaps = [ang-phi+(2*PI if j == 1 else 0), PI/2-ang-phi]
            for gap, row in zip(gaps, targets):
                self.assertTrue((gap-Q(row[j])).inside("-.0001", ".0001"))


if __name__ == "__main__":
    unittest.main()
