"""Proof draft. L60 / A37. Check modes, sharp truncation and ray signs."""
import json
from fractions import Fraction as F
from pathlib import Path
import unittest

from conjugate import check, coefficients, power, truncation, value
from geodesics import conj, mul, norm2, polynomial


class ConjugateTests(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((Path(__file__).parent/"examples/conjugate.json").read_text())

    def test_sample(self):
        out = check(self.p)
        self.assertTrue(out["verified"])
        self.assertEqual(out["radial"][0], F(968, 46875))
        self.assertEqual(out["cutoff"]["coefficient_bound"], F(5, 24))
        self.assertEqual(out["cutoff"]["tail"], F(1, 48))

    def test_quadratic_sign_and_correction(self):
        out = check({"coefficients": [[0, 0], [1, 0], [0, "1/4"]]})
        self.assertEqual(out["modes"][1],
                         dict(V=(0, F(1, 2)), T=(0, F(1, 24)), kernel=(0, 0),
                              correction=(0, F(1, 3))))
        self.assertEqual(out["radial"], [F(1, 24), 0, F(-1, 24), 0])

    def test_zero_and_boundary(self):
        zero = check(dict(self.p, radius=0))
        one = check(dict(self.p, radius=1))
        for mode in zero["modes"].values():
            self.assertTrue(all(norm2(z) == 0 for z in mode.values()))
        self.assertTrue(all(m["kernel"] == (0, 0) for m in one["modes"].values()))

    def test_affine(self):
        out = check({"coefficients": [[100, 73], [4, 5]]})
        self.assertTrue(out["verified"])
        self.assertFalse(out["modes"])
        self.assertEqual(out["cutoff"]["tail"], 0)

    def test_arbitrary_rational_ray(self):
        a = polynomial(self.p)
        w = F(3, 5), F(-4, 5)
        b = [mul(z, power(w, i)) for i, z in enumerate(a)]
        for r in (F(1), F(3, 7)):
            # Integrate the ordered polynomial products before collecting by frequency.
            exact = sum(n*mul(conj(x), y)[1]*r**(m+n)/(2*(m+n))
                        for m, x in enumerate(b[1:], 1) for n, y in enumerate(b[1:], 1))
            self.assertEqual(value(coefficients(a, r), "T", w), exact)

    def test_all_truncations(self):
        a = [(0, 0), (F(1), F(2))]+[(F(i, 1024), F((-1)**i, 1024)) for i in range(10)]
        for i in range(1, len(a)):
            self.assertTrue(truncation(a, i)["verified"])
        self.assertEqual(truncation(a, len(a)-1)["coefficient_bound"], 0)

    def test_invalid(self):
        for kw in (dict(radius=2), dict(degree=0), dict(degree=True), dict(degree=4)):
            with self.assertRaises(ValueError):
                check(dict(self.p, **kw))
