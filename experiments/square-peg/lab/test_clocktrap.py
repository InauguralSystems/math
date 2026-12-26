"""Proof draft. Exact marked trapezoids, including the short-gap boundary case."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from clocktrap import check
from endpoint import dot, sub
from itinerary import _at
from sight import _loc, _rot, _step


DATA = json.loads((Path(__file__).parent/"examples/clocktrap.json").read_text())
ZERO = (0, 0)


class ClockTrapTests(unittest.TestCase):
    def test_tables(self):
        result = check(DATA)
        self.assertEqual((result["count"], result["exterior"], result["boundary"]), (10, 7, 0))
        self.assertEqual(result["side"], [[(-1, 0), ZERO, -1], [ZERO, (0, -1), -1]])
        self.assertEqual(result["total"], [[(-1, 0), ZERO, 1], [ZERO, (0, -1), 1]])
        self.assertEqual(result["outside"], [[ZERO, (-1, 0), -1]])
        self.assertEqual(result["inside_at_P"], [[(-1, 0), 1], [(0, -1), 1], [ZERO, 1]])

    def test_geometry(self):
        polygon = [tuple(map(F, p)) for p in DATA["polygon"]]
        poly = polygon+polygon[:1]
        for hit in check(DATA, True)["trapezoids"]:
            pc, _, _, tc = hit["times"]
            self.assertEqual((tc-pc) % len(polygon), F(DATA["gap"]))
            p, s, q, t = [_at(poly, x) for x in hit["times"]]
            z = sub(s, p)
            v = hit["fraction"]
            self.assertTrue(0 < v < 1)
            self.assertEqual(sub(q, s), _rot(z))
            self.assertEqual(_step(p, _rot(z), v), t)
            self.assertEqual(_loc(poly, _step(p, _rot(z), 1)), -1 if hit["outside"] else 1)
            lengths = [dot(w, w) for w in (sub(t, p), z, sub(t, q), sub(q, p))]
            self.assertTrue(all(x < y for x, y in zip(lengths, lengths[1:])))

    def test_intermediate_boundary(self):
        d = check(dict(DATA, gap="1/2"), True)
        self.assertEqual((d["count"], d["boundary"]), (11, 1))
        self.assertNotIn("outside", d)
        self.assertTrue(d["verified"])

    def test_inside_is_conditional(self):
        left, right = (check(dict(DATA, gap=g)) for g in ("29/10", "31/10"))
        self.assertEqual(left["side"], right["side"])
        self.assertEqual(left["total"], right["total"])
        self.assertEqual(left["inside_at_P"], [])
        self.assertEqual(right["inside_at_P"], [[ZERO, -1]])

    def test_square_at_gap(self):
        d = check(dict(polygon=[[0, 0], [2, 0], [2, 2], [0, 2]], gap=3))
        self.assertFalse(d["regular"])
        self.assertIn("square", d["reason"])

    def test_cyclic_start_and_similarity(self):
        shifted = DATA["polygon"][3:]+DATA["polygon"][:3]
        moved = [[str(1-3*F(y, 11)), str(2+3*F(x, 11))] for x, y in shifted]
        self.assertEqual(check(DATA), check(dict(DATA, polygon=moved)))

    def test_invalid(self):
        for gap in (-1, 0, 6):
            with self.assertRaises(ValueError):
                check(dict(DATA, gap=gap))
        with self.assertRaises(ValueError):
            check(dict(DATA, polygon=DATA["polygon"][::-1]))


if __name__ == "__main__":
    unittest.main()
