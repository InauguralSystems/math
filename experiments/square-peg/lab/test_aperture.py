"""Proof draft A109. Exact tests of gap sizes, disk coverage and orientation."""
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import random
import unittest

import aperture
import outside
from endpoint import dot, sub


EXAMPLES = Path(__file__).parent / "examples"
DEMO = json.loads((EXAMPLES/"aperture.json").read_text())["polygon"]


class ApertureTests(unittest.TestCase):
    def test_one_orientation(self):
        out = aperture.check(dict(polygon=DEMO))
        self.assertEqual(out["diameter_squared"], 11600)
        self.assertEqual(out["candidates"], [[8, 29]])
        gap, = out["gaps"]
        self.assertEqual(gap["diameter_squared"], 9650)
        self.assertIsNone(gap["uncovered_time"])
        self.assertEqual(gap["signs"], [-1])
        self.assertEqual(gap["turns"][1]["tests"][3], dict(vertex=3, triple=[12, 15, 24]))

    def test_reflection_and_clock(self):
        shifted = [[F(x, 9)-3, F(y, 9)+1] for x, y in DEMO[14:]+DEMO[:14]]
        out = aperture.check(dict(xy=shifted+[shifted[0]]))
        self.assertEqual(out["candidates"], [[24, 15]])
        self.assertEqual(out["gaps"][0]["signs"], [-1])
        mirrored = [[-x, y] for x, y in reversed(DEMO)]
        gap, = aperture.check(dict(xy=mirrored))["gaps"]
        self.assertEqual(gap["signs"], [1])

    def test_coverage_without_turns(self):
        # Increase clearance between the two outer octagons.
        p = [list(v) for v in DEMO]
        for first, last, factor in [(10, 17, F(7, 8)), (20, 27, F(7, 8))]:
            for j in range(first, last+1):
                p[j] = [factor*x for x in p[j]]
            for j in (first-1, last+1):
                p[j][1] *= factor
        gap, = aperture.check(dict(xy=p))["gaps"]
        self.assertTrue(gap["large"])
        self.assertIsNone(gap["uncovered_time"])
        self.assertFalse(gap["signs"])

    def test_vertex_and_edge_misses(self):
        for name, time in [("onegap", F(0)), ("outside", F(4, 5))]:
            data = json.loads((EXAMPLES/(name+".json")).read_text())
            gap, = aperture.check(data)["gaps"]
            self.assertEqual(gap["uncovered_time"], time)
            a, b = gap["arc"]
            poly = data["polygon"]
            v = [x+(time-int(time))*(y-x) for x, y in zip(poly[int(time)], poly[int(time)+1])]
            self.assertTrue(all(dot(sub(x, v), sub(y, v)) >= 0
                                for x, y in combinations(poly[a:b+1], 2)))

    def test_threshold(self):
        for scale in (1, 10**30):
            self.assertTrue(aperture._large(scale*10**12, scale*2163638229962))
            self.assertFalse(aperture._large(scale*10**12, scale*2163638229963))
        self.assertTrue(aperture._large(1, 2))
        self.assertFalse(aperture._large(4, 9))

    def test_envelope(self):
        rng = random.Random(132)
        for _ in range(50):
            lines = [(rng.randrange(-7, 8), rng.randrange(-8, 9)) for _ in range(12)]
            def low(x):
                return min(a*x+b for a, b in lines)
            knots = [F(0), *aperture._breaks(lines), F(1)]
            for x, y in pairwise(knots):
                self.assertLess(x, y)
                self.assertEqual(2*low((x+y)/2), low(x)+low(y))

    def test_signed_comparison(self):
        first, second = outside._controls()
        for case, x in [(first, 0), (second, 1)]:
            r = case["signed"]
            self.assertEqual((r["X"], r["Z"], r["W"]), (x, 0, 1))
            self.assertEqual(r["S"], r["W"]-r["X"]+r["Z"])
            self.assertEqual(r["D"], -r["J"]-r["X"]-r["Z"])
        data = json.loads((EXAMPLES/"outside.json").read_text())
        r = outside.check(data)["signed"]
        self.assertEqual((r["X"], r["Z"], r["W"]), (-1, 0, 0))

    def test_input(self):
        tri = [[0, 0], [1, 0], [0, 1]]
        self.assertFalse(aperture.check(dict(xy=tri))["gaps"])
        for poly in (tri[::-1], [[0, 0], [3, 3], [0, 3], [3, 0]]):
            with self.assertRaises(ValueError):
                aperture.check(dict(xy=poly))
