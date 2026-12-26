"""Proof draft A134. Fixed vertices, pocket labels and signed square counts."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from itinerary import Irregular, _at
from pocket import _corners, check
from endpoint import sub


class PocketTest(unittest.TestCase):
    def setUp(self):
        example = Path(__file__).parent/"examples"/"pocket.json"
        self.data = json.loads(example.read_text())
        self.poly = [tuple(map(F, p)) for p in self.data["polygon"]]
        self.poly.append(self.poly[0])

    def test_three_agree_despite_cancellation(self):
        result = check(self.data, True)
        left, right = result["endpoints"]
        self.assertEqual(left["counts"][0]["degrees"], [0, 0, 0])
        self.assertEqual(sorted(row["sign"] for row in left["details"]), [-1, 1])
        self.assertEqual(right["counts"], [dict(gap=(4, 1), pair=(0, -1), degrees=[1]*3)])
        self.assertEqual(result["common_gaps"], [(4, 1)])

    def test_direct_square_comparison(self):
        result = check(self.data, True)
        self.assertEqual([r["sign"] for r in result["squares"]], [-1, 1, 1])
        self.assertEqual(result["comparison"], [dict(gap=(4, 1), pair=(0, -1), change=1, direct=1)])
        for row in result["squares"]:
            v, s, q, r = [_at(self.poly, t) for t in row["times"]]
            self.assertEqual((s, q, r), _corners(v, sub(r, v)))

    def test_both_clipping_points(self):
        data = dict(self.data, clock=self.data["end"])
        del data["end"]
        result = check(data, True)
        row, = [r for r in result["details"] if r["vertex"] == "r"]
        (a, t), (b, u) = row["line"]
        self.assertEqual(a, F(3230260227, 3413913497))
        self.assertEqual(b, F(9589825856, 9533877681))
        self.assertTrue(4 < t < 6 and 0 < u < 1)
        v = _at(self.poly, result["clock"])
        s = _at(self.poly, row["times"][0])
        x, y = sub(s, v)
        for f, clock in row["line"]:
            self.assertEqual(sub(_at(self.poly, clock), v), (-f*y, f*x))

    def test_split_interval(self):
        first = check(dict(self.data, end="72/25"))
        last = check(dict(self.data, clock="72/25"))
        self.assertEqual(first["comparison"][0]["change"], -1)
        self.assertEqual(last["comparison"][0]["change"], 2)

    def test_rotated_scaled_and_translated(self):
        polygon = [[str(1-y/7), str(3+x/7)] for x, y in self.poly[:-1]]
        actual = check(dict(self.data, polygon=polygon), True)
        expect = check(self.data, True)
        for a, b in zip(actual["squares"], expect["squares"], strict=True):
            self.assertEqual(F(a.pop("side_squared"))*49, F(b.pop("side_squared")))
        self.assertEqual(actual, expect)

    def test_square_at_end_refused(self):
        with self.assertRaisesRegex(Irregular, "inscribed square"):
            check(dict(self.data, end="8068601426/2811316045"))

    def test_no_eligible_gap(self):
        data = dict(self.data, clock="1/2", end="5/2")
        self.assertEqual(check(data)["common_gaps"], [])

    def test_requires_regular_input(self):
        for changes in (dict(clock=-1), dict(clock=True), dict(clock="3"),
                        dict(polygon=self.data["polygon"][::-1]), dict(end="2")):
            with self.assertRaises(ValueError):
                check(dict(self.data, **changes))


if __name__ == "__main__":
    unittest.main()
