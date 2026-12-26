"""Proof draft A103 / L126. Exact polygonal shape tests."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

import halfturn
from shapearcs import _at_sign, _samples, _sign, check


DEMO = json.loads((Path(__file__).parent / "examples/shapearcs.json").read_text())
SQUARE = [[0, 0], [1, 0], [1, 1], [0, 1]]
BASIC = {"i_to_0", "i_to_infinity", "i_to_1", "i_to_minus_1",
         "acute_unit_arc", "obtuse_unit_arc"}


class ShapeTests(unittest.TestCase):
    def test_all_shapes_reconstructed(self):
        result = check(DEMO)
        self.assertEqual(result["status"], "Proof draft")
        self.assertTrue(result["witness_search_complete"])
        part, = result["components"]
        self.assertTrue(part["cyclic_invariant"])
        self.assertEqual(part["vertices"], 20)
        extra = {f"ratio_{r}_{k}" for r in result["ratios"] for k in ("acute", "obtuse")}
        extra.update(f"cot_{c}_{k}" for c in result["cotangents"] for k in ("shorter", "longer"))
        self.assertEqual(set(part["witnesses"]), BASIC | extra)
        for key, w in part["witnesses"].items():
            with self.subTest(shape=key):
                self.assertGreater(w["radicand"], 0)
                self.reconstruct(key, w, DEMO["polygon"], result["u"])

    def reconstruct(self, name, w, poly, u):
        r, n = w["radicand"], len(poly)

        def add(x, y, k=1):
            return [x[0]+k*y[0], x[1]+k*y[1]]

        def mul(x, y):
            return [x[0]*y[0]+r*x[1]*y[1], x[0]*y[1]+x[1]*y[0]]

        def vec(x, y):
            return [add(a, b, -1) for a, b in zip(x, y)]

        def dot(x, y):
            return add(mul(x[0], y[0]), mul(x[1], y[1]))

        def sign(q):
            return _sign(*q, r)

        points = []
        for t, k in zip(w["times"], w["edges"]):
            z = add(t, [k, 0], -1)
            self.assertGreaterEqual(sign(z), 0)
            self.assertLessEqual(sign(add(z, [1, 0], -1)), 0)
            points.append([add([x, 0], z, y-x) for x, y in zip(poly[k % n], poly[(k+1) % n])])
        a, b, y, z = w["times"]
        for t, v in ((a, b), (b, y), (y, z), (z, add(a, [n, 0]))):
            self.assertGreater(sign(add(v, t, -1)), 0)
        self.assertEqual(add(add(b, a, -1), add(z, y, -1)), [n*u, 0])
        a, b, y, z = points
        e, f = vec(b, a), vec(z, a)
        self.assertEqual(vec(y, z), e)
        d, length, second = dot(e, f), dot(e, e), dot(f, f)
        area = add(mul(e[0], f[1]), mul(e[1], f[0]), -1)
        diff = add(length, second, -1)
        self.assertEqual([d, length, diff, area],
                         [w["dot"], w["first_squared"], w["squared_length_difference"], w["area"]])
        self.assertGreater(sign(area), 0)
        if name.startswith("ratio_"):
            _, ratio, angle = name.split("_")
            self.assertEqual(add(second, length, -F(ratio)**2), [0, 0])
            self.assertEqual(sign(d), {"acute": 1, "obtuse": -1, "right": 0}[angle])
        elif name.startswith("cot_"):
            _, cot, kind = name.split("_")
            self.assertEqual(add(d, area, -F(cot)), [0, 0])
            self.assertEqual(sign(diff), {"shorter": 1, "longer": -1, "equal": 0}[kind])
        elif name in ("i_to_1", "i_to_minus_1"):
            s = 1 if name == "i_to_1" else -1
            self.assertEqual(sign(d), s)
            self.assertEqual(add(area, d, s), length)
        else:
            self.assertEqual((sign(d), sign(diff)),
                             {"i_to_0": (0, 1), "i_to_infinity": (0, -1),
                              "acute_unit_arc": (1, 0), "obtuse_unit_arc": (-1, 0),
                              "square": (0, 0)}[name])

    def test_square_endpoint_and_equalities(self):
        out = check(dict(xy=SQUARE+[SQUARE[0]], ratios=[1, "2/2"], cotangents=[0]))
        part, = out["components"]
        self.assertTrue(part["witness_search_complete"])
        self.assertEqual(out["ratios"], [1])
        self.assertEqual(set(part["witnesses"]), {"square", "ratio_1_right", "cot_0_equal"})
        for key, w in part["witnesses"].items():
            self.reconstruct(key, w, SQUARE, out["u"])

    def test_reversed_and_other_slice(self):
        p = DEMO["polygon"]
        cw = check(dict(DEMO, polygon=[p[0], *p[:0:-1]]))
        self.assertEqual(cw["orientation"], "cw")
        self.assertEqual(cw["components"], check(DEMO)["components"])
        result = check(dict(DEMO, u="1/3"))
        part, = result["components"]
        self.assertTrue(result["witness_search_complete"])
        self.assertIsNone(part["cyclic_invariant"])
        self.assertEqual(set(part["witnesses"]),
                         {"i_to_infinity", "cot_1/20_longer", "cot_-1/20_longer"})
        for key, w in part["witnesses"].items():
            self.reconstruct(key, w, p, result["u"])

    def test_multiple_components(self):
        poly = [[5, 0], [4, 2], [0, 6], [-7, 3], [-1, 0], [-8, -1], [2, -7]]
        result = check(dict(xy=poly))
        a102 = halfturn.check(dict(xy=poly))
        self.assertEqual(len(result["components"]), 5)
        self.assertEqual(result["cells"], a102["cells"])
        for x, y in zip(result["components"], a102["components"]):
            for field in ("cyclic_invariant", "vertices"):
                self.assertEqual(x[field], y[field])
            self.assertEqual(set(x["witnesses"]), BASIC if x["cyclic_invariant"] else set())

    def test_high_dimensional(self):
        out = check(dict(polygon=SQUARE, u="1/3"))
        self.assertFalse(out["witness_search_complete"])
        self.assertEqual(out["unsupported_cells"], 4)
        part, = out["components"]
        self.assertFalse(part["witness_search_complete"])
        self.assertEqual(part["unsupported_cells"], 4)

    def test_identically_zero_and_narrow_sign_intervals(self):
        zero = (0, 0, 0)
        # Two very close irrational roots and one repeated rational root.
        controls = ((-1, 0, 2), (-1-F(1, 10**30), 0, 2), (1, -4, 4), zero)
        signs = {tuple(_at_sign(p, t) for p in controls) for t in _samples(zero, controls)}
        self.assertEqual(signs, {(-1, -1, 1, 0), (-1, -1, 0, 0), (0, -1, 1, 0),
                                 (1, -1, 1, 0), (1, 0, 1, 0), (1, 1, 1, 0)})

    def test_validation(self):
        for bad in (dict(u=0), dict(u="1"), dict(u=True), dict(ratios="1/2"),
                    dict(ratios=[-1]), dict(ratios=[0]), dict(cotangents=[True]),
                    dict(cotangents=["1/0"]), dict(cotangents=[None]),
                    dict(polygon=[[0, 0], [1, 1], [1, 0], [0, 1]])):
            with self.subTest(data=bad), self.assertRaises(ValueError):
                check(dict(DEMO, **bad))


if __name__ == "__main__":
    unittest.main()
