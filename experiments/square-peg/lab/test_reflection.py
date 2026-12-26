"""Proof draft. Signed circuit and two-gap checks."""
from collections import Counter
import json
from pathlib import Path
from random import Random
import unittest

from reflection import _recover, _reflect, check, invert, project, ZERO

DATA = json.loads((Path(__file__).parent/"examples/reflection.json").read_text())


class ReflectionTests(unittest.TestCase):
    def test_cut(self):
        d = check(DATA, True, True)
        self.assertEqual(d["catalog"]["larger"], 12)
        self.assertEqual(d["direct"], [[0, 0, 0, -1], [1, -1, 0, 1]])
        self.assertEqual(d["recovered"], d["direct"])
        self.assertEqual(d["outside"], [[0, 0, 0, 1], [1, -1, 0, -1]])
        self.assertEqual(d["interior"][0]["gap_zero"], [[0, -1], [1, 1]])
        self.assertEqual(d["exterior"][0]["positive"], -1)
        self.assertEqual(d["interior"][0]["signed_hits"][2:4], [7, -1])

    def test_other_lengths(self):
        for length in ("10", "70"):
            d = check(dict(DATA, length=length))
            self.assertTrue(d["binary"])
            self.assertEqual(d["direct"], [])
            self.assertEqual(d["recovered"], [])

    def test_irregular(self):
        poly = [[0, 0], [100, 0], [100, 75], [0, 75]]
        d = check(dict(DATA, polygon=poly, observer=[9, 7], length=5))
        self.assertFalse(d["regular"])
        self.assertNotIn("direct", d)

    def test_coincident_indices(self):
        b = (-1, 0)
        base = project({(ZERO, ZERO): 1})
        extra = project({(ZERO, ZERO): 1, (b, ZERO): 2, (ZERO, b): 2})
        self.assertEqual(base["short"], extra["short"])
        self.assertNotEqual(base["long"], extra["long"])
        self.assertEqual(extra["long"], [[0, 0, 0, -2], [1, -1, 0, -2],
                                         [1, 0, 0, 2], [2, -1, 0, 2]])
        self.assertEqual(len(extra["inverted"]), 3)

    def test_two_alternatives(self):
        for key, parity in (((ZERO, ZERO), (1, 0)), ((ZERO, (2, -1)), (0, 1))):
            d = project({key: 1})
            self.assertEqual((d["good_side"] % 2, d["bad_diagonal"] % 2), parity)

    def test_random_formal_reconstruction(self):
        rng = Random(155)
        for _ in range(200):
            side = Counter()
            for _ in range(20):
                pair = rng.randint(-8, 8), rng.randint(-8, 8)
                key = (pair, ZERO) if rng.randint(0, 1) else (ZERO, pair)
                side[key] += rng.randint(-7, 7)
            d = project(side)
            self.assertEqual(d["good_side"], side[ZERO, ZERO])
            for m, h, j, n in d["short"]:
                if (h, j) != ZERO:
                    self.assertIn(m, (-h, 1+j))

    def test_half_integer_thresholds(self):
        first = (2, -3)
        side = {(ZERO, (3, -4)): 3, (ZERO, (5, -4)): -1, (ZERO, ZERO): 2, (first, ZERO): -3}
        d = project(side)
        for pole in (ZERO, first, (5, -4)):
            for r in range(-6, 7):
                def above(key):
                    return sum(n for m, h, j, n in d[key] if m >= 1-r and (h, j) == pole)
                target = sum(n for (a, b), n in side.items() if a == pole and a[0]+b[1] == r)
                self.assertEqual(above("long")-above("short"), target)

    def test_invalid_tables(self):
        with self.assertRaises(ValueError):
            project({((1, 0), (0, 1)): 1})
        with self.assertRaises(ArithmeticError):
            invert({(1, 0, 0): 1}, {})
        with self.assertRaises(ArithmeticError):
            _recover({(2, ZERO, ZERO): 1})
        with self.assertRaises(ArithmeticError):
            _reflect({(1,): 1}, 2)


if __name__ == "__main__":
    unittest.main()
