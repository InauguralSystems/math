"""Proof draft A142. Two pocket labels, two lines and two gap ends."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from legcross import _crossings, check


class LegCrossTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"legcross.json").read_text())

    def test_opposite_leg(self):
        result = check(self.data, True)
        self.assertEqual(result["pair"], (-1, 0))
        self.assertEqual(result["defect_at_S"], 0)
        main = result["readings"]["S on VR"]
        self.assertFalse(main["crossings"])
        self.assertIsNone(main["inside_at"])
        other = result["readings"]["S on QR"]
        self.assertEqual((other["near"], other["far"]), (-1, 1))
        self.assertEqual(other["inside_at"], F(1, 4))
        self.assertEqual([z["interval"][0] for z in other["crossings"]], [F(1, 2), F(8, 5)])

    def test_supported_leg(self):
        data = dict(polygon=[[0, 0], [2, 1], [1, 3], [-1, 1], [-2, 1], [-3, 4],
                             [3, 5], [4, 0], [6, 1], [5, 6], [-5, 6], [-5, 1]],
                    gap=[0, 7], clocks=[1, 2], pivot="A")
        result = check(data, True)
        self.assertEqual(result["pair"], (0, 0))
        for key in ("S on VR", "Q on VR"):
            row = result["readings"][key]
            self.assertEqual((row["near"], row["far"]), (1, -1))
            self.assertEqual([z["interval"][0] for z in row["crossings"]], [F(2, 3), F(27, 13)])
        self.assertIsNone(result["readings"]["S on QR"]["inside_at"])

    def test_other_endpoint(self):
        data = dict(polygon=[[-1, 0], [-14, 7], [-10, 11], [-13, 17], [-1, 12],
                             [6, 5], [12, 8], [13, 7], [2, 1], [1, 0],
                             [25, 1], [22, 21], [-22, 21], [-25, 1]],
                    gap=[0, 9], clocks=["84/11", "50/11"], pivot="B")
        result = check(data, True)
        self.assertEqual(result["R"], (F(-24, 11), 5))
        self.assertEqual(result["defect_at_S"], 1)
        self.assertEqual(len(result["readings"]), 2)
        for row in result["readings"].values():
            self.assertEqual((row["near"], row["far"]), (0, 1))

    def test_overlap_and_touch(self):
        path = [(0, -1), (1, 0), (2, 0), (3, 1), (5, 0), (6, 1)]
        path = [tuple(map(F, z)) for z in path]
        hits = list(_crossings(path, (0, 0), (4, 0)))
        self.assertEqual(hits, [
            dict(part="near", interval=(F(1, 4), F(1, 2)), sign=1),
            dict(part="far", interval=(F(5, 4), F(5, 4)), sign=0)])

    def test_wrapped_gap(self):
        p = self.data["polygon"]
        wrapped = dict(self.data, polygon=p[7:]+p[:7], gap=[7, 2])
        self.assertEqual(check(self.data, True), check(wrapped, True))

    def test_reversed_contact_order(self):
        p = [[0, 0], [-2, 1], [-3, 3], [-1, 4], [1, 3], [2, 1],
             [4, 0], [6, 1], [5, 6], [-5, 6], [-5, 1]]
        result = check(dict(polygon=p, gap=[0, 6], clocks=[5, 4], pivot="A"))
        self.assertNotIn("S on QR", result["readings"])

    def test_exclusions(self):
        for item in (dict(gap=[0, 5]), dict(pivot="C"), dict(clocks=[6, 8]),
                     dict(clocks=[6, 0]), dict(clocks=[6, "1/0"]), dict(clocks=[7, 7]),
                     dict(polygon=self.data["polygon"][::-1])):
            with self.assertRaises(ValueError):
                check(dict(self.data, **item))


if __name__ == "__main__":
    unittest.main()
