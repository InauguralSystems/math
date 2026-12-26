"""Proof draft A92 / L115. Exact PL graph controls and cone inequalities."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from shear import _apply, _bounds, _columns, _height, _pieces, _read, _solve, check

EXAMPLE = json.loads((Path(__file__).parent / "examples/shear.json").read_text())


class ShearTest(unittest.TestCase):
    def test_corner_solution(self):
        result = check(EXAMPLE)
        self.assertEqual(result["cells"], 25)
        self.assertEqual(result["area_Q"], F(1601, 64))
        self.assertEqual(result["area_C"], result["area_Q"])
        first = result["forward"][0]
        self.assertEqual(first, result["inverse"][0])
        self.assertEqual(first["P"], (3, F(1, 20)))
        self.assertEqual(first["D"], (2, F(1, 10)))
        self.assertEqual(first["horizontal_drop"], 1)
        self.assertTrue(first["above"])

    def test_both_directions_fix_the_graph(self):
        result = check(EXAMPLE)
        for key in ["forward", "inverse"]:
            row = result[key][1]
            for z in "PQCD":
                self.assertEqual(row[z], (2, F(1, 10)))
            self.assertEqual(row["horizontal_drop"], 0)

    def test_horizontal_graph(self):
        result = check(dict(graph=[[0, 0], [1, 0]],
                            forward=[[3, 5], [4, -1]], inverse=[[-2, 5]]))
        self.assertEqual(result["forward"][0], result["inverse"][0])
        self.assertEqual(result["forward"][1]["C"], (5, -1))
        self.assertEqual(result["area_Q"], 1)
        self.assertEqual(result["bounds"]["inverse_min_slope"], 1)

    def test_signed_area_identity(self):
        graph = [[0, 2], [5, "3/2"], [9, "7/4"]]
        result = check(dict(graph=graph))
        # Integrating 1-a+b+ab over the finite parameter square gives this value.
        self.assertEqual(result["area_Q"], 9**2 + F(1, 16))

    def test_round_trip_and_perpendicular_sides(self):
        pieces = list(_pieces(EXAMPLE["graph"]))
        for u, v in product(range(-2, 8), range(-3, 4)):
            z = F(u), F(v, 3)
            row = _read(z, pieces, False)
            self.assertEqual(row, _read(row["C"], pieces, True))
            p, q, c, d = [row[k] for k in "PQCD"]
            shift = (p[1]-q[1], q[0]-p[0])
            self.assertEqual((d[0]-p[0], d[1]-p[1]), shift)
            self.assertEqual((c[0]-q[0], c[1]-q[1]), shift)
            self.assertEqual(row["above"], z[1] > _height(z[0], pieces))

    def test_cone_bounds(self):
        bound = _bounds(F(1, 20))
        self.assertEqual(bound["determinant_lower"], F(359, 400))
        self.assertEqual(bound["slope_margin"], F(359, 420))
        self.assertEqual(bound["inverse_min_slope"], F(19, 21))
        self.assertGreater(_bounds(F(4142, 10000))["slope_margin"], 0)
        with self.assertRaises(ValueError):
            _bounds(F(4143, 10000))

    def test_secant_ratios(self):
        L = F(4, 25)
        limit = _bounds(L)["inverse_min_slope"]
        self.assertEqual(limit, (1-L)/(1+L))
        for a, b, e in product([i*L/3 for i in range(-3, 4)], repeat=3):
            dv = _solve(_columns(a, b, True), (e, 1))
            dx, dy = _apply(_columns(a, b, False), *dv)
            self.assertGreater(dx, 0)
            self.assertGreaterEqual(dy/dx, limit)

    def test_invalid(self):
        for raw in [None, {}, dict(graph=[[0, 0]]), dict(graph=[[2, 1], [1, 1]]),
                    dict(graph=[[0, 0], [1, 1]]), dict(EXAMPLE, inverse="bad"),
                    dict(EXAMPLE, forward=[[1]])]:
            with self.assertRaises(ValueError):
                check(raw)


if __name__ == "__main__":
    unittest.main()
