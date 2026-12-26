"""Proof draft A118 / L141. Exact checks of fixed-length labels and signs."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import unittest

from bridge import _avoid, _first
from endpoint import cross, direct_winding, dot, intersects, point, sub
from itinerary import _at
from sight import _loc, _rot, _target
from smallturn import check, compare_band, _crossings, _reading, Irregular

DEMO = json.loads((Path(__file__).parent/"examples"/"smallturn.json").read_text())


class SmallTurnTests(unittest.TestCase):
    def test_example(self):
        out = check(DEMO)
        self.assertEqual(out["clearance_squared"], F(16, 25))
        self.assertTrue(out["regular"] and out["below_clearance"])
        self.assertEqual((out["count"], out["signed"], out["weighted"]), (16, 0, -1))
        self.assertEqual(out["groups"], [dict(N=0, j=0, c=0, count=15, signed=1),
                                         dict(N=1, j=0, c=0, count=1, signed=-1)])

    def test_hits_and_determinants(self):
        poly = list(map(point, DEMO["polygon"]))
        poly += poly[:1]
        normals = [_rot(sub(b, a)) for a, b in pairwise(poly)]
        o = point(DEMO["observer"])
        for hit in check(DEMO, True)["hits"]:
            x, y, h, r = [hit[v] for v in "XYHR"]
            self.assertEqual([x, y, h], [_at(poly, v) for v in hit["times"]])
            z = sub(y, x)
            self.assertEqual(dot(z, z), F(1, 4))
            self.assertEqual(_target(x, y, "H"), h)
            self.assertEqual(_target(x, y, "A"), r)
            self.assertEqual(_loc(poly, r), -1)
            a, b, c = [normals[int(i)] for i in hit["times"]]
            u, v = dot(b, _rot(z)), dot(c, sub(_rot(z), z))
            det = -a[0]*(b[1]*v-u*c[1])+a[1]*(b[0]*v-u*c[0])
            self.assertGreater(hit["sign"]*det, 0)
            # Use another boundary path closed by Y->O. The signed intersection
            # of this loop with X->R is its winding at R minus its winding at X.
            i, j, _ = hit["times"]
            target = next(p for p in reversed(poly) if cross(sub(p, o), sub(x, o)))
            path = [o]+_avoid(poly, i, _first(poly, o, target), j)
            self.assertFalse(intersects(y, o, x, x) or intersects(y, o, r, r))
            closure = _crossings([y, o], x, r)
            self.assertEqual(hit["N"]+closure, direct_winding(path, r)-direct_winding(path, x))

    def test_labels_and_other_lengths(self):
        r = check(dict(DEMO, length="1/10"))
        self.assertEqual((r["count"], r["weighted"]), (6, 0))
        r = check(dict(DEMO, length="6/5"))
        self.assertFalse(r["below_clearance"])
        self.assertIn(dict(N=0, j=-1, c=-1, count=1, signed=-1), r["groups"])
        self.assertEqual(r["weighted"], -1)
        self.assertEqual(check(dict(DEMO, length=19))["count"], 0)

    def test_without_observer(self):
        bare = {k:v for k,v in DEMO.items() if k != "observer"}
        a = check(bare)
        b = check(DEMO)
        self.assertEqual(a["short_groups"], b["short_groups"])
        self.assertEqual((a["short_weighted"], b["weighted"]), (-2, -1))
        self.assertNotIn("weighted", a)
        self.assertNotIn("side_squared_lower_bound", a)
        self.assertNotIn("side_squared_lower_bound", b)
        r = check(dict(DEMO, length="1/10"))
        self.assertEqual((r["short_weighted"], r["weighted"]), (0, 0))
        self.assertEqual(r["side_squared_lower_bound"], F(1, 100))
        self.assertNotIn("side_squared_lower_bound", check(dict(DEMO, length=19)))

    def test_band(self):
        a = compare_band(DEMO, "1/10", "1/2")
        self.assertTrue(a["comparison"])
        self.assertEqual(a["squares"], 1)
        self.assertEqual(a["change"], [
            dict(labels=(0, 0, 0), signed=-1), dict(labels=(1, 0, 0), signed=1)])
        b = compare_band(DEMO, "1/10", "3/2")
        self.assertEqual(b["squares"], 2)
        self.assertIn(dict(labels=(0, -1, -1), signed=1), b["change"])
        for low, high in [(0, 1), ("3/4", "1/2"), ("1/4", "8/5")]:
            with self.assertRaises(ValueError):
                compare_band(DEMO, low, high)

    def test_similarity(self):
        def move(p):
            return [4-3*p[1], 1+3*p[0]]
        shifted = dict(polygon=list(map(move, DEMO["polygon"])), observer=move(DEMO["observer"]),
                       length="3/2")
        r = check(shifted)
        self.assertEqual(r["groups"], check(DEMO)["groups"])
        self.assertEqual(r["clearance_squared"], F(144, 25))

    def test_flat_crossings(self):
        x, r = (0, 0), (4, 0)
        path = [(1, 2), (1, 0), (2, 0), (3, -1)]
        self.assertEqual(_crossings(path, x, r), 1)
        self.assertEqual(_crossings(path[::-1], x, r), -1)
        self.assertEqual(_crossings(path[:-1]+[(3, 3)], x, r), 0)
        self.assertEqual(_crossings([(6, 1), (5, -2)], x, r), 0)
        with self.assertRaisesRegex(Irregular, "observer"):
            _reading([], (2, 0), (), x, r)

    def test_irregular_and_invalid(self):
        square = [[0, 0], [4, 0], [4, 4], [0, 4]]
        r = check(dict(polygon=square, observer=[2, 2], length=3))
        self.assertFalse(r["regular"])
        self.assertIn("square", r["reason"])
        r = check(dict(polygon=[[0, 0], [4, 0], [0, 4]], observer=[1, 1], length=1))
        self.assertFalse(r["regular"])
        self.assertIn("vertex", r["reason"])
        for kw in [dict(polygon=square[::-1]), dict(observer=[15, 1]), dict(length=0), dict(length=True)]:
            with self.assertRaises(ValueError):
                check(dict(DEMO, **kw))
