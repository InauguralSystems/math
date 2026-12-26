"""Proof draft A162. The two oriented faces of the clock triangle."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from basecut import check
from itinerary import Irregular


class BaseCutTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"basecut.json").read_text())
        cls.rows = check(cls.data, True)["rows"]

    def test_signed_faces(self):
        self.assertEqual([(r["first"], r["last"]) for r in self.rows],
                         [(1, 1), (-1, 1), (-1, 2), (1, 0), (2, -2), (0, 0)])
        for r in self.rows:
            self.assertEqual(sum(r["square_signs"]), r["first"]+r["last"])
            for label in ("first", "last"):
                self.assertEqual(sum(h["sign"] for h in r[label+"_hits"]), r[label])

    def test_cancellation_on_one_face(self):
        row = self.rows[-1]
        self.assertEqual(row["hits"], [0, 2])
        self.assertEqual(sorted(h["sign"] for h in row["last_hits"]), [-1, 1])

    def test_same_edge_across_seam(self):
        row = self.rows[1]
        self.assertEqual(row["hits"], [3, 3])
        self.assertEqual(len(row["square_signs"]), 6)
        self.assertEqual(row["square_degree"], 0)

    def test_relabel(self):
        p = self.data["polygon"]
        arcs = [[str(F(a)-2), str(F(b)-2)] for a, b in self.data["arcs"]]
        rows = check(dict(self.data, polygon=p[2:]+p[:2], arcs=arcs))["rows"]
        for r, s in zip(rows, self.rows):
            for key in ("first", "last", "hits", "square_degree"):
                self.assertEqual(r[key], s[key])

    def test_exclusions(self):
        for arc in [["1/2", "13/2"], [1, "1/2"], ["3/2"]]:
            with self.assertRaises(ValueError):
                check(dict(self.data, arcs=[arc]))
        with self.assertRaisesRegex(ValueError, "counterclockwise"):
            check(dict(self.data, polygon=self.data["polygon"][::-1]))

    def test_square_cut(self):
        from fourgood import _corrections
        p = [tuple(map(F, z)) for z in self.data["polygon"]]
        x = _corrections(self.data, p+p[:1])[0]["times"][0]
        with self.assertRaisesRegex(Irregular, "square on a cut"):
            check(dict(self.data, arcs=[[str(x), "1/2"]]))


if __name__ == "__main__":
    unittest.main()
