"""Proof draft A64 / L87. Exact comparison loops and failed tests."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from circuit import check, verify, _feasible, _weights, _circuits


EXAMPLE = json.loads((Path(__file__).parent / "examples/circuit.json").read_text())["polygon"]


def profile(poly):
    return tuple(row["winding_gcd"] for row in check(dict(polygon=poly))["tests"])


class CircuitTests(unittest.TestCase):
    def test_nonconvex(self):
        result = check(dict(polygon=EXAMPLE))
        self.assertTrue(result["certified"])
        self.assertEqual(result["status"], "Proof draft")
        self.assertEqual(tuple(r["winding_gcd"] for r in result["tests"]), (0, 1, 0, 1, 1, 0))
        inside = result["tests"][1]
        loop = inside["sample"]
        self.assertTrue(any(a[0] < b[0] for a, b in zip(loop, loop[1:])))
        self.assertEqual(inside["clearance_squared"], F(81, 784))
        poly = EXAMPLE+EXAMPLE[:1]
        self.assertTrue(verify(poly, "inside", -1, loop))
        self.assertFalse(verify(poly, "inside", 1, loop))
        self.assertFalse(verify(poly, "inside", -1, loop[:-1]))
        self.assertFalse(verify(poly, "inside", -1, loop[:1]*2))

    def test_coordinates(self):
        self.assertEqual(profile(EXAMPLE[::-1]), profile(EXAMPLE))
        self.assertEqual(profile([[x, -y] for x, y in EXAMPLE]), (1, 0, 1, 0, 0, 1))
        rotated = [[F(x-2*y, 3), F(2*x+y, 3)+7] for x, y in EXAMPLE]
        self.assertEqual(profile(rotated), profile(EXAMPLE))

    def test_tip(self):
        self.assertEqual(profile([[0, 0], [3, 0], [0, 3]]), (0,)*6)
        self.assertEqual(profile([[0, 0], [4, 0], [2, 4]]), (1,)*6)

    def test_vertical(self):
        ring = [[0, 0], [5, 0], [5, 8], [4, 8], [4, 1], [1, 1], [1, 8], [0, 8]]
        self.assertEqual(profile(ring), (1,)*6)
        self.assertEqual(profile(ring+[[0, 1], [0, 0]]), (1,)*6)

    def test_strict(self):
        for p in [[(0, 0)], [(0, 0), (0, -2), (0, 1)], [(-1, -2), (2, 0), (0, 3)]]:
            self.assertTrue(_feasible(p))
            weights = _weights(p)
            self.assertGreater(min(weights), 0)
            self.assertEqual(sum(weights), 1)
            for xs in zip(*p):
                self.assertEqual(sum(w*x for w, x in zip(weights, xs)), 0)
        for p in [[(1, 2)], [(0, 0), (1, 1)], [(-1, 0), (1, 0), (0, 1)]]:
            self.assertFalse(_feasible(p))

    def test_graph(self):
        g = {0: [(1, 1)], 1: [(0, -1)], 2: [(2, -2), (2, 2)]}
        count, gen, walk = _circuits(g)
        self.assertEqual((count, gen), (2, 2))
        self.assertEqual(abs(walk[-1][1]-walk[0][1]), 2)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            profile([[0, 0], [1, 1], [1, 0], [0, 1]])
