"""Independent standard-library controls for L195 and L196.

These finite checks complement the two optional interval scripts.
"""
import cmath
import csv
from fractions import Fraction as Q
from itertools import combinations
import math
from pathlib import Path
import unittest

PI = math.pi
DATA = Path(__file__).with_name("crowded_results.csv")


def image(x, y):
    w = complex(x, y)
    return w**(-0.25) * cmath.exp(-0.5j * cmath.sqrt(w))


class CrowdedSpiralTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with DATA.open(newline="") as stream:
            cls.rows = list(csv.DictReader(stream))

    def test_persistent_markings(self):
        rows = [r for r in self.rows if r["S"] == "boundary limit"]
        self.assertEqual(sorted(r["branch"] for r in rows),
                         ["P1", "P2", "P3", "U1", "U2", "U3", "U4", "U5"])
        for row in rows:
            points, source, order = [], [], []
            for label in "ABCD":
                t = float(row[label])
                x = 4 - math.log(2) + t*t
                y = math.copysign(math.acos(math.exp(-t*t)), t)
                points.append(image(x, y))
                # Keep 1-z, since some marks differ by less than 10^(-200).
                source.append(cmath.exp(complex(4-x, -y)))
                order.append((t < 0, -t))
                if row["branch"] == "P1":
                    self.assertTrue(3.8 < x < 6.7)
            self.assertEqual(sum(order[i] > order[i-1] for i in range(4)) == 3,
                             row["branch"].startswith("P"))
            a, b, c, d = points
            self.assertLess(abs(c - b - 1j*(b-a)), 1e-13)
            self.assertLess(abs(d - a - 1j*(b-a)), 1e-13)
            self.assertAlmostEqual(abs(b-a), float(row["side"]), places=13)
            chord = min(abs(u-v) for u, v in combinations(source, 2))
            gap = math.asin(chord/2)/PI
            self.assertAlmostEqual(gap/float(row["min_gap_turns"]), 1, places=11)
            self.assertAlmostEqual((chord/2)/float(row["depth_times_H"]), 1, places=11)

    def test_fixed_tip_families(self):
        for k, l in ((1, 1), (1, 2), (2, 1)):
            rows = sorted((r for r in self.rows if r["branch"] == f"T({k},{l})"),
                          key=lambda r: int(r["S"]))
            self.assertEqual([int(r["S"]) for r in rows], [10**4, 10**6, 10**8])
            p, q = 8*PI*k, (8*l-1)*PI
            b = -math.log(p*q)
            center = (b, b-q, b+p-q, b+p)
            last_size, last_gap, last_h = 1, 0, 0
            for row in rows:
                s, size = int(row["S"]), float(row["side"])
                gap, hyp = float(row["log10_min_gap"]), float(row["log10_H"])
                self.assertTrue(0 < size < last_size and gap < last_gap and hyp > last_h)
                last_size, last_gap, last_h = size, gap, hyp
                for label, value in zip("ABCD", center):
                    self.assertLess(abs(float(row[label])-value), 0.24)
                self.assertLess(abs(4*s**1.5*size/math.hypot(p, q)-1), 60/s)
                # Evaluate log(u_j/d) directly, without subtracting large logs.
                near = min(2*w*s - w*w + float(row[j]) for w, j in
                           ((4*PI*k, "B"), (4*PI*l, "D")))
                expected = (near + math.log(s/2))/math.log(10)
                self.assertLess(abs(hyp - expected), 1e-5)

    def test_uniform_remainders(self):
        # The displayed Cauchy tail bounds are increasing in positive h.
        h = Q(1, 10000)
        ratio = 200*h
        self.assertLess(8*ratio**11 / (h*h*(1-ratio)), Q(1, 10**8))
        self.assertLess(40*ratio**10 / (h*(1-ratio)), Q(1, 10**8))
        # Upper bound for |V-1| on |t|=1/200, using pi/2 < 2.
        radius = Q(1, 200)
        bound = 76*radius + (38**2 + 60 + 2)*radius**2 + 2000*radius**3
        self.assertLess(bound, Q(42, 100))


class QuarterModulusTests(unittest.TestCase):
    def test_two_nearby_marks_cost_twice_the_tip(self):
        # L=log(1/h). At large L exp(-L) underflows, y rounds to pi/2.
        def point(t):
            return image(t*t, math.acos(math.exp(4-t*t)/2))

        previous = 0
        for ell in (100, 10**4, 10**6, 10**8):
            t = math.sqrt(4 + ell)
            u, v = point(t), point(t+2*PI)
            cost = abs(u-v)*ell**0.25
            self.assertGreater(cost, previous)
            previous = cost
        self.assertLess(abs(cost-2), 0.001)
        self.assertLess(abs(abs(u)*ell**0.25-1), 0.001)

    def test_averaged_clock_comparison(self):
        # Arc weights on a cyclic partition, with opposite shorter arcs
        # for some pairs. Take the shorter arc separately for each clock.
        inner = [Q(k, 100) for k in (2, 3, 80, 15)]
        outer = [Q(k, 100) for k in (40, 49, 1, 10)]
        reversed_choice = False
        for j, k in combinations(range(4), 2):
            u = sum(inner[j:k])
            v = (u+sum(outer[j:k]))/2
            self.assertLessEqual(min(u, 1-u), 2*min(v, 1-v))
            reversed_choice |= (2*u-1)*(2*v-1) < 0
        self.assertTrue(reversed_choice)

    def test_signed_radial_integral(self):
        # Integrate y*x' independently of the endpoint formula by Simpson's rule.
        def integrand(t):
            p = cmath.exp(-0.5j*t)/math.sqrt(t)
            return p.imag*(p*(-0.5/t-0.5j)).real

        for n in (1, 3, 7):
            start = 2*PI*n
            count = 1024*n
            step = start/count
            total = integrand(start) + integrand(2*start)
            total += math.fsum((4 if j % 2 else 2)*integrand(start+j*step)
                               for j in range(1, count))
            self.assertAlmostEqual(total*step/3, math.log(2)/4, places=10)


if __name__ == "__main__":
    unittest.main()
