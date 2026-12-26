"""Test the equality implications' scalar inputs and explicit examples."""
from fractions import Fraction as F
from math import acos, atan, hypot, sqrt
import unittest

from directed import check
from sidebounds import circle_bounds


class CircleContactTest(unittest.TestCase):
    def test_unit_circle_upper_contact_from_forward_arcs(self):
        # A common circumcircle gives diagonal 2. Evaluate the lens area
        # separately from the action obtained using the two forward arcs.
        for k in [F(3, 4), F(4, 3), F(5, 12), F(12, 5), F(1)]:
            r = 2/hypot(1, float(k))
            b = 2*acos(r/2) - r*sqrt(4-r*r)/2
            q = float(k)*r*r/2
            self.assertAlmostEqual(b+q, 2*atan(float(k)), places=12)
            self.assertLess(min(b, q), 2*atan(float(k)))
            if k == 1:
                self.assertAlmostEqual(r, sqrt(2))
        self.assertEqual(circle_bounds("8/5", "3/7", "3/4"),
                         (F(3, 7), F(3, 7)+F(24, 25)))

    def test_signs_and_strict_decrease_at_lower_contact(self):
        # B(t)=3/2-t and q(t)=t^2/2 cross at r=1. Use exact values
        # inside the flat top of a smooth bump with that central height.
        for eps in [F(1, 128), F(1, 10**30)]:
            s = 1-eps/2
            lower, upper = circle_bounds(1, "1/2")
            self.assertEqual((lower, upper), (F(1, 2), 1))
            self.assertLess(upper-eps, upper)
            q = s*s/2
            b = F(3, 2)-s
            self.assertLess(circle_bounds(s, b)[0], lower)
            self.assertGreater(min(b, q+eps), lower)
            self.assertLess(min(b, q-eps), lower)
            # A plateau would prevent the lower contradiction.
            self.assertEqual(min(lower, q+eps), lower)

    def test_box_can_miss_contact(self):
        for a in [F(101, 100), F(109, 100)]:
            result = check(dict(xy=[[0, 0], [a, 0], [a, 1], [0, 1]]))
            row, = result["rows"]
            self.assertTrue(row["family"])
            self.assertEqual(row["sample_side_squared"], 1)
            self.assertCountEqual(row["actions"], [F(1, 2), a-F(1, 2)])
            # The diagonal overlap at 1 beats a-1 exactly when this holds.
            self.assertLess(2*(a+1)**2, 9)
            for s in [F(1, 10), F(4, 5), F(99, 100), F(101, 100)]:
                bound = circle_bounds(s, a-s)[1]
                self.assertEqual(bound-max(row["actions"]), (s-1)**2/2)
                self.assertGreater(bound, max(row["actions"]))

    def test_no_floating_equality_or_zero_side(self):
        for args in [(0, 1), (1, -1), (1, 1, 0), (1, 1, -1), (1, 0.5)]:
            with self.assertRaises(ValueError):
                circle_bounds(*args)
