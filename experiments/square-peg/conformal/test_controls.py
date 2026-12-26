"""Clock, derivative and limit-order controls for L191 and L197."""
from fractions import Fraction as F
from importlib.util import find_spec
from itertools import combinations
from math import gamma, pi, sqrt
from pathlib import Path
from runpy import run_path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent


class CircleMomentTests(unittest.TestCase):
    def test_continuous_circle_quadrature(self):
        # For X Y^k, k <= 2, each Laurent exponent has magnitude at most
        # three. The four roots of unity therefore integrate it exactly.
        # This equivalence does not extend to the large-penalty limit.
        lab = run_path(str(ROOT.parent / "lab" / "sizelaw.py"))
        data = list(lab["boundary"](lab["UNITS"]))
        self.assertEqual(len(data), 256)
        moments = [sum(x*y**k for x, y in data)/256 for k in range(3)]
        self.assertEqual(moments, [F(1, 2), F(29, 64), F(211, 512)])
        self.assertEqual(max(x for x, y in data), 2)
        self.assertEqual(sum(y == 1 and x == 2 for x, y in data), 4)
        # In the continuous model U_2=0 fixes the last point, a null event.
        # In this atomic control the reverse order leaves positive mass.
        self.assertEqual(sum(x for x, y in data if y == 1)/256, F(1, 32))


class SpeedTests(unittest.TestCase):
    def test_tangential_square(self):
        v = (-1-2j*sqrt(2))/3
        c = 1+2j
        z = 2*(v+c)/(1+c*v)
        dz = 2j*v*(1-c*c)/(1+c*v)**2
        self.assertAlmostEqual(z, 2j*(sqrt(2)-1))
        self.assertAlmostEqual(dz, 3*(sqrt(2)-1))
        self.assertAlmostEqual((z.conjugate()*dz).real, 0)
        self.assertTrue(0 < abs(z) < 1)
        f = lambda w: w/(1-w/2)
        A, B, C = f(z), f(-z), f(v*z)
        D = A+1j*(B-A)
        self.assertAlmostEqual(abs(D/(1+D/2)), abs(z))
        lengths = sorted(abs(u-w)**2 for u, w in combinations([A, B, C, D], 2))
        for actual, target in zip(lengths, [2]*4 + [4]*2):
            self.assertAlmostEqual(actual, target)
        # Conjugate and reverse the base for the other target.
        for a, b, p, target in [(A, B, C, 1+1j),
                                (B.conjugate(), A.conjugate(), C.conjugate(), 1j)]:
            self.assertAlmostEqual((p-a)/(b-a), target)
        rate = 4*pi**2/gamma(0.25)**4
        self.assertAlmostEqual(rate, 0.228473290522, places=11)
        bound = rate*abs(z/(1-v*z/2)**2)/abs(B-A)
        self.assertGreater(bound, 0)
        self.assertGreater(2*abs(dz)/(1-abs(z)**2), bound)


class AdditionalChecks(unittest.TestCase):
    def run_script(self, name):
        subprocess.run([sys.executable, "-B", str(ROOT / name)], check=True)

    @unittest.skipUnless(find_spec("sympy"), "independent checker requires SymPy")
    def test_independent_symbolic_checks(self):
        self.run_script("check_square_size.py")

    @unittest.skipUnless(find_spec("mpmath"), "interval checks require mpmath")
    def test_crowded_intervals(self):
        self.run_script("crowded/verify_crowded.py")
        self.run_script("crowded/check_tail.py")


if __name__ == "__main__":
    unittest.main()
