"""Finite controls for Spiral_Slots.md. Run with python3 test_spiral_slots.py.

Only the standard library is used. The A316 radii are inputs here. This file
does not check the analytic classification, the cap construction or Lean.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from unittest import TestCase, main


def close_pairs(seed, triples):
    """Least set containing seed and the third member of any pair hit."""
    kept = set(seed)
    edges = [frozenset(edge) for edge in triples]
    if any(len(edge) != 3 for edge in edges):
        raise ValueError("three distinct indices required")
    while True:
        before = len(kept)
        for edge in edges:
            if len(edge & kept) >= 2:
                kept.update(edge)
        if len(kept) == before:
            return kept


class SpiralSlots(TestCase):
    def test_increasing_displacements(self):
        count = 0
        for f in combinations(range(14), 7):
            d = [x - n for n, x in enumerate(f, 3)]
            self.assertTrue(all(a <= b for a, b in zip(d, d[1:])))
            count += 1
        self.assertEqual(count, 3432)

    def test_shift_identity_including_negative_steps(self):
        # Synthetic commensurable ratios, unrelated to actual square shapes.
        t = Q(2, 3)
        powers = [0, 2, 7, 3]
        for k in powers[1:]:
            q = t ** (2 * k)
            for p in powers:
                lam = (t**p / t**k) ** 2
                self.assertEqual(lam**k, q ** (p - k))
                self.assertEqual((t ** (2 * (40 + p - k))) /
                                 (t ** (2 * 40)), lam)

    def test_outward_and_inward_control(self):
        # An expanding arclength map can have negative displacement.
        # A contracting one can skip arbitrarily many indices.
        s = lambda n: Q(1, n)
        skip = []
        for n in range(1, 101):
            self.assertEqual(s(2 * n) / s(n), Q(1, 2))
            skip.append(2 * n - n)
        self.assertEqual(skip[-1], 100)

    def test_varying_roles_semigroup(self):
        # Exact rational scales for an abstract ordered recurrence.
        # Prime factorization distinguishes all triples of exponents.
        p = (2, 3, 5)
        depth = 10
        den = {2**i * 3**j * 5**k
               for i, j, k in product(range(depth + 1), repeat=3)
               if i + j + k <= depth}
        self.assertEqual(len(den), 286)
        for d in den - {1}:
            parents = [d // q for q in p if d % q == 0]
            self.assertTrue(parents)
            for b in parents:
                self.assertTrue({b, 2*b, 3*b, 5*b} <= den)
        for q in p:
            # An arbitrarily extendible ray of slots missing role q.
            h = next(x for x in p if x != q)
            self.assertTrue(all(h**n % q for n in range(1, depth + 1)))

    def test_arithmetic_identity(self):
        for b, d in product(range(1, 8), repeat=2):
            for u in [Q(1, 5), Q(7, 8), Q(8, 7), Q(4)]:
                self.assertEqual(u**(b+d) - (1-u**b)*(1-u**d),
                                 u**b + u**d - 1)
                if u > 1:
                    self.assertGreater(1+u**(b+d+1), u**b+u**d)

    def test_closure_examples(self):
        for size in [2, 5, 60]:
            # The incidence forest cannot propagate from two seeds past
            # the first edge. Two-site overlaps can propagate indefinitely
            # in the infinite version of the second example.
            tree = [(2*i, 2*i+1, 2*i+2) for i in range(size)]
            strip = [(i, i+1, i+2) for i in range(size)]
            self.assertEqual(close_pairs({0, 1}, tree), {0, 1, 2})
            self.assertEqual(close_pairs({0, 1}, reversed(strip)),
                             set(range(size + 2)))
            self.assertEqual(close_pairs({0}, strip), {0})

    def test_enclosure_implications(self):
        # From A316: r_A=1; r_B<.659, r_C>.300, r_D<.811,
        # and C is the minimum, D the second largest.
        rmin = Q(300, 1000)
        second_max = Q(811, 1000)
        theta = Q(369, 1000)
        L = Q(10, 3)
        self.assertEqual(rmin * L, 1)  # A316's lower bound is strict
        self.assertLess(theta * second_max, rmin)
        self.assertGreater(Q(370, 1000) * second_max, rmin)

    def test_projection_and_triangle_slack(self):
        R, b = Q(101, 100), Q(11, 10)
        self.assertGreater(b, R)
        self.assertLess(2*R**2 - 1, Q(103, 100)**2)
        # R sqrt(4 - 2 sqrt(2)) < b iff 4R² - b² < 2R² sqrt(2).
        left = 4*R**2 - b**2
        self.assertGreater(left, 0)
        self.assertLess(left**2, 8*R**4)
        # Check the test can fail when the radius allowance is larger.
        R2 = Q(102, 100)
        self.assertGreater(4*R2**2 - b**2, 0)
        self.assertGreater((4*R2**2 - b**2)**2, 8*R2**4)

    def test_isolated_large_lap_counts_leave_empty_bands(self):
        # At s_j = 16^(-j), put mu_j = s_j^2 and N_j = mu_j^(-2).
        # Every weight exceeds one, yet the band at a = s_j/4
        # lies strictly between consecutive centers for every j.
        theta, L = Q(369, 1000), Q(10, 3)
        for j in range(1, 30):
            s = Q(1, 16**j)
            mu, laps = s**2, 16**(4*j)
            self.assertGreater(mu**2 * (laps + 1), 1)
            a = s / 4
            self.assertLess(s / 16, theta * a)
            self.assertLess(L * a, s)

    def test_lap_scales(self):
        for j in range(1, 30):
            mu = Q(1, 4**j)
            # N = mu^(-3/2) compared with N = mu^(-2)
            self.assertEqual(mu**2 * (8**j + 1), Q(1, 2**j)+mu**2)
            self.assertGreaterEqual(mu**2 * (16**j + 1), 1)


if __name__ == "__main__":
    main(verbosity=2)
