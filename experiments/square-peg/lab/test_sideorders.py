"""Interval comparisons, independent integration checks and sharp controls."""
from fractions import Fraction as F
from math import acos, pi, sqrt
import unittest

from directed import check
from sidebounds import companion_bounds


class SideOrdersTest(unittest.TestCase):
    def test_unit_circle_every_radius(self):
        # h_-(t)=sqrt(4-t^2) for sqrt(2)<t<2. Enclose the integral
        # by left and right sums, independently of the lens formula.
        start = sqrt(2)
        for s in [1.5, 1.75, 1.99, 2.0]:
            b = 2*acos(s/2)-s*sqrt(4-s*s)/2
            step = (s-start)/256
            values = [sqrt(max(0, 4-(start+j*step)**2)) for j in range(257)]
            lower = b+1+step*sum(values[1:])
            upper = b+1+step*sum(values[:-1])
            self.assertLess(lower, pi/2)
            self.assertGreater(upper, pi/2)
            self.assertLess(upper-1, pi/2)
            self.assertLess(upper-lower, 0.004)

    def test_box_above_largest_square(self):
        # In [0,4] x [0,1], any side t in (1,4] admits companion 1.
        # A rectangle with both sides >1 would project to width >1.
        box = check(dict(xy=[(0, 0), (4, 0), (4, 1), (0, 1)]))
        self.assertEqual(box["candidates"], [F(7, 2)])
        for s in [F(11, 10), F(2), F(3)]:
            # Horizontal overlap maximizes B on [1,3], see the note.
            b = 4-s
            self.assertEqual(companion_bounds(1, b, [(s, 1, None)]),
                             (b, box["candidates"][0]))
        self.assertEqual(companion_bounds(1, 2, []), (F(1, 2), F(5, 2)))

    def test_opposite_orders_and_scaling(self):
        # Over [0,2] the functions min(t,1) and max(t,1) have
        # integrals 3/2 and 5/2. The split at 1/3 is immaterial.
        for a in [F(1), F(3, 7), F(10**20)]:
            sample = [(a/3, a, a), (2*a, a, a)]
            want = F(5, 2)*a*a, F(13, 2)*a*a
            self.assertEqual(companion_bounds(0, 5*a*a, sample), want)
            self.assertEqual(companion_bounds(0, 5*a*a, sample[1:]), want)

    def test_empty_longer_choice_and_zero_shorter_choice(self):
        # Absence on even one positive-width interval gives +infinity,
        # regardless of the bounds on all later intervals.
        self.assertEqual(companion_bounds(0, 5, [(1, 0, None), (2, 0, 1)]), (5, 5))
        self.assertEqual(companion_bounds(0, 5, [(2, 0, 0)]), (2, 5))
        self.assertEqual(companion_bounds(0, 0, [(2, 3, None)]), (0, 2))

    def test_invalid_interval_inputs(self):
        for rows in [[(1, 0, 0)], [(2, -1, 0)], [(2, 1, -1)], [(2, 1, 0), (2, 1, 0)],
                     [(2, 0, None), (3, 1, -1)], [(2, 1, 0.1)]]:
            with self.assertRaises(ValueError):
                companion_bounds(1, 1, rows)
