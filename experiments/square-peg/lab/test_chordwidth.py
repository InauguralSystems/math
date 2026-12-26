"""Checks for the ordered-pair graph of L287."""
from fractions import Fraction as F
import unittest

from chordwidth import _dist2, measure


BEND = [(0, 0), (6, 0), (6, 1), (1, 1), (1, 2), (6, 2), (6, 3), (0, 3)]


class WidthTests(unittest.TestCase):
    def test_segment_minimum(self):
        self.assertEqual(_dist2((0, 0), (3, 0), (0, 1)), F(9, 10))
        self.assertEqual(_dist2((-2, 0), (0, 1), (2, 1)), 5)
        self.assertEqual(_dist2((3, -1), (0, 1), (2, 1)), 5)

    def test_right_triangle(self):
        result = measure({"polygon": [[0, 0], [3, 0], [0, 1]]})
        self.assertEqual(result["width_squared"], F(9, 10))
        self.assertFalse(result["meets_square_criterion"])
        nearly_equilateral = measure({"xy": [(0, 0), (2, 0), (1, "7/4")]})
        self.assertTrue(nearly_equilateral["meets_square_criterion"])
        self.assertEqual(result["area_over_diameter_squared"], F(9, 40))

    def test_rectangle_with_ties(self):
        for w in (1, 2, 10):
            result = measure({"xy": [(0, 0), (w, 0), (w, 1), (0, 1)]})
            self.assertEqual(result["width_squared"], 1)
            self.assertEqual(result["diameter_squared"], w*w+1)
            self.assertEqual(result["meets_square_criterion"], w == 1)

    def test_witness_inside_range(self):
        result = measure({"polygon": BEND})
        self.assertEqual(result["width_squared"], 2)
        self.assertEqual(result["area_over_diameter_squared"], F(169, 45))
        path = result["path"]
        self.assertEqual(path[0], path[-1][::-1])
        weights = []
        for (i, j), (k, l) in zip(path, path[1:]):
            if j == l:
                i, j, k, l = j, i, l, k
            self.assertEqual(i, k)
            self.assertIn((j-l) % len(BEND), (1, len(BEND)-1))
            weights.append(_dist2(BEND[i], BEND[j], BEND[l]))
        self.assertEqual(min(weights), 2)

    def test_subdivide_rescale_reverse(self):
        refined = []
        for a, b in zip(BEND, BEND[1:]+BEND[:1]):
            refined.extend([a, tuple(F(x+y, 2) for x, y in zip(a, b))])
        scale = F(1, 10**17)
        path = [(3+scale*y, scale*x) for x, y in reversed(refined)]
        self.assertEqual(measure({"polygon": path+[path[0]]})["width_squared"],
                         2*scale**2)

    def test_crossings_rejected(self):
        with self.assertRaises(ValueError):
            measure({"polygon": [[0, 0], [1, 1], [1, 0], [0, 1]]})


if __name__ == "__main__":
    unittest.main()
