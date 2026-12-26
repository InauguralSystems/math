"""Proof draft A144. Exact projection records, folds and real lift."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from endpoint import cross, dot
from tiltcut import check, _input


class TiltCutTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"tiltcut.json").read_text())

    def test_mixed_stops(self):
        first, mid, last = check(self.data, True)["cuts"]
        a, b = first["positive"]["legs"]
        self.assertEqual((a["clock"], b["clock"]), (1, F(27, 8)))
        self.assertEqual(b["stop"], (F(21, 8), F(19, 4)))
        self.assertEqual(first["negative"]["legs"][0]["larger_squared"], 225)
        self.assertEqual(mid["positive"]["legs"][1]["prefix_squared"], F(5, 2))
        self.assertEqual(last["negative"]["legs"][0]["type"], "first projection")

    def test_angle_sweep(self):
        self.data["rays"] = [[x, 40] for x in range(-119, 80)]
        arms, _, _ = _input(self.data)
        for row in check(self.data, True)["cuts"]:
            for key, sign in (("positive", 1), ("negative", -1)):
                for arm, leg in zip(arms, row[key]["legs"]):
                    stop = leg["stop"]
                    if "signed_height" in leg:
                        value = cross(row["ray"], stop)
                        self.assertEqual(value, leg["signed_height"])
                        for i, p in enumerate(arm):
                            if i < leg["clock"]:
                                self.assertGreater(sign*(value-cross(row["ray"], p)), 0)
                    else:
                        self.assertEqual(dot(stop, stop), 225)
                        self.assertLessEqual(leg["prefix_squared"], 25)

    def test_axis_wrap(self):
        for end, turns in [([0, 5], 1), ([-3, 4], 1), ([3, 4], 0)]:
            x = [-4, 3]
            data = dict(incoming=[x, [-12, 9]], outgoing=[end, [3*t for t in end]],
                        rays=[[x[0]+end[0], x[1]+end[1]]])
            row, = check(data, True)["cuts"]
            for key in ("positive", "negative"):
                self.assertEqual(row[key]["positive_axis_wraps"], turns)

    def test_reflect(self):
        other = dict(incoming=[[-x, y] for x, y in self.data["outgoing"]],
                     outgoing=[[-x, y] for x, y in self.data["incoming"]],
                     rays=[[-x, y] for x, y in self.data["rays"]])
        for row, reverse in zip(check(self.data, True)["cuts"], check(other, True)["cuts"]):
            for a, b in zip(row["positive"]["legs"], reverse["negative"]["legs"][::-1]):
                self.assertEqual(a["clock"], b["clock"])
                self.assertEqual(a.get("signed_height", 0), -b.get("signed_height", 0))

    def test_strict_endpoints(self):
        k = 10**40
        for x in (-3*k, 2*k):
            self.data["rays"] = [[x, k]]
            with self.assertRaises(ValueError):
                check(self.data)
            self.data["rays"] = [[x, k+1]]
            self.assertEqual(len(check(self.data)["cuts"]), 1)

    def test_invalid(self):
        for patch in (dict(rays=[]), dict(rays=[[0, 0]]), dict(rays=[[0.1, 1]]),
                      dict(incoming=[[-2, 1], [-9, 12]]),
                      dict(incoming=[[2, 1], [-3, 4], [-9, 12]]),
                      dict(incoming=[[-3, 4], [-9, 12], [-6, 8], [-9, 12]]),
                      dict(outgoing=[[-4, 3], [-12, 9]])):
            with self.assertRaises(ValueError):
                check({**self.data, **patch})


if __name__ == "__main__":
    unittest.main()
