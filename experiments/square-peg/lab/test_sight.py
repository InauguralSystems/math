"""Proof draft A111 / L134. Exact tests of the two faces at a fixed observer."""
from fractions import Fraction as F
import json
from math import floor
from pathlib import Path
import unittest

from itinerary import _at, Irregular
from sight import check, _loc, _roots, _rot, _step, _target, sub


EXAMPLE = json.loads((Path(__file__).parent/"examples"/"sight.json").read_text())
SQUARE = [[0, 0], [4, 0], [4, 4], [0, 4]]


class ObserverTests(unittest.TestCase):
    def test_example(self):
        r = check(EXAMPLE, details=True)
        self.assertTrue(r["regular"] and r["comparison"])
        self.assertEqual((r["interior"], r["exterior"]), (9, 9))
        self.assertEqual((r["both_pass"], r["one_pass"], r["neither_pass"]), (4, 5, 0))
        self.assertEqual(r["odd_labels"], [(0, 0, 0, -1)])
        self.assertEqual(r["nonprincipal_subsegments"], 1)
        self.assertEqual(sum(bool(h["jump"]) for h in r["hits"]["A"]), 1)

    def test_reconstruct(self):
        points = EXAMPLE["polygon"]
        poly = [tuple(v) for v in points+[points[0]]]
        for face, hits in check(EXAMPLE, True)["hits"].items():
            for h in hits:
                b, c, k = [_at(poly, t) for t in h["times"]]
                self.assertEqual(_target(b, c, face), k)
                self.assertEqual(_step(b, _rot(sub(c, b)), h["fraction"]), tuple(EXAMPLE["observer"]))
                self.assertTrue(0 < h["fraction"] < 1)
                self.assertEqual(_loc(poly, _target(b, c, "A")), -int(face == "H"))
                self.assertEqual(_loc(poly, _target(b, c, "H")), int(face == "A"))

    def test_different_observers(self):
        for o, counts, odd in [([1, 1], (7, 7), [(0, 0, 0, 0)]), ([2, 0], (4, 6), []),
                               (["13/12", "12/17"], (5, 7), [(0, 0, 0, -1)])]:
            r = check(dict(EXAMPLE, observer=o))
            self.assertEqual((r["interior"], r["exterior"]), counts)
            self.assertEqual(r["odd_labels"], odd)

    def test_change_of_coordinates(self):
        def move(p):
            return [F(1-2*p[1], 3), F(2*p[0]-1, 3)]
        poly = EXAMPLE["polygon"]
        self.assertEqual(check(EXAMPLE), check(dict(polygon=list(map(move, poly[4:]+poly[:4])),
                                                     observer=move(EXAMPLE["observer"]))))

    def test_degenerate_contacts(self):
        r = check(dict(polygon=SQUARE, observer=[1, 1]))
        self.assertFalse(r["regular"])
        self.assertIn("square", r["reason"])
        r = check(dict(EXAMPLE, observer=[4, 4]))
        self.assertFalse(r["regular"])
        self.assertIn("vertex", r["reason"])
        self.assertTrue(check(dict(polygon=SQUARE, observer=[2, 2]))["comparison"])

    def test_invalid(self):
        for o in [[5, 1], [0, 0], [0, 2], None]:
            with self.assertRaises(ValueError):
                check(dict(polygon=SQUARE, observer=o))
        with self.assertRaisesRegex(ValueError, "counterclockwise"):
            check(dict(polygon=SQUARE[::-1], observer=[1, 2]))

    def test_quadratic(self):
        x, y = _roots(F(1), F(0), F(-2))
        self.assertTrue(-2 < x < -1 < 1 < y < 2)
        self.assertEqual((x*y, x+y, 2/y), (-2, 0, y))
        self.assertEqual((floor(x), int(x), floor(y*3+F(4, 5))), (-2, -1, 5))
        self.assertEqual((x % 2, y % 1), (x+2, y-1))
        self.assertEqual(_roots(F(4), F(4), F(1)), [F(-1, 2)])
        self.assertEqual(_roots(F(1), F(1), F(1)), [])
        with self.assertRaises(Irregular):
            _roots(F(0), F(0), F(0))
