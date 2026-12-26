"""Exact regressions for short arcs, folded areas and threshold patterns."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from chordphase import PAIRS, _contacts, _pair, _prefix, check


def contacts(points):
    return _contacts([tuple(map(F, p)) for p in points])


class ChordPhaseTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"chordphase.json").read_text())
        cls.out = check(cls.data)

    def test_folds(self):
        self.assertEqual((self.out["area"], self.out["period"], self.out["span"]), (42638, 28, 13))
        self.assertTrue(self.out["common_short_interval"])
        pairs = self.out["pairs"]
        self.assertEqual(pairs["PQ"]["signed_area"], 21021)
        self.assertEqual(pairs["PQ"]["hull_area"], 10972)
        self.assertEqual(pairs["PQ"]["contacts"], [F(1, 2)])
        self.assertEqual(pairs["RS"]["contacts"], [F(400, 799)])
        self.assertEqual(pairs["RS"]["signed_area"], F(-1051773, 50))
        self.assertEqual(self.out["opposite_gaps"], [F(723, 50), F(149, 100)])
        for key in ("PQ", "PR", "QS", "RS"):
            row = pairs[key]
            self.assertEqual(row["count"], 1)
            self.assertGreater(row["absolute_area"], row["hull_area"])
            self.assertLessEqual(row["absolute_area"], 2*row["hull_area"])

    def test_geometric_order_and_fit(self):
        self.assertEqual(self.out["clocks"], dict(P=0, Q=11, R=13, S=F(199, 100)))
        self.assertEqual(self.out["fit"]["relative_error_squared"], F(34, 5104017))
        self.assertFalse(self.out["fit"]["square"])
        self.assertEqual(self.out, check(dict(self.data, times=[28, 13, -17, "199/100"])))
        exact = check(dict(self.data, times=[0, 2, 11, 13]))
        self.assertTrue(exact["fit"]["square"])
        self.assertEqual(exact["fit"]["side_squared"], 16)
        self.assertEqual(exact["fit"]["max_error_squared"], 0)

    def test_thresholds(self):
        self.assertEqual(self.out["stars"], ["P", "S"])
        self.assertFalse(self.out["four_sides"])
        at_half = check(dict(self.data, threshold="1/2"))
        self.assertTrue(at_half["four_sides"])
        self.assertEqual(at_half["stars"], list("PQRS"))
        high = check(dict(self.data, threshold=11000))
        self.assertEqual(high["stars"], [])
        self.assertFalse(high["four_sides"])
        self.assertEqual([high["pairs"][k]["required_count"] for k in PAIRS],
                         [1, None, 1, None, 1, 1])

    def test_reversal_and_seam(self):
        path = self.data["polygon"]
        rev = check(dict(self.data, polygon=path[:1]+path[:0:-1],
                         times=[0, "-199/100", -11, -13]))
        for key in PAIRS:
            a, b = self.out["pairs"][key], rev["pairs"][key]
            self.assertNotEqual(a["forward"], b["forward"])
            self.assertEqual(a["signed_area"], b["signed_area"])
            self.assertEqual(a["contacts"], b["contacts"])
        moved = check(dict(self.data, polygon=path[5:]+path[:5], times=[-5, "-301/100", 6, 8]))
        self.assertEqual(moved["pairs"], self.out["pairs"])

    def test_half_lap_and_overlap(self):
        points = [[0, 0], [2, 0], [2, 2], [0, 2]]
        out = check(dict(polygon=points, times=[0, 1, 2, 3], threshold=1))
        self.assertFalse(out["common_short_interval"])
        for key in ("PQ", "QR", "RS", "SP"):
            row = out["pairs"][key]
            self.assertEqual(row["count"], "infinite")
            self.assertEqual(row["overlaps"], [(0, 1)])
            self.assertEqual(row["area_bound"], 0)
        poly = [tuple(map(F, p)) for p in points+points[:1]]
        forward = _pair(poly, _prefix(poly), F(0), F(2), F(1))
        backward = _pair(poly, _prefix(poly), F(2), F(0), F(1))
        self.assertEqual((forward["signed_area"], backward["signed_area"]), (2, -2))

    def test_vertex_touches_and_merged_overlaps(self):
        self.assertEqual(contacts([(0,0), (1,1), (2,0), (3,1), (4,0)]), ([F(1, 2)], []))
        self.assertEqual(contacts([(0,0), (1,1), (2,0), (3,-1), (4,0)]), ([F(1, 2)], []))
        self.assertEqual(contacts([(0,0), (1,1), (2,0), (3,0), (4,0), (5,-1), (6,0)]),
                         ([], [(F(1, 3), F(2, 3))]))

    def test_invalid_inputs(self):
        for times in ([0, 11, 13], [0, 11, 13, 28], [0, "1/0", 11, 13], [0, 1, 2, 13]):
            with self.subTest(times=times), self.assertRaises(ValueError):
                check(dict(self.data, times=times))
        for threshold in (0, -1, True):
            with self.assertRaises(ValueError):
                check(dict(self.data, threshold=threshold))
