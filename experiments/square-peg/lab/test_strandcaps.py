"""Finite checks for A319–A325. The subsequence arguments are on paper."""
from fractions import Fraction as Q
from itertools import product
import unittest

from test_criticalspiral import I, coords, norm2, phase_b


def crosses(n, marked, vertical):
    # Free cells connect by sides, hits by sides or corners.
    cells = {(i, j) for i, j in product(range(n), repeat=2)
             if ((i, j) in marked) != vertical}
    todo = [(i, j) for i, j in cells if (j if vertical else i) == 0]
    cells.difference_update(todo)
    while todo:
        i, j = todo.pop()
        if (j if vertical else i) == n-1:
            return True
        for a, b in product((-1, 0, 1), repeat=2):
            point = (i+a, j+b)
            if point in cells and not (vertical and a*b):
                cells.remove(point)
                todo.append(point)
    return False


class StrandCapsTest(unittest.TestCase):
    def test_radial_order(self):
        # Work in clocks to avoid evaluating exp(-100 exp(t)).
        for period in (Q("6.28"), Q("6.29")):
            for n in range(7, 20):
                for t in (2*period, 5*period/2, 3*period):
                    heights = sorted(t+k*period+shift for k in range(-3, n)
                                     for shift in (0, 2)
                                     if (period/2 if shift == 0 else 0)
                                     <= t+k*period <= n*period)
                    j = heights.index(t)
                    self.assertEqual(heights[j:j+4],
                                     [t, t+2, t+period, t+period+2])

    def test_crossing_alternative(self):
        for n in range(1, 4):
            cells = list(product(range(n), repeat=2))
            for mask in range(1 << len(cells)):
                marked = {p for k, p in enumerate(cells) if (mask >> k) & 1}
                self.assertNotEqual(crosses(n, marked, True), crosses(n, marked, False))

    def test_fixed_point_and_rotating_square(self):
        # Gaussian integers keep all components exact in this range.
        points = [complex(x, y) for x, y in product(range(-5, 6), repeat=2)]

        def squared(z):
            return z.real**2+z.imag**2

        for x, z in product(points, repeat=2):
            y = (x+z)/2
            w = (x-z)/(1+1j)
            X, Y, Z = x, (1+1j)*y, 1j*z
            self.assertEqual(X+Z, Y+w)
            self.assertEqual(Z-w, 1j*(X-w))
            self.assertEqual(squared(w), squared(x)+squared(z)-2*squared(y))
            self.assertEqual(w == 0, x == y == z)
            if w == 0:
                self.assertEqual(squared(Y), 2*squared(X))

    def test_identically_collinear(self):
        # The midpoint relation can leave TWO solutions for each W.
        slopes = [-1, (-1+1j)/2, 1j]
        self.assertEqual(slopes[0]+slopes[2], 2*slopes[1])
        for z in (1, 1j, -1, -1j):
            for b in (0, 1j-1):
                u = b*z
                points = [z+v*u for v in (1, 1+1j, 1j)]
                self.assertTrue(all(abs(p) == 1 for p in points))
                self.assertEqual(points[0]+points[2]-points[1], z)

    def test_power_two_margin(self):
        # Reuse the outward rational enclosure of the first opposite family.
        rate = I("4.90775668", "4.90775669")
        lo, hi = "1.03114178", "1.031142"
        self.assertGreater(phase_b(I(lo), rate).lo, 1)
        self.assertLess(phase_b(I(hi), rate).hi, 1)
        B, C, D = coords(I(lo, hi), rate)
        b, c, d = map(norm2, (B, C, D))
        margin = Q(".9")**2*(1+c*c) - Q("1.1")**2*(b*b+d*d)
        self.assertGreater(margin.lo, Q(".06"))

        # The unequal-radius exit test in A325 §7 needs the two patterns
        # to separate in direction for every possible choice of runner.
        self.assertLess(C[0].hi, Q("-.27"))
        vertices = [(I(1), I(0)), B, C, D]
        for j, (x, y) in enumerate(vertices):
            u, v = vertices[j-1]
            re, im = x*u+y*v, y*u-x*v
            cos2 = (re*re-im*im)/(re*re+im*im)
            self.assertTrue(cos2.lo > Q(".1") or cos2.hi < Q("-.1"))


if __name__ == "__main__":
    unittest.main()
