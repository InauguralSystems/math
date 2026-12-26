"""Exact checks of the hull gauge, segment minimization and exchange paths."""
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import unittest

from directional import det, hull, sub
from endpoint import dot
from hullwidth import _polar, _supports, _weight, measure, replay


BEND = [(0, 0), (6, 0), (6, 1), (1, 1), (1, 2), (6, 2), (6, 3), (0, 3)]


def fits(boundary, u):
    """Independent primal test by intersecting translates of hull half-planes."""
    x, y = u
    corners = [(0, 0), u, (-y, x), (x-y, x+y)]
    rows = []
    for a, b in pairwise(boundary):
        r, s = sub(b, a)
        normal = s, -r
        rows.append((normal, min(dot(normal, sub(a, c)) for c in corners)))
    # A nonempty bounded feasible set has a vertex even in the tie case.
    for (v, c), (w, d) in combinations(rows, 2):
        if det(v, w):
            z = (F(w[1]*c-v[1]*d, det(v, w)), F(v[0]*d-w[0]*c, det(v, w)))
            if all(dot(n, z) <= h for n, h in rows):
                return True
    return False


class HullWidthTests(unittest.TestCase):
    def checked(self, points, expected):
        data = dict(polygon=points)
        report = measure(data)
        self.assertEqual(report["width"], expected)
        self.assertEqual(report["meets_square_criterion"], expected >= 1)
        witness = json.loads(json.dumps(report["path"]))
        self.assertEqual(replay(data, witness), expected)
        self.assertEqual(replay(data, witness[::-1]), expected)

    def test_polar_against_primal(self):
        for points in (BEND, [(0, 0), (3, 0), (0, 1)],
                       [(2, -3), (6, 1), (3, 4), (-1, 3), (-2, 0)]):
            boundary, polar = hull(points), _polar(points)
            for u in ((1, 0), (0, 1), (1, 1), (2, -1), (-3, -5), (7, 13)):
                g = max(dot(n, u) for n in polar)
                self.assertTrue(fits(boundary, [x/g for x in u]))
                self.assertFalse(fits(boundary, [x/(g-F(1, 10**30)) for x in u]))

    def test_interior_minimum(self):
        tri = [(0, 0), (1, 0), (0, 1)]
        # On x+y=1, x,y>=0 the gauge is 1+max(x,y).
        supports = list(_supports(_polar(tri), tri[1], tri[2]))
        self.assertEqual(_weight(tri[0], supports), F(3, 2))
        self.checked(tri, F(3, 2))
        self.checked([(0, 0), (3, 0), (0, 1)], F(13, 10))

    def test_exact_threshold_and_indentation(self):
        for w in (1, 2, 10**20):
            self.checked([(0, 0), (w, 0), (w, 1), (0, 1)], 1)
        self.checked(BEND, F(2, 3))
        for gap in (F(0), F(1, 10**40)):
            p = BEND[:3]+[(2-gap, 1), (2-gap, 2)]+BEND[5:]
            self.checked(p, 1-gap/3)

    def test_similarity_and_subdivision(self):
        p = []
        for a, b in pairwise(BEND+[BEND[0]]):
            p.extend([a, tuple(F(x+y, 2) for x, y in zip(a, b))])
        scale = F(1, 10**19)
        moved = [(2+scale*(3*x-4*y), -5+scale*(4*x+3*y)) for x, y in reversed(p)]
        self.checked(moved+[moved[0]], F(2, 3))

    def test_observer_widths(self):
        path = Path(__file__).resolve().parent.parent / "observer/curves.json"
        cases = json.loads(path.read_text())
        self.assertEqual(len(cases), 20)
        misses = set()
        for data in cases:
            with self.subTest(curve=data["id"]):
                result = measure(data)
                self.assertEqual(replay(data, result["path"]), result["width"])
                if not result["meets_square_criterion"]:
                    misses.add(data["id"])
        self.assertEqual(misses, {"koch-3-12", "hook", "inlet"})

    def test_invalid(self):
        for bad in ([(0, 0), (1, 1), (0, 1), (1, 0)], [(0, 0), (1, 1)], None):
            with self.assertRaises(ValueError):
                measure(dict(polygon=bad))
        for path in ([], [(0, 1), (1, 0)], [(0, 1), (0, 2)], [(0, 0), (0, 0)],
                     [(0, 1), (0, 4), (1, 0)], [(False, 1), (1, 0)],
                     [(0, 8), (8, 0)]):
            with self.subTest(path=path), self.assertRaises(ValueError):
                replay(dict(xy=BEND), path)


if __name__ == "__main__":
    unittest.main()
