"""Proof draft A105 / L128. Anchored shape witnesses and collision checks."""
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import unittest

from arcends import _segments, _vertices, check
from components import _polygon
from halfturn import _sign
from shapearcs import _witnesses


DEMO = json.loads((Path(__file__).parent / "examples/arcends.json").read_text())
SIX = {"i_to_0", "i_to_infinity", "i_to_1", "i_to_minus_1",
       "acute_unit_arc", "obtuse_unit_arc"}


class ArcEndsTests(unittest.TestCase):
    def reconstruct(self, name, w, p, interval):
        """Check each field independently in the witness quadratic field."""
        n, r = len(p), w["radicand"]

        def add(x, y, k=1):
            return [x[0]+k*y[0], x[1]+k*y[1]]

        def mul(x, y):
            return [x[0]*y[0]+x[1]*y[1]*r, x[0]*y[1]+x[1]*y[0]]

        def sub(x, y):
            return [add(a, b, -1) for a, b in zip(x, y)]

        def dot(x, y):
            return add(mul(x[0], y[0]), mul(x[1], y[1]))

        def sign(a):
            return _sign(*a, r)

        points = []
        for t, j in zip(w["times"], w["edges"]):
            u = add(t, [j, 0], -1)
            self.assertGreaterEqual(sign(u), 0)
            self.assertLessEqual(sign(add(u, [1, 0], -1)), 0)
            points.append([add([a, 0], u, b-a) for a, b in zip(p[j % n], p[(j+1) % n])])
        for a, b in pairwise(w["times"]):
            self.assertGreater(sign(add(b, a, -1)), 0)
        left, right = interval
        first = sign(add(w["times"][0], [left, 0], -1))
        last = sign(add(w["times"][-1], [right, 0], -1))
        self.assertTrue(first >= 0 >= last and first*last == 0)
        self.assertEqual(w["anchors"], [k for k, s in (("A", first), ("Z", last)) if not s])
        a, b, y, z = points
        e, f = sub(b, a), sub(z, a)
        self.assertEqual(e, sub(y, z))
        area = add(mul(e[0], f[1]), mul(e[1], f[0]), -1)
        d, length, diff = dot(e, f), dot(e, e), add(dot(e, e), dot(f, f), -1)
        self.assertEqual([area, d, length, diff], [w["area"], w["dot"], w["first_squared"],
                                                  w["squared_length_difference"]])
        self.assertGreater(sign(area), 0)
        if name in ("i_to_1", "i_to_minus_1"):
            s = 1 if name == "i_to_1" else -1
            self.assertEqual(add(area, d, s), length)
            self.assertEqual(sign(d), s)
        else:
            self.assertEqual((sign(d), sign(diff)),
                             {"square": (0, 0), "i_to_0": (0, 1), "i_to_infinity": (0, -1),
                              "acute_unit_arc": (1, 0), "obtuse_unit_arc": (-1, 0)}[name])

    def test_demo_wrap_and_repeated_chord(self):
        out = check(DEMO)
        self.assertEqual(out["status"], "Proof draft")
        self.assertTrue(out["witness_search_complete"])
        self.assertEqual(out["normalized_arc"], [3, 7])
        self.assertEqual(out["cells"], 14)
        self.assertEqual(out["repeated_chord_times"], (F(45, 8), F(41, 6)))
        part, = out["components"]
        self.assertEqual(part["vertices"], 7)
        self.assertEqual(part["both_ends_times"], (3, F(45, 8), F(41, 6), 7))
        self.assertEqual(set(part["witnesses"]), SIX)
        for key, w in part["witnesses"].items():
            self.reconstruct(key, w, DEMO["polygon"], out["normalized_arc"])

    def test_clockwise_and_scale(self):
        p = DEMO["polygon"]
        out = check(dict(polygon=[p[0], *p[:0:-1], p[0]], arc=[3, 2]))
        self.assertEqual(out["orientation"], "cw")
        self.assertEqual(out["components"], check(DEMO)["components"])
        p = [[F(x, 7), F(y, 7)] for x, y in p]
        out = check(dict(xy=p, arc=[3, 2]))
        for key, w in out["components"][0]["witnesses"].items():
            self.reconstruct(key, w, p, out["normalized_arc"])

    def test_no_shared_chord(self):
        p = [[1, 0], [2, 9], [0, 7], [-5, 9], [-4, 0], [-8, -9], [2, -9]]
        out = check(dict(polygon=p, arc=[0, 5]))
        self.assertIsNone(out["repeated_chord_times"])
        part, = out["components"]
        self.assertEqual(part["anchors"], ["A"])
        self.assertEqual(set(part["witnesses"]), SIX-{"i_to_infinity"})

    def test_planar_section_and_deleted_face(self):
        p = [[0, 0], [3, 0], [3, 1], [-2, 1]]
        poly, scale, _ = _polygon(dict(xy=p), None)
        edges = (0, 0, 2, 2)
        times = _vertices(poly, edges, True)
        self.assertEqual(len(times), 4)
        self.assertEqual(sum(t[0] == t[1] for t in times), 2)

        def kinds(segments):
            return {key for s in segments for key, _ in _witnesses(poly, scale, edges, s, (), ())}

        self.assertEqual(kinds(combinations(times, 2)), SIX-{"i_to_infinity"})
        self.assertEqual(kinds(_segments(poly, edges, times)), SIX | {"square"})
        out = check(dict(xy=p, arc=[0, 3]))
        self.assertGreater(out["planar_cells"], 0)
        self.assertGreater(out["cells_touching_collisions"], 0)
        part, = out["components"]
        for key, w in part["witnesses"].items():
            self.reconstruct(key, w, p, out["normalized_arc"])

    def test_only_collisions(self):
        p = [[0, 0], [1, 0], [2, 0], [3, 0], [3, 1], [0, 1]]
        for arc in ([0, 1], [0, 3], [2, 4]):
            out = check(dict(polygon=p, arc=arc))
            self.assertEqual(out["cells"], 0)
            self.assertEqual(out["components"], [])
            self.assertIsNone(out["repeated_chord_times"])

    def test_separate_components(self):
        p = [[0, 0], [4, 0], [4, 1], [3, 1], [3, 2], [1, 2], [1, 1], [0, 1]]
        out = check(dict(polygon=p, arc=[1, 0]))
        self.assertEqual([c["anchors"] for c in out["components"]], [["A"], ["A", "Z"], ["Z"]])
        self.assertEqual(out["repeated_chord_times"], (2, 7))

    def test_validation(self):
        for arc in (None, [1], [3, 3], [0, 5], [1, -1], [0, True], ["1", 2]):
            with self.subTest(arc=arc), self.assertRaises(ValueError):
                check(dict(DEMO, arc=arc))
        with self.assertRaises(ValueError):
            check(dict(polygon=[[0, 0], [1, 1], [1, 0], [0, 1]], arc=[0, 3]))


if __name__ == "__main__":
    unittest.main()
