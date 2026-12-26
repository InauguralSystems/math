"""Regression checks for the full integer tail and the threshold."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from runpy import run_path
import unittest

if __package__:
    from . import verify_hub as hub
else:
    import verify_hub as hub


def diagonal_search(m):
    # The lab solver works with opposite corners and independent elimination.
    solver = Path(__file__).resolve().parents[2] / "lab" / "search.py"
    return run_path(str(solver))["search"]({"polygon": hub.vertices(m)})


def orbit(m, edges):
    den, nums = hub.cramer(hub.table(m), edges)
    polygon = hub.vertices(m)
    points = []
    for edge, numerator in zip(edges, nums):
        a, b = polygon[edge], polygon[(edge+1) % len(polygon)]
        t = Fraction(numerator, den)
        points.append(tuple(u+t*(v-u) for u, v in zip(a, b)))
    return tuple(sorted(points))


class HubTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not __debug__:
            raise RuntimeError("Run without -O to enable the certificate.")
        hub.verify_polygon()
        cls.counts, cls.hits, cls.maxima = hub.enumerate_squares()

    def test_tail(self):
        self.assertEqual((hub.M, hub.N), (135, 16))
        self.assertEqual(hub.MAX_SQUARED, Fraction(3988088116, 2405601))
        self.assertEqual(self.counts, {"outside": 15912, "opposed": 41, "inside": 7})
        self.assertEqual(len(set(self.hits)), 7)
        self.assertEqual(self.maxima, [(0, 6, 11, 11)])  # Must allow repeated edges.

    def test_sign_requires_full_degree_and_strict_constant(self):
        # First positive samples can disguise a later sign change.
        self.assertIsNone(hub.sign([3, 2, 1]))
        self.assertIsNone(hub.sign([0, 1]))
        self.assertEqual(hub.sign([0, 0, 0]), 0)
        self.assertEqual(hub.sign([1, 2, 5]), 1)
        self.assertEqual(hub.sign([-1, -2, -5]), -1)

    def test_diagonal_solver(self):
        for m in (135, 1000, 10000, 1000000):
            with self.subTest(m=m):
                data = diagonal_search(m)
                self.assertTrue(data["finite_list_complete"])
                self.assertEqual(data["counts"]["combinations"], 16**4)
                self.assertEqual(data["counts"]["singular"], 16)
                # All 16 single-edge assignments are singular. Collinearity
                # forces collapse, so none can contribute a positive square.
                table = hub.table(m)
                for edge in range(16):
                    self.assertEqual(hub.cramer(table, (edge,)*4), (0, (0, 0, 0, 0)))
                squares = data["squares"]
                self.assertEqual(len(squares), 7)
                self.assertEqual(max(Fraction(q["side_squared"]) for q in squares),
                                 hub.MAX_SQUARED)
                found = set()
                for square in squares:
                    pts = tuple(sorted(tuple(map(Fraction, xy))
                                       for xy in square["vertices"].values()))
                    d2 = sorted((x-u)**2+(y-v)**2 for (x, y), (u, v) in combinations(pts, 2))
                    s2 = Fraction(square["side_squared"])
                    self.assertGreater(s2, 0)
                    self.assertEqual(d2, [s2]*4 + [2*s2]*2)
                    found.add(pts)
                self.assertEqual(found, {orbit(m, edges) for edges in self.hits})

    def test_just_below_threshold(self):
        hub.verify_polygon(start=134)
        data = diagonal_search(134)
        self.assertTrue(data["finite_list_complete"])
        self.assertEqual(len(data["squares"]), 9)
        self.assertGreater(max(Fraction(q["side_squared"]) for q in data["squares"]),
                           hub.MAX_SQUARED)


if __name__ == "__main__":
    unittest.main()
