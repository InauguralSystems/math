from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import unittest

from collarphase import _phase_range, check
from endpoint import cross


class CollarPhaseTests(unittest.TestCase):
    def setUp(self):
        example = Path(__file__).with_name("examples") / "collarphase.json"
        self.data = json.loads(example.read_text())

    def test_filtered_crosscut(self):
        result = check(self.data, details=True)
        self.assertEqual(result["decision"], "clear")
        self.assertFalse(result["unfiltered_route"])
        self.assertEqual((result["raw_marked"], result["marked"]), (40, 23))
        self.assertEqual(result["path_gap_bound"], F(337, 900))
        for i, j in result["route"]:
            gap = result["max_gap_by_row"][j][i]
            self.assertTrue(gap is None or gap < result["h"])
        path = result["path"]
        x0 = y0 = F(1, 10)
        self.assertEqual((path[0][0], path[-1][0]), (x0, 1-x0))

        def anchor(p):
            x, y = p
            return x0*(y-y0)/2-y*(x-x0)/2

        integral = anchor(path[0])
        errors = []
        for a, b in pairwise(path):
            self.assertTrue(a[0] == b[0] or a[1] == b[1])
            integral += cross(a, b)/2
            errors.append(abs(integral-anchor(b)))
        self.assertEqual(max(errors), F(22, 375))
        self.assertEqual(result["max_prefix_discrepancy"], max(errors))

    def test_translation_and_period(self):
        # Translation by (2,-1) adds d((2y+x)/2) to lambda.
        moved = dict(self.data, polygon=[[2, -1], [3, -1], [3, 0], [2, 0]],
                     band=[["21/10", "29/10"], ["-9/10", "-1/10"]], f0="23/20")
        first, second = check(self.data, True), check(moved, True)
        self.assertEqual(first["max_gap_by_row"], second["max_gap_by_row"])
        self.assertEqual([(x+2, y-1) for x, y in first["path"]], second["path"])
        self.assertEqual(first["max_prefix_discrepancy"], second["max_prefix_discrepancy"])

    def test_threshold_equality_and_undecided(self):
        result = check(dict(self.data, grid=[1, 1], h="1/2"), True)
        self.assertEqual(result["max_gap_by_row"], [[F(1, 2)]])
        self.assertEqual(result["decision"], "undecided")
        self.assertNotIn("path", result)

    def test_closed_grid_contacts_and_singular_slice(self):
        # Bottom, rising diagonal and left edge give a rank-one system.
        # W=(t,-t) hits both neighbors of each grid vertex.
        result = check(dict(polygon=[[0, 0], [3, 0], [3, 1], [1, 1], [2, 2], [0, 3]],
                            band=[["1/2", 1], [-1, "-1/2"]], grid=[3, 3], f0=0, h="11/4"), True)
        self.assertEqual(result["singular_cell_hits"], 7)
        self.assertEqual((result["raw_marked"], result["marked"]), (7, 1))
        self.assertEqual(result["max_gap_by_row"][0][2], F(11, 4))

    def test_edge_critical_value(self):
        z, u = F(0), F(1)
        # Phase xy/2 on the segment y=1-x peaks strictly between its ends.
        self.assertEqual(_phase_range([(z, u, z), (u, z, z)], (z, z, z)), (z, F(1, 8)))

    def test_no_completions(self):
        result = check(dict(self.data, band=[[3, 5], [2, 3]], grid=[1, 1]))
        self.assertTrue(result["unfiltered_route"])
        self.assertEqual(result["path"], [(3, F(5, 2)), (5, F(5, 2))])
        self.assertEqual(result["max_prefix_discrepancy"], 0)

    def test_invalid_inputs(self):
        for change in (dict(h=0), dict(grid=[2, False]), dict(band=[[2, 1], [0, 1]]),
                       dict(band=[[0, 1], [1, 2]]), dict(band=[[-1, 2], [-1, 2]]),
                       dict(polygon=self.data["polygon"][::-1])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(dict(self.data, **change))


if __name__ == "__main__":
    unittest.main()
