"""Proof draft A102 / L125. Fixed alternating-gap checks."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from halfturn import _roots, _sign, check

DEMO = json.loads((Path(__file__).parent / "examples/halfturn.json").read_text())
SQUARE = [[0, 0], [1, 0], [1, 1], [0, 1]]


class HalfturnTests(unittest.TestCase):
    def test_reconstruct_irrational_witnesses(self):
        result = check(DEMO)
        self.assertEqual(result["status"], "Proof draft")
        self.assertTrue(result["witness_search_complete"])
        self.assertEqual(result["cells"], 20)
        part, = result["components"]
        self.assertTrue(part["cyclic_invariant"])
        self.assertEqual(set(part["witnesses"]), {"rhombus", "rectangle"})
        for kind, w in part["witnesses"].items():
            r = w["radicand"]
            self.assertGreater(r, 0)

            def sub(x, y):
                return [x[0]-y[0], x[1]-y[1]]

            def mul(x, y):
                return [x[0]*y[0]+x[1]*y[1]*r, x[0]*y[1]+x[1]*y[0]]

            def neg(x):
                return [-x[0], -x[1]]

            def vec(x, y):
                return [sub(a, b) for a, b in zip(x, y)]

            def dot(x, y):
                return sub(mul(x[0], y[0]), neg(mul(x[1], y[1])))

            poly = DEMO["polygon"]
            n = len(poly)
            points = []
            for t, k in zip(w["times"], w["edges"]):
                z = sub(t, [k, 0])
                self.assertGreaterEqual(_sign(*z, r), 0)
                self.assertGreaterEqual(_sign(*sub([1, 0], z), r), 0)
                points.append([sub([x, 0], mul([x-y, 0], z))
                               for x, y in zip(poly[k % n], poly[(k+1) % n])])
            a, b, y, z = w["times"]
            self.assertEqual(sub(sub(b, a), sub(y, z)), [F(n, 2), 0])
            a, b, y, z = points
            e, f = vec(b, a), vec(z, a)
            self.assertEqual(vec(y, z), e)
            self.assertEqual(dot(e, f), w["dot"])
            diff = sub(dot(e, e), dot(f, f))
            self.assertEqual(diff, w["squared_length_difference"])
            self.assertEqual(w["area"], sub(mul(e[0], f[1]), mul(e[1], f[0])))
            self.assertGreater(_sign(*w["area"], r), 0)
            self.assertEqual(dot(e, f) == [0, 0], kind == "rectangle")
            self.assertEqual(diff == [0, 0], kind == "rhombus")

    def test_square_and_closing_vertex(self):
        result = check(dict(xy=SQUARE+[SQUARE[0]]))
        self.assertTrue(result["witness_search_complete"])
        part, = result["components"]
        self.assertTrue(part["cyclic_invariant"])
        self.assertEqual(list(part["witnesses"]), ["square"])
        self.assertEqual(part["witnesses"]["square"]["radicand"], 0)

    def test_clockwise_and_other_slice(self):
        p = DEMO["polygon"]
        cw = check(dict(polygon=[p[0], *p[:0:-1]]))
        self.assertEqual(cw["orientation"], "cw")
        self.assertEqual(cw["components"], check(DEMO)["components"])
        result = check(dict(DEMO, u="1/3"))
        self.assertTrue(result["witness_search_complete"])
        part, = result["components"]
        self.assertIsNone(part["cyclic_invariant"])
        self.assertEqual(set(part["witnesses"]), {"rectangle"})

    def test_nongeneric(self):
        result = check(dict(polygon=SQUARE, u="1/3"))
        self.assertEqual(result["unsupported_cells"], 4)
        self.assertFalse(result["witness_search_complete"])

    def test_polynomials(self):
        self.assertEqual(list(_roots([1, -4, 4])), [(F(1, 2), 0, 0)])
        self.assertEqual(list(_roots([0, -1, 1])), [(0, 0, 0), (1, 0, 0)])
        self.assertEqual(list(_roots([-1, 2, 0])), [(F(1, 2), 0, 0)])
        self.assertEqual(list(_roots([2, 1, 1])), [])
        self.assertEqual(len(list(_roots([0, 0, 0]))), 3)

    def test_validation(self):
        for u in ("0", "1", "4/3", True, "1/0"):
            with self.assertRaises(ValueError):
                check(dict(DEMO, u=u))
        with self.assertRaises(ValueError):
            check(dict(polygon=[[0, 0], [1, 1], [1, 0], [0, 1]]))


if __name__ == "__main__":
    unittest.main()
