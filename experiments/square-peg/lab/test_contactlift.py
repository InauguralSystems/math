"""Proof draft A155. Signed comparisons with separate angular lifts."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from contactlift import _after, _turn, check
from itinerary import Irregular


class ArcIndexTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"contactlift.json").read_text())
        out = check(cls.data, True)
        cls.table = {(tuple(row["observer"]), tuple(row["ray"]), hit["turn"]): hit
                     for row in out["readings"] for hit in row["degrees"]}

    def test_nonprincipal_readings(self):
        for eye, expected in [((346, 88), 1), ((355, 132), -1)]:
            turn = self.table[eye, (9, -1), -1]
            self.assertEqual((turn["direct"], turn["contacts"]), (expected, 3))
            self.assertEqual(self.table[eye, (9, -1), 0]["contacts"], 0)

    def test_observer_and_shift(self):
        for eye, base, cut in [((296, 478), -1, 0), ((413, 535), 2, 0), ((346, 88), 1, 1)]:
            self.assertEqual(self.table[eye, (-1, 0), 0]["direct"], base)
            self.assertEqual(self.table[eye, (-1, -1), 0]["direct"], cut)
        for row in self.table.values():
            self.assertEqual(sum(h["sign"] for h in row["hits"]), row["predicted"])

    def test_return_to_same_edge(self):
        row = self.table[(296, 478), (1, 1), 0]
        self.assertEqual(row["contacts"], 22)
        self.assertEqual(sum(h["edges"][0] == h["edges"][-1] for h in row["hits"]), 6)

    def test_lift_at_initial_ray(self):
        pts = [(2, 1), (-1, 2), (-2, -1), (1, -2)]
        seq = pts*3+pts[:1]
        sign = lambda x: (x > 0)-(x < 0)
        self.assertEqual(_turn(seq, sign), 3)
        self.assertEqual(_turn(seq[::-1], sign), -3)
        self.assertEqual(_turn(seq[::-1][:2], sign), -1)
        self.assertEqual(_turn([pts[0], pts[3], pts[0], pts[1]], sign), 0)
        self.assertTrue(_after((-1, 0), (-1, -F(1, 10**38))))
        self.assertFalse(_after((-1, 0), (-1, F(1, 10**38))))
        with self.assertRaises(Irregular):
            _after((-1, -1), (-2, -2))

    def test_forbidden_inputs(self):
        for r in ([], [[0, 0]], [[1, 0]]):
            with self.assertRaises(ValueError):
                check(dict(self.data, rays=r))
        with self.assertRaises(ValueError):
            check(dict(self.data, observers=[[0, 0]]))


if __name__ == "__main__":
    unittest.main()
