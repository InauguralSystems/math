"""Exact side recovery and finite boundary tests."""
from fractions import Fraction as F
import unittest

from sizelaw import (ZERO, ONE, I, UNITS, add, boundary, control, modes,
                     mul, nonquarter, norm2, recover)


class SizeLawTests(unittest.TestCase):
    def test_joint_polynomial(self):
        # T(X) = X^4 + 1/4 for the four marks z^4 = 1/16, L=(i-1)z.
        t = [F(1, 4), 0, 0, 0, 1]
        t2 = [F(1, 16), 0, 0, 0, F(1, 2), 0, 0, 0, 1]
        for name, n, expected in [('shared', 4, t), ('split', 4, [1]),
                                  ('mixed', 5, t), ('repeated', 8, t2),
                                  ('boundary', 0, [1])]:
            with self.subTest(name=name):
                self.assertEqual(control(name), (n, [(c, 0) for c in expected]))

    def test_first_residual_multiplicity(self):
        # p=(z-1/2)^2, q=z-1/2, L=i. The answer must be (X-i)^2.
        self.assertEqual(recover([F(1, 4), -1, 1], [(F(-1, 2), 0), ONE], [I]),
                         [(-1, 0), (0, -2), ONE])
        with self.assertRaises(ValueError):
            recover([1, 2], [ZERO], [I])

    def test_cancelling_errors(self):
        # At +/- 1/2 the two errors sum to zero but neither is zero.
        p = [F(-1, 4), 0, 1]
        self.assertEqual(recover(p, [ZERO, ONE], [I]), [ONE])
        # With the second residual identically zero both roots contribute.
        self.assertEqual(recover(p, [ZERO], [ZERO, I]), [(F(1, 4), 0), ZERO, ONE])

    def test_scalar_means_and_jensen(self):
        # Both shape means are r^5/10 once the four quartic roots are inside.
        for factor in [(-2, 2), (2, 2)]:
            self.assertEqual(F(1, 20)**2*norm2(factor)/norm2((-1, 1)), F(1, 100))
        # Exponentiated sum of log^+(|L|/threshold), using |L|^4.
        fourth = control('shared')[1][0][0]
        self.assertEqual(max(1, fourth/F(1, 2)**4), 4)
        self.assertEqual(max(1, fourth), 1)

    def test_nonquarter(self):
        root, side = nonquarter()
        self.assertEqual(root, (F(1, 2), 0))
        self.assertEqual(side, (F(-8, 15), F(8, 15)))
        self.assertEqual(norm2(side), F(128, 225))

    def test_fourier(self):
        # Check complex-linear identities on a basis.
        for j in range(4):
            points = [ZERO]*4
            points[j] = ONE
            coeff = modes(points)
            for k, point in enumerate(points):
                self.assertEqual(add(*(mul(UNITS[(k*m) % 4], c)
                                       for m, c in enumerate(coeff))), point)
        for a, side in [(ONE, ZERO), (ZERO, ONE)]:
            b, step = add(a, side), mul(I, side)
            _, u, v, w = modes([a, b, add(b, step), add(a, step)])
            self.assertEqual((v, w), (ZERO, ZERO))
            self.assertEqual(2*norm2(u), norm2(side))

    def test_finite_boundary(self):
        line = [(F(k, 3), 0) for k in (-3, -1, 1, 3)]
        for support, expected in [(UNITS, 2), (line, 0)]:
            marks = list(boundary(support))
            self.assertEqual(len(marks), 256)
            self.assertTrue(all(F(5, 8) <= y <= 1 for x, y in marks))
            self.assertEqual(max(x for x, y in marks if y == 1), expected)
            for k in (1, 3, 10):
                values = [x*y**k for x, y in marks]
                peak = max(values)
                self.assertGreater(peak, 0)
                moments = [sum(v**j for v in values)/256 for j in (1, 2, 3)]
                for j, moment in enumerate(moments, 1):
                    self.assertTrue(peak**j/256 <= moment <= peak**j)
                self.assertLessEqual(moments[1]**2, moments[0]*moments[2])


if __name__ == '__main__':
    unittest.main()
