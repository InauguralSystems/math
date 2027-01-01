"""Exact finite checks for Spiral_Growth.md. Run python3 -B test_spiral_growth.py.

The template enclosures are inputs from A316. These tests do not check
geometric limiting arguments or the spectral theorem used for closed loops.
"""
from fractions import Fraction as F
from itertools import combinations, product
import unittest


class SpiralGrowth(unittest.TestCase):
    def test_module_weights(self):
        for j in [1, 2, 10, 173, 100001, 10**20]:
            mu2 = F(1, 10000*j**3)
            self.assertEqual(mu2*(10000*j**3+1), 1+mu2)
            self.assertEqual(mu2*(10000*j**4+1), j+mu2)

    def test_band_margin(self):
        self.assertGreater(F(300, 811), F(".369"))
        self.assertLess(F(300, 811), F(".37"))
        self.assertLess(F(811, 1000)**3+F(659, 1000)**3, 1+F(3, 10)**3)
        for b, c, d in product([658, 659], [300, 301], [810, 811]):
            # The coarse box includes c = .300. A316 gives strict
            # inequality there. A uniform epsilon is chosen only
            # after fixing the actual value c > .300 in the proof.
            slopes = (F(1000,c), F(d,c), F(c,d), F(b,d))
            self.assertGreater(min(slopes), F(".369"))
            self.assertLessEqual(max(slopes), F(10,3))
            self.assertGreater(F(b,c), 2)
            self.assertGreater(F(d,c), 2)
            self.assertLess(F(1000,c), F("3.4"))
            self.assertGreater(F(c,d), F(".36"))
        self.assertGreater(F(".36")/F("3.4"), F(".09"))

    def test_mixed_case_pairs(self):
        for roles in [("A2", "D2", "B1"), ("A1", "B2", "C2")]:
            for pair in combinations(roles, 2):
                self.assertIn("2", [role[-1] for role in pair])
        # Without the cut offset this extra pair could avoid arm 2.
        self.assertTrue(all(v[-1] == "1" for v in ("A1", "D1")))

    def test_collapse(self):
        b, radius = F("1.1"), F("1.01")
        slope, speed = F(".001"), F(".999")
        width = 2*radius*(1+slope)/(1-slope)
        self.assertLess(width, F("2.03"))
        self.assertGreater(speed*F("3.1")-radius, F("2.03"))
        self.assertGreater(speed*2*b, F("2.03"))
        self.assertGreater(speed*b, radius)
        self.assertLess(2*radius**2-1, F("1.03")**2)

    def test_local_strips_and_ramp(self):
        # Sufficient finite slack once delta/m exceeds 100.
        self.assertLess(F(2,1)/F("2.2")*(200+12), 200)
        self.assertLess(F(1,10**7)/F(".34")**6, F(".00007"))
        self.assertGreater(1-3*F("3.4")/64, F(".8"))

    def test_cut_slide_to_inner_endpoint(self):
        # §3. Center an isolated slot at zero with b_i = 2 and mu_i/r = m.
        m = F(1, 1000)
        inner, outer = -2*m, 2*m
        strip = (-F("3.1")*m, -F("1.1")*m)
        for k in (2, 100, 10**6):
            # At k = 2 the point is 1.5m outward. Later points approach
            # the outer endpoint without ever landing on it.
            point = outer - m/k
            self.assertTrue(inner < point < outer)
            self.assertFalse(strip[0] <= point <= strip[1])
            slide = point - inner
            self.assertEqual(slide, (4 - F(1, k))*m)
            self.assertGreater(slide, 2*m)
            self.assertLessEqual(slide, 4*m)

    def test_dyadic_coverage_with_zero_fraction_in_the_limit(self):
        # Arithmetic model s=2^-k, mu=s^3/100. Every a in [s/2,s]
        # has s inside I(a). At most four dyadic centers fit in I(a).
        self.assertLess(F(10,3)/F(".369"), 2**4)
        for k in range(4, 44):
            s = F(1, 2**k)
            self.assertLess(F(".369")*s, s)
            self.assertLess(s, F(10,3)*s/2)
            self.assertEqual((s**3/100)/s, F(1, 100*4**k))

    def test_fixed_turn_height_and_flattening_control(self):
        # Section 6 uses a bound at fixed turn k as the stage grows.
        # Measure time in turns and use the same ray on every turn.
        def u(x):
            return 1 / (100 + x)

        def v(x):
            return u(x + F(1, 2))

        previous = F("1.01")
        for k in range(2, 33):
            x = k + F(3, 8)
            lower = v(F(k + 1))
            self.assertGreater(lower, 0)
            self.assertGreater(v(x), lower)
            self.assertGreater(u(x), v(x))
            self.assertGreater(v(x), u(x + 1))
            radius = 1 + (u(x) + v(x)) / 2
            self.assertLess(radius, previous)
            self.assertGreater(radius, 1 + lower)
            previous = radius

            # Scaling both heights by 1/n preserves interleaving but
            # sends every fixed-turn gap to the unit circle.
            for n in (k + 6, 10**3, 10**8):
                self.assertGreater(u(x)/n, v(x)/n)
                self.assertGreater(v(x)/n, u(x + 1)/n)
                self.assertLess(u(x)/n, lower)
                self.assertEqual(1 + (u(x)/n + v(x)/n)/2,
                                 1 + (radius - 1)/n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
