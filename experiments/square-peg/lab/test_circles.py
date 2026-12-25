"""Proof draft A16. Exact event signs, tangencies and polygon controls."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import unittest

from circles import at, check, fields, radical_sign, roots, visits
from components import _polygon


BOX = [[0, 0], [1, 0], [1, 1], [0, 1]]


class CircleTests(unittest.TestCase):
    def test_signs(self):
        self.assertEqual(radical_sign(-3, 2, F(9, 4)), 0)
        self.assertEqual(radical_sign(-3, 2, F(9, 4)+F(1, 10**50)), 1)
        self.assertEqual(radical_sign(3, -2, F(9, 4)+F(1, 10**50)), -1)
        p = (-1, 0, 2)
        t = list(roots(p))[1]
        self.assertEqual([at(p, t, s) for s in [-1, 0, 1]], [-1, 0, 1])
        q = (1, -4, 4)
        t, = roots(q)
        self.assertEqual([at(q, t, s) for s in [-1, 0, 1]], [1, 0, 1])
        self.assertEqual(at((0, 0, 0), t, 1), 0)

    def test_polygon_sample(self):
        data = json.loads((Path(__file__).parent / "examples" / "circles.json").read_text())
        out = check(data)
        self.assertEqual(out["radius_squared"], "25/4")
        self.assertEqual(out["max_visits"], 10)
        path, _, _ = _polygon(data, None)
        counts = [visits(list(fields(path, a, b, F(25, 4))), (0, 0, 0), 0)
                  for a, b in pairwise(path)]
        self.assertEqual(max(counts), 8)
        self.assertEqual(visits(list(fields(path, path[5], path[6], F(25, 4))),
                                (F(1, 2), 0, 0), 0), 10)

    def test_tangent_and_corner(self):
        expected = {"1/2": 2, 1: 3, "9/8": 4, "5/4": 2, 2: 1, 3: 0}
        for r2, n in expected.items():
            self.assertEqual(check(dict(polygon=BOX, radius_squared=r2))["max_visits"], n)
        out = check(dict(polygon=BOX, radius_squared="9/8"))
        self.assertEqual(out["witness"]["side"], "right")

    def test_tiny_interval(self):
        # Both top corners can lie outside only for centers very near the midpoint.
        r2 = F(5, 4)-F(1, 10**40)
        self.assertEqual(check(dict(polygon=BOX, radius_squared=r2))["max_visits"], 4)

    def test_dyadic_similarity_and_subdivision(self):
        for path in [BOX, BOX[::-1], [BOX[0], ["1/2", 0], *BOX[1:], BOX[0]],
                     [[F(x, 7)-1, F(y, 7)+5] for x, y in BOX]]:
            self.assertEqual(check(dict(polygon=path, dyadic=1))["max_visits"], 2)

    def test_bad_input(self):
        for extra in [{}, {"dyadic": True}, {"dyadic": 0}, {"radius_squared": -1},
                      {"dyadic": 2, "radius_squared": 1}]:
            with self.assertRaises(ValueError):
                check(dict(polygon=BOX, **extra))
        with self.assertRaises(ValueError):
            check(dict(polygon=[BOX[i] for i in (0, 2, 1, 3)], dyadic=2))


if __name__ == "__main__":
    unittest.main()
