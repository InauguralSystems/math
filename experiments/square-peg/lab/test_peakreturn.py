from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from peakreturn import check, _gap


class PeakReturnTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name("examples").joinpath(
            "peakreturn.json").read_text())

    def test_extrema_and_tubes(self):
        report = check(self.data)
        self.assertEqual(report["product_squared"], [16, 144])
        self.assertEqual(report["boundary_squared"], [37, 104])
        self.assertEqual(report["certified"], ["minimum", "maximum"])
        self.assertEqual(check(dict(self.data, epsilon="1/2"))["certified"], ["minimum"])
        self.assertEqual(check(dict(self.data, epsilon=1))["status"], "inconclusive")

    def test_strict_comparison(self):
        self.assertFalse(_gap(16, 9, F(1, 4)))
        self.assertTrue(_gap(16, 9, F(1, 4) - F(1, 10**40)))
        self.assertFalse(_gap(16, 9, F(1, 4) + F(1, 10**40)))
        self.assertFalse(_gap(16, 9, F(10)))
        self.assertFalse(_gap(16, 16, F(0)))

    def test_reindex_and_reverse(self):
        p = self.data["polygon"]
        self.assertEqual(check(self.data), check(dict(
            self.data, polygon=p[2:]+p[:3], arcs=[[2, 5], [6, 1]])))
        self.assertEqual(check(self.data), check(dict(self.data, polygon=p[::-1])))

    def test_edge_interior_and_scale(self):
        # The nearest foot on the last arc is (3, 3/2), between its vertices.
        p = [[0, 0], [1, "3/2"], [0, 3], [3, 3], [3, 0]]
        report = check(dict(xy=p, arcs=[[0, 2], [3, 4]]))
        self.assertEqual(report["product_squared"], [4, 18])
        # On the boundary, (3, 0) projects 12/13 of the way along the first edge.
        self.assertEqual(report["boundary_squared"], [F(81, 13), 18])
        self.assertEqual(report["certified"], ["minimum"])

    def test_flat_extrema(self):
        report = check(dict(polygon=[[0, 0], [0, 1], [1, 1], [1, 0]],
                            arcs=[[0, 1], [2, 3]]))
        self.assertEqual(report["product_squared"], report["boundary_squared"])
        self.assertEqual(report["status"], "inconclusive")

    def test_invalid_inputs(self):
        for arcs in (None, [], [[0, 0], [1, 3]], [[0, 1], [1, 3]],
                     [[0, 3], [7, 2]], [[0, 3], [4, 8]], [[False, 3], [4, 7]]):
            with self.subTest(arcs=arcs), self.assertRaises(ValueError):
                check(dict(self.data, arcs=arcs))
        for patch in (dict(epsilon="-1/4"), dict(epsilon=True),
                      dict(polygon=[[0, 0], [1, 1], [0, 1], [1, 0]], arcs=[[0, 1], [2, 3]])):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                check(dict(self.data, **patch))


if __name__ == "__main__":
    unittest.main()
