"""Proof draft A127 / L150. Quarter-turn and pair parity on both sides."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from quartercut import _pairs, check
from itinerary import Irregular


DATA = json.loads((Path(__file__).parent/"examples"/"quartercut.json").read_text())


def _entries(r):
    return [(v["interior"]["triangles"], v["interior"]["pairs"],
             v["exterior"]["triangles"], v["exterior"]["pairs"]) for v in r["sectors"]]


class QuarterCutTests(unittest.TestCase):
    def test_five_directions(self):
        r = check(DATA, compare=True, details=True)
        self.assertTrue(r["regular"] and r["comparison"] and r["larger_square_forced"])
        self.assertEqual(_entries(r), [(3, 2, 3, 2), (2, 1, 2, 1), (1, 0, 5, 4),
                                       (2, 1, 1, 0), (2, 1, 1, 0)])
        self.assertEqual(r["catalog"], dict(larger=11, parity=1))
        for row in r["sectors"]:
            for side in ("interior", "exterior"):
                v = row[side]
                self.assertEqual((len(v["abc"]), len(v["bc"])), (v["triangles"], v["pairs"]))

    def test_pair_correction(self):
        r = check(dict(DATA, length=60), compare=True)
        self.assertTrue(r["comparison"])
        self.assertFalse(r["larger_square_forced"])
        self.assertEqual(_entries(r), [(3, 1, 4, 2), (2, 2, 3, 1), (2, 0, 6, 4),
                                       (2, 2, 2, 0), (3, 1, 2, 0)])
        self.assertEqual(r["catalog"], dict(larger=12, parity=0))

    def test_length_sweep(self):
        for s, n in [(10, 13), (160, 9), (185, 6), (200, 3), (220, 0), (900, 0)]:
            r = check(dict(DATA, length=s), compare=True)
            self.assertTrue(r["regular"] and r["comparison"])
            self.assertEqual(r["catalog"], dict(larger=n, parity=n % 2))

    def test_similarity(self):
        def turn(p):
            x, y = map(F, p)
            return [-y, x]

        def move(p):
            x, y = turn(p)
            return [4+x/7, 3+y/7]

        d = dict(polygon=list(map(move, DATA["polygon"])), length="90/7",
                 directions=list(map(turn, DATA["directions"])))
        self.assertEqual(_entries(check(d)), _entries(check(DATA)))

    def test_mixed_regularity(self):
        square = [[0, 0], [8, 0], [8, 8], [0, 8]]
        data = dict(DATA, polygon=square, directions=DATA["directions"][:2])
        self.assertFalse(check(dict(data, length=8))["regular"])
        r = check(dict(data, length=10), compare=True)
        self.assertFalse(r["regular"])
        self.assertEqual(r["larger_parity"], 0)
        self.assertIsNone(r["comparison"])
        self.assertEqual([v["regular"] for v in r["sectors"]], [True, False])
        poly = [tuple(map(F, v)) for v in square+square[:1]]
        with self.assertRaises(Irregular):
            list(_pairs(poly, (F(1), F(0))))

    def test_validation(self):
        for change in [dict(length=0), dict(directions=[]), dict(directions=[[1, 1]]),
                       dict(directions=[[0, False]]), dict(polygon=DATA["polygon"][::-1])]:
            with self.assertRaises(ValueError):
                check(dict(DATA, **change))


if __name__ == "__main__":
    unittest.main()
