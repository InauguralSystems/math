from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from collarablation import PAIRS, VARIANTS, fixture
from collarbarrier import _split, _tolerance, check
from collarphase import check as grid_check


class BarrierTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name("examples").joinpath("collarphase.json").read_text())

    def test_threshold_and_contacts(self):
        result = check(self.data, details=True)
        self.assertEqual(result["maximum_h"], F(33, 100))
        self.assertEqual(result["edges"], 4)
        self.assertTrue(all(len(e["residues"]) == 2 for e in result["arrangement"]))
        self.assertFalse(result["barrier"])
        self.assertTrue(check(dict(self.data, h="33/100"))["barrier"])
        self.assertFalse(check(dict(self.data, h="330001/1000000"))["barrier"])
        self.assertEqual(result["critical_path"][1], (F(1, 2), F(1, 2)))
        self.assertEqual(check(self.data, "1/4")["minimum_tolerance"], F(4, 25))
        self.assertFalse(check(dict(self.data, h=1))["barrier"])
        self.assertEqual(check(dict(self.data, f0=1)), check(self.data))
        for bad in ("-1/100", "51/100"):
            with self.assertRaises(ValueError):
                check(self.data, bad)

    def test_no_geometry(self):
        out = check(dict(self.data, band=[[2, 3], [2, 3]]))
        self.assertIsNone(out["minimum_tolerance"])
        self.assertIsNone(out["maximum_h"])
        self.assertFalse(out["unfiltered_barrier"])
        self.assertEqual(out["critical_path"], [])

    def test_singular(self):
        data = dict(polygon=[[0, 0], [3, 0], [3, 1], [1, 1], [2, 2], [0, 3]],
                    band=[["1/2", 1], [-1, "-1/2"]], f0=0, h="21/8")
        out = check(data)
        self.assertEqual(out["maximum_h"], F(21, 8))
        self.assertTrue(out["barrier"])
        self.assertEqual(grid_check(data)["decision"], "undecided")

    def test_partial_overlap_and_intersection(self):
        segs = [((0, 0, 0), (5, 0, 0)), ((1, 0, 1), (4, 0, 1)),
                ((2, -1, 0), (2, 1, 2))]
        segs = [(tuple(map(F, p)), tuple(map(F, q))) for p, q in segs]
        parts = _split(segs, (0, 0, 0), F(7))
        self.assertEqual(len(parts), 6)
        self.assertEqual(parts[(1, 0), (2, 0)], {0, 1})
        self.assertEqual(parts[(2, 0), (4, 0)], {0, 1})
        self.assertEqual(parts[(4, 0), (5, 0)], {0})

    def test_periods_and_switches(self):
        # Centers are 0 and 4. Switching at 2 halves the worst error.
        self.assertEqual(_tolerance({0, 6}, F(4), F(10), F(0)), 2)
        self.assertEqual(_tolerance({0, 6}, F(-10000000), F(10), F(0)), 3)
        self.assertEqual(_tolerance({5}, F(0), F(10), F(5)), 0)
        self.assertEqual(_tolerance({5}, F(-2), F(10), F(5)), 2)
        self.assertEqual(_tolerance({0}, F(10), F(10), F(2)), 3)

    def test_controls_after_registration(self):
        # Separate analysis. The registered labels still use only the
        # original diagonal witness, even when another barrier exists.
        for (a, b), variant in product(PAIRS, VARIANTS):
            data, _, area = fixture(a, b, variant, 16, 16)
            result = check(data)
            self.assertTrue(result["unfiltered_barrier"])
            if variant == "base" and (a, b) in {(8, 7), (9, 6)}:
                self.assertLess(result["maximum_h"], area/16)
            else:
                self.assertGreater(result["maximum_h"], area/8)
            if variant == "early":
                self.assertTrue(check(dict(data, f0="5/8"))["barrier"])


if __name__ == "__main__":
    unittest.main()
