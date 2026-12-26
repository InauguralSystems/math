"""Proof draft A150. Rational observer degrees and exact square transitions."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from axisread import _chart, _squares, check
from endpoint import dot
from itinerary import Irregular, _at


class AxisReadTest(unittest.TestCase):
    def setUp(self):
        self.examples = Path(__file__).parent/"examples"
        self.data = json.loads((self.examples/"axisread.json").read_text())

    def test_degrees(self):
        out = check(self.data, True)
        self.assertEqual((out["pieces"], out["selected_squares"]), (4, 4))
        self.assertEqual([r["degrees"][0]["direct"] for r in out["readings"]],
                         [1, 0, -1, 0, 0, 0, 1])
        for row in out["readings"]:
            d, = row["degrees"]
            self.assertEqual(d["direct"], d["predicted"])
            self.assertEqual(d["pair"], (0, -1))
            self.assertEqual(sum(t["weight"] for t in row["terms"]), d["direct"])

    def test_arbitrarily_close_to_transitions(self):
        poly, end = _chart(self.data)
        shifts, signs = [], []
        for sq in _squares(poly, end):
            v = sq["vector"]
            r = _at(poly, sq["clocks"][3])
            x = (dot(v, r)+dot(v, v)/2)/v[0]
            if 0 < x < 1:
                for dx in (-F(1, 10**50), F(1, 10**50)):
                    shifts.append([str(x+dx), 0, "1/2"])
                signs.append(sq["sign"])
                with self.assertRaises(Irregular):
                    check(dict(self.data, observers=[[str(x), 0, "1/2"]]))
        self.assertEqual(len(signs), 3)
        out = check(dict(self.data, observers=shifts))
        values = [r["degrees"][0]["direct"] for r in out["readings"]]
        self.assertEqual([a-b for a, b in zip(values[::2], values[1::2])], signs)

    def test_whole_grid(self):
        grid = [[str(F(x, 20)), 0, str(F(b, 10))] for x in range(-20, 20) for b in range(10)]
        readings = check(dict(self.data, observers=grid))["readings"]
        self.assertEqual({r["degrees"][0]["direct"] for r in readings}, {-1, 0, 1})

    def test_correction_for_another_lift(self):
        other = json.loads((self.examples/"lidjump.json").read_text())
        out = check(dict(other, observers=self.data["observers"]))
        for row in out["readings"]:
            d, = row["degrees"]
            self.assertEqual((d["endpoint_A"], d["direct"]), (-1, 0))

    def test_similarity_and_reindexing(self):
        pts = self.data["polygon"]
        other = dict(self.data, polygon=[[3*x-4*y+1, 4*x+3*y-2] for x, y in pts[4:]+pts[:4]],
                     gap=[0, 3])
        self.assertEqual(check(self.data, True)["readings"], check(other, True)["readings"])

    def test_reject_invalid(self):
        for row in (None, [], [1, 0, 0], [2, 0, 0], [1, 1, 0], [0, -1, 1],
                    [0, -1, "-1/3"], [0, -1, False], [0, -1, "1/0"]):
            with self.assertRaises(ValueError):
                check(dict(self.data, observers=[row]))


if __name__ == "__main__":
    unittest.main()
