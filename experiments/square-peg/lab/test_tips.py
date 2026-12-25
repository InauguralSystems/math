"""Exact two-tip controls, Proof draft A66 / L89."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from tips import _opposite, tips


HERE = Path(__file__).resolve().parent


def example():
    return json.loads((HERE/"examples"/"tips.json").read_text(encoding="utf-8"))


class TipTests(unittest.TestCase):
    def test_two_backtracking_arms(self):
        data = example()
        result = tips(data, witness=True)
        self.assertTrue(result["both_excluded"])
        for row in result["tips"]:
            probe, = row["probes"]
            self.assertEqual(probe["failures"], ["series"])
            self.assertEqual((probe["E"], probe["terms"], probe["series"]), ("1/25", 5, "3/5"))
            ratios = probe["ratios"]
            b = ratios["witness"]
            i, j = b["edge"]
            f = F(b["fraction"])
            x, y = (a+f*(c-a) for a, c in zip(data["polygon"][i], data["polygon"][j]))
            self.assertEqual(F(b["r"]), abs(x-data["polygon"][row["tip"]][0])/100)
            self.assertEqual(F(b["height"]), -y/100)
            self.assertGreater(F(b["reversal"])/F(b["r"]), F(4, 29))
            self.assertGreater(F(b["tail_slope"]), F(4, 19))
        sq = result["square"]
        self.assertGreater(F(sq["side_squared"]), 0)
        x, z, y, w = [tuple(map(F, sq["vertices"][key])) for key in "XZYW"]
        self.assertEqual((w[0]-x[0], w[1]-x[1]), (x[1]-z[1], z[0]-x[0]))
        self.assertEqual((x[0]+y[0], x[1]+y[1]), (z[0]+w[0], z[1]+w[1]))

    def test_strict_series_and_inconclusive(self):
        data = example()
        for depth, excluded in ((5, True), ("5.000000000001", False), (6, False)):
            for i in (9, 15):
                data["polygon"][i][1] = "-"+str(depth)
            result = tips(data)
            self.assertEqual(result["both_excluded"], excluded)
            if depth == 5:
                self.assertEqual(result["tips"][0]["probes"][0]["series"], "1/2")

    def test_only_ratios(self):
        data = dict(tips=[0, 2], polygon=[[0, 0], [50, 20], [100, 0], [50, -8]],
                    probes=[1])
        result = tips(data)
        for tip in result["tips"]:
            self.assertEqual(tip["probes"][0]["failures"], ["ratios"])
        data["probes"] = ["1/4"]
        a, b = tips(data)["tips"]
        self.assertEqual(a["probes"][0]["series"], "infinite")
        self.assertEqual(b["probes"][0]["series"], "1/20")
        self.assertFalse(b["excluded"])

    def test_clipping_and_strict_inequalities(self):
        # The peak is inside the window. The maximum reversal is at an
        # interpolated endpoint rather than a polygon vertex.
        arm = [(i, F(r, 10), F(h, 100)) for i, (r, h) in enumerate(
            [(0, 0), (2, 10), (6, 2), (10, 0)])]
        cost, ratios = _opposite(arm, F(1, 5), F(1, 4))
        self.assertEqual(cost, F(1, 25))
        self.assertLess(F(ratios["witness"]["r"]), F(2, 5))
        # At s=1/3 the reversal threshold is 1/10. It is reached
        # only at the excluded window endpoint and never exceeded.
        cost, ratios = _opposite(arm, F(1, 5), F(1, 3))
        self.assertEqual(cost, F(1, 25))
        self.assertIsNone(ratios["witness"])

    def test_aperture(self):
        data = dict(tips=[0, 3],
                    polygon=[[0, 0], [1, "1/2"], [2, 2], [10, 0], ["5/2", "-5/2"], [2, -1]])
        self.assertTrue(tips(data)["tips"][0]["sector"]["right_angle"])
        # One extreme ray now contains a segment through the forbidden radius.
        data["polygon"][5] = ["3/2", "-3/2"]
        with self.assertRaisesRegex(ValueError, "equal-radius"):
            tips(data)
        data["polygon"][5] = [1, -2]
        with self.assertRaisesRegex(ValueError, "aperture"):
            tips(data)

    def test_similarity_and_reversal(self):
        original = example()
        xy = [[str(F(3*x-4*y+1, 7)), str(F(4*x+3*y-2, 7))] for x, y in (map(F, z) for z in original["polygon"])]
        check = tips(dict(xy=xy+[xy[0]], tips=original["tips"], probes=[4]))
        self.assertEqual(check, tips(original))
        reverse = tips(dict(polygon=[xy[0]]+xy[:0:-1], tips=[8, 0], probes=[12]))
        self.assertEqual(reverse["polygon_orientation"], "ccw")
        self.assertTrue(reverse["both_excluded"])
        self.assertEqual(reverse["tips"][0]["probes"][0]["arm"], "lower")

    def test_validation_and_defaults(self):
        d = example()
        d.pop("probes")
        self.assertEqual(len(tips(d)["tips"][0]["probes"]), 14)
        for update in (dict(tips=[0, 0]), dict(tips=[True, 8]), dict(tips=[0, 20]),
                       dict(probes=[0]), dict(probes=[-1]), dict(probes=[]),
                       dict(polygon=[[0, 0], [1, 2], [3, 0], [2, 1]], tips=[0, 2]),
                       dict(polygon=[[0, 0], [-1, 2], [3, 0], [1, -1]], tips=[0, 2]),
                       dict(polygon=[[0, 0], [1, 1], [1, 0], [0, 1]], tips=[0, 2])):
            with self.subTest(update=update), self.assertRaises(ValueError):
                tips({**d, **update})

    def test_cli(self):
        run = subprocess.run([sys.executable, str(HERE/"tips.py"), "-"],
                             input=json.dumps(example()), text=True,
                             capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), tips(example()))


if __name__ == "__main__":
    unittest.main()
