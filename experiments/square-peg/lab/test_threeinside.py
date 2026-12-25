"""Proof draft A96 / L119. Strict three-corner motion on polygon arcs."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import unittest

from threeinside import check, verify, _solve, _graph, _route


EXAMPLE = json.loads((Path(__file__).parent / "examples/threeinside.json").read_text())
OCTAGON = [[0, 0], [7, 0], [10, 3], [10, 7], [7, 10], [0, 10], [-3, 7], [-3, 3]]


class ThreeInsideTest(unittest.TestCase):
    def test_wrapping_path_with_reversals(self):
        result = check(EXAMPLE)
        self.assertEqual(result["status"], "Proof draft")
        self.assertTrue(result["crossing"])
        self.assertEqual(result["arc_vertices"], [6, 7, 0, 1, 2])
        self.assertEqual(result["clearance_squared"], F(1, 80))
        points = EXAMPLE["polygon"]
        arc = [points[i] for i in result["arc_vertices"]]
        ring = points+points[:1]
        sample = result["sample"]
        self.assertTrue(verify(ring, arc, sample))
        self.assertTrue(any(a[0] > b[0] for a, b in pairwise(sample)))
        self.assertFalse(verify(ring, arc, sample[:-1]))
        self.assertFalse(verify(ring, arc, [sample[0], sample[-1]]))
        self.assertFalse(verify(ring, arc, [sample[0], [0, 0, 0], *sample[1:]]))

    def test_disconnected(self):
        r = check(dict(EXAMPLE, arc=[2, 6]))
        self.assertEqual(r["missing_vertices"], [])
        self.assertFalse(r["crossing"])
        self.assertGreater(r["reachable_cells"], 0)
        self.assertLess(r["reachable_cells"], r["feasible_cells"])
        self.assertNotIn("sample", r)

    def test_clockwise_indices_and_scale(self):
        p = [[F(x, 3), F(y, 3)] for x, y in reversed(EXAMPLE["polygon"])]
        r = check(dict(xy=p+p[:1], arc=[1, 5]))
        self.assertTrue(r["crossing"])
        self.assertEqual(r["orientation"], "cw")
        self.assertEqual(r["arc_vertices"], [1, 0, 7, 6, 5])
        self.assertEqual(r["clearance_squared"], F(1, 720))

    def test_full_lap_and_strict_corners(self):
        r = check(dict(polygon=OCTAGON, arc=[2, 2]))
        self.assertTrue(r["crossing"])
        self.assertEqual(r["sample"][-1][0], 8)
        square = [[0, 0], [4, 0], [4, 4], [0, 4]]
        r = check(dict(polygon=square, arc=[1, 2]))
        self.assertFalse(r["crossing"])
        self.assertEqual(r["missing_vertices"], [1, 2])

    def test_seams_and_opposite_edge(self):
        # A square can straddle the indentation since the test concerns vertices.
        p = [[0, 0], [5, 0], [5, 8], [4, 8], [4, 1], [1, 1], [1, 8], [0, 8]]
        r = check(dict(polygon=p, arc=[4, 5]))
        self.assertTrue(r["crossing"])
        self.assertEqual(r["clearance_squared"], F(1, 16))
        self.assertFalse(check(dict(polygon=p, arc=[3, 6]))["crossing"])

    def test_mixed_incidences(self):
        cells = [((0, 0), (0, 1)), ((0, 0), (1, 0), (0, 1))]
        nodes = [(0, 0, 0, 0), (1, 1, 1, 1), (2, 1, 0, 1)]
        g = _graph(nodes, cells, 2)
        self.assertEqual(_route(g, 2)[0], nodes)

    def test_elimination(self):
        # Two dependent equalities leave a one-dimensional open interval.
        rows = [(True, (-1, 1, 0, 0)), (True, (2, -2, 0, 0)),
                (True, (0, 1, 1, -1)), (False, (1, 0, 0, 0)), (False, (0, 0, 1, 0))]
        self.assertEqual(_solve(rows), (F(1, 2),)*3)
        self.assertIsNone(_solve(rows+[(True, (0, 0, 1, 0))]))
        self.assertIsNone(_solve(rows+[(True, (-1, 1, 0, 2))]))
        self.assertIsNone(_solve([(False, (2, -1, 0, 0)), (False, (-2, 1, 0, 0))]))

    def test_invalid(self):
        for data in [{}, dict(polygon=OCTAGON), dict(EXAMPLE, arc=[5]),
                     dict(EXAMPLE, arc=[0, 8]), dict(EXAMPLE, arc=[True, 2]),
                     dict(polygon=[[0, 0], [3, 3], [0, 3], [3, 0]], arc=[0, 1])]:
            with self.assertRaises(ValueError):
                check(data)


if __name__ == "__main__":
    unittest.main()
