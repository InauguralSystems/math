"""Controls for Paired_Cuts.md. Run with Python 3.10+.

Uses A316's published radius enclosures as inputs. All inequalities for
the proposed thresholds use fractions. No Jordan curve is simulated.
"""
from fractions import Fraction as F
from itertools import product
from math import log1p, pi, sqrt
import unittest


class PairedCuts(unittest.TestCase):
    def test_scale_and_cut_margins(self):
        self.assertLess(F(2) / F("2.2") * 212, 200)
        self.assertEqual(100 + 2 * 2, 104)
        self.assertLess(3 * F("3.4") / 64, F(".2"))
        self.assertGreater(F(".658") / F(".301"), F("2.1"))
        self.assertLess(1 / F(".300"), F("3.4"))
        self.assertLess(F("1e-7") / F(".34")**6, F(".00007"))
        self.assertGreater(F(".999") * F("3.1") - F("1.01"), F("2.03"))

    def test_residual_constants(self):
        # For the limiting template sum r_j^2 = 2(1+r_C^2).
        L2_min = 2 * (1 + F(".300")**2)
        # The first two assigned roles have large depths. At most one
        # additional site can have positive limiting radial excess.
        for numerator, bound in [(1 + F(".811"), F("1.23")),
                                 (1 + F(".659") + F(".811") + F(".01"), F("1.68"))]:
            self.assertLess(numerator**2, bound**2 * L2_min)
        # If both helpers are treated as shallow, that tighter arithmetic
        # certificate fails at these coarse bounds.
        self.assertGreater((F("1.01") * F("1.811"))**2, F("1.23")**2 * L2_min)

    def test_asymmetric_drift(self):
        # For exponent one, enclose V/U over A316's radius box.
        low = (F(".658")**3-F(".301")**3)/(1-F(".810")**3)
        high = (F(".659")**3-F(".300")**3)/(1-F(".811")**3)
        self.assertTrue(F(".549") < low < high < F(".556"))
        self.assertGreater(1-F(".811")**3-F(".659")**3+F(".300")**3, 0)
        self.assertTrue(1 < 1/high < 1/low)

    def test_projection_with_linked_radii(self):
        # L² = 2(1+c²) and (b+d)² = L² - (d-b)². For t = L - L0 ≥ 0,
        # bound b+d by y + slope*t by checking all three coefficients
        # of (y + slope*t)² - ((L0 + t)² - gap²).
        L0, y, slope = F("1.47648"), F("1.46875"), F("1.1")
        gap = F(".810") - F(".659")
        self.assertLess(L0**2, 2 * (1 + F(".300")**2))
        self.assertGreater(y**2 - L0**2 + gap**2, 0)
        self.assertGreater(y * slope - L0, 0)
        self.assertGreater(slope**2 - 1, 0)
        error = F(".0001")
        self.assertLess(slope + error, F("1.679"))
        self.assertLess((F("1.01") + y) / L0 + error, F("1.679"))
        self.assertLess(F("1.811") / L0 + error, F("1.227"))

    def test_cubic_ratio_with_linked_radii(self):
        # Cancel b²-c² = 1-d². The remaining ratio is f(b,c)/f(1,d).
        # Each f is increasing in both positive arguments.
        def f(x, y):
            return (x*x + x*y + y*y) / (x+y)
        lower = f(F(".658"), F(".300")) / f(1, F(".811"))
        upper = f(F(".659"), F(".301")) / f(1, F(".810"))
        self.assertTrue(F(".55161") < lower < upper < F(".55295"))

    def test_independent_targets(self):
        # Exhaust every pair of Boolean reports on four target positions.
        arrays = list(product([False, True], repeat=4))
        for a, b in product(arrays, repeat=2):
            passes = all(u or v for u in a for v in b)
            self.assertEqual(passes, all(a) or all(b))
        self.assertTrue(all(u or v for u, v in zip([True, False], [False, True])))
        self.assertFalse(all(u or v for u, v in product([True, False], [False, True])))

    def test_distinct_projected_holes(self):
        # Availability only. Equal hands require A. Keep A,D whenever
        # available and remove short position intervals on opposite arms.
        c0, c1, d0, d1 = map(F, (".300", ".301", ".810", ".811"))
        first = (F(4), F("4.05"))
        second = (F("5.5"), F("5.55"))
        def pullbacks(hole):
            # A parameter = x/C, D parameter = Dx/C.
            a, b = hole
            return ((a*c0, b*c1), (a*c0/d1, b*c1/d0))
        for (a, b), (u, v) in product(pullbacks(first), pullbacks(second)):
            self.assertTrue(b < u or v < a)  # no common missed target
        for lo, hi in (first, second):
            center = (lo+hi)/2
            self.assertTrue(1 < center*c0 < center*c1 < 2)
            # Set x = center * C with the actual limiting C. The A
            # projection then misses by a fixed margin before O(m) errors.
            self.assertEqual((hi-lo)/2, F(1,40))
        # In #27's offset second row, B_2 and C_2 lie below both holes.
        self.assertLess(2*F(".659")/d0, first[0])

    def test_balance_trimming(self):
        # All sign patterns and small integer histories. Uniform linear
        # slope bound L controls any loss from trimming to zero net depth.
        slopes = [F(1,10), F(1,4), F(1,5)]
        for signs in product((-1, 1), repeat=3):
            for times in product(range(5), repeat=3):
                def signed(ts, weights):
                    return sum(s*t*w for s,t,w in zip(signs, ts, weights))
                discrepancy = signed(times, [1]*3)
                left = abs(discrepancy)
                trimmed = list(times)
                for j in range(3):
                    if signs[j]*discrepancy > 0:
                        remove = min(left, trimmed[j])
                        trimmed[j] -= remove
                        left -= remove
                self.assertEqual(signed(trimmed, [1]*3), 0)
                loss = abs(signed(times, slopes) - signed(trimmed, slopes))
                self.assertLessEqual(loss, max(slopes)*abs(discrepancy))

    def test_equal_prefixes_do_not_settle_triples(self):
        # Stable evaluation of the nonlinear part of g in section 6.
        c = .01
        limit = 4*c*sqrt(2*pi)*(sqrt(2)-1)
        errors = []
        for n in (10, 100, 1000, 10000):
            T = 2*pi*n**4
            base = n*n + 1
            def excess(t):
                return (4*c*(sqrt(base+t)-sqrt(base)) + c*c*log1p(t/base))/n**2
            value = 2*excess(T/2) - excess(T)
            self.assertGreater(value, 0)
            errors.append(abs(value-limit))
        self.assertTrue(all(a>b for a,b in zip(errors,errors[1:])))
        self.assertLess(errors[-1], 5e-6)

    def test_drift_without_size(self):
        n = 100
        x = [F(1, 2**j) for j in range(n+1)]
        self.assertEqual(sum(a-b for a,b in zip(x,x[1:])), x[0]-x[-1])
        self.assertLess(sum(x[1:])/n, F(1,n))
        self.assertGreater(min(x), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
