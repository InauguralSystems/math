"""L198. Strict inequalities, order, wraparound, and interior witnesses."""
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
import unittest

from rootcuts import X
from strictpair import _pair, _samples, check


def _offset(polygon, clock, anchor):
    def at(t):
        t %= len(polygon)
        x, y = polygon[int(t)], polygon[(int(t)+1) % len(polygon)]
        return tuple((1-t%1)*a+(t%1)*b for a, b in zip(x, y))
    return tuple(a-b for a, b in zip(at(clock), at(anchor)))


class StrictPairTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).parent/"examples"/"strictpair.json"
        cls.data = json.loads(path.read_text())
        cls.rows = check(cls.data)["rows"]

    def test_four_outcomes(self):
        self.assertEqual([(bool(r["first"]), bool(r["last"])) for r in self.rows],
                         [(False, False), (True, False), (False, True), (True, True)])
        self.assertEqual([r["neither_end"] for r in self.rows], [True, False, False, False])
        self.assertEqual(self.rows[-1]["end"], F(37, 4))

    def test_reconstruct(self):
        for row in self.rows:
            for label, sign in [("first", 1), ("last", -1)]:
                hit = row[label]
                if not hit:
                    continue
                a, b = row["start"], row["end"]
                if sign < 0:
                    a, b = b, a
                s, t = hit["clocks"]
                self.assertTrue(sign*a < sign*s < sign*t < sign*b)
                (x, y), (u, v) = [_offset(self.data["polygon"], z, a) for z in (s, t)]
                self.assertEqual(hit["determinant"], x*v-y*u)
                self.assertEqual(hit["dot"], x*u+y*v)
                self.assertEqual(hit["squared_length_difference"], x*x+y*y-u*u-v*v)
                self.assertTrue(sign*(x*v-y*u) > 0 and x*u+y*v < 0 and x*x+y*y > u*u+v*v)

    def test_vertices_miss_the_pair(self):
        row = self.rows[2]
        self.assertIsNotNone(row["last"])
        for s, t in combinations([F(3), F(2), F(1), row["start"]], 2):
            (x, y), (u, v) = [_offset(self.data["polygon"], z, row["end"]) for z in (s, t)]
            self.assertFalse(x*v-y*u < 0 and x*u+y*v < 0 and x*x+y*y > u*u+v*v)

    def test_mirror_and_reverse(self):
        p = self.data["polygon"]
        arcs = [[str(-F(b)), str(-F(a))] for a, b in self.data["arcs"]]
        mirror = [[x, -y] for x, y in p[:1]+p[:0:-1]]
        for row, reflected in zip(self.rows, check(dict(polygon=mirror, arcs=arcs))["rows"]):
            for left, right in [("first", "last"), ("last", "first")]:
                self.assertEqual(bool(row[left]), bool(reflected[right]))

    def test_same_edge_order(self):
        edge = ((3, 1), (-2, 1))
        self.assertIsNotNone(_pair(*edge, *edge, 1, True))
        self.assertIsNone(_pair(*edge, *edge, -1, True))
        self.assertIsNotNone(_pair(*edge, *edge, -1, False))

    def test_strict_boundaries(self):
        # Respectively a right angle, opposite rays and a radius tie at 5.
        self.assertIsNone(_pair((1, 0), (2, 0), (0, 1), (0, 2), 1, False))
        self.assertIsNone(_pair((1, 0), (2, 0), (-1, 0), (-2, 0), 1, False))
        self.assertIsNone(_pair((4, 0), (5, 0), (-3, 4), (-6, 8), 1, False))
        tiny = F(1, 10**15)
        self.assertIsNotNone(_pair((4, 0), (5+tiny, 0), (-3, 4), (-6, 8), 1, False))

    def test_repeated_and_close_cuts(self):
        a = F(1, 3)
        b = a+F(1, 10**15)
        p = X*X-F(1, 2)
        xs = list(_samples([p, p*p, X*(X-1), (X-a)*(X-b), X-a, X-b]))
        self.assertEqual(len(xs), 4)
        self.assertTrue(0 < xs[0] < a < xs[1] < b < xs[2] < xs[3] < 1)
        self.assertTrue(p(xs[2]) < 0 < p(xs[3]))

    def test_invalid_input(self):
        for arcs in ([], [[1, 7]], [[0.5, 1]], [[1, 2, 3]]):
            with self.assertRaises(ValueError):
                check(dict(self.data, arcs=arcs))
        with self.assertRaises(ValueError):
            check(dict(self.data, polygon=self.data["polygon"][::-1]))


if __name__ == "__main__":
    unittest.main()
