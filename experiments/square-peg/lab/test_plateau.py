"""Proof draft A45 (L68). Exact controls for the winding plateau."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from annuli import norm2, span, sub, twelfths
from plateau import check, net_turns


def example():
    return json.loads((Path(__file__).parent / "examples/plateau.json").read_text())


class PlateauTests(unittest.TestCase):
    def test_example_and_witness(self):
        result = check(example(), witness=True)
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["floor_twelfths"]["abs_net"], 21)
        self.assertEqual(result["side_squared_lower_bound"], 1786950)
        self.assertEqual(result["middle_squared_range"][0], F(146296305169, 152065))
        witness = result["witness"]
        self.assertTrue(witness["meets_bound"])
        points = [tuple(map(F, witness["vertices"][k])) for k in "XWYZ"]
        for i, p in enumerate(points):
            for j in (1, 2):
                self.assertEqual(norm2(sub(p, points[(i+j) % 4])),
                                 j * F(witness["side_squared"]))

    def test_reversal_translation_reflection(self):
        data = example()
        data["path"].reverse()
        result = check(data)
        self.assertEqual((result["radial_order"], result["net_sign"]), ("inward", -1))
        self.assertFalse(result["failed"])
        data["center"] = ["1/3", 7]
        data["path"] = [[F(1, 3)+x, 7-y] for x, y in data["path"]]
        self.assertEqual(check(data), result | {"net_sign": 1})

    def test_threshold_bracket(self):
        data = example()
        for sign in (-1, 1):
            data["path"][-1][0] = F(sign, 10**40)
            result = check(data)
            self.assertEqual(result["failed"], ["net_angle"] if sign < 0 else [])

    def test_extra_turns(self):
        data = example() | {"N": 1}
        self.assertEqual(check(data)["failed"], ["net_angle"])
        data["path"][1:1] = data["path"][1:17] * 4
        data["marks"][1] += 64
        result = check(data)
        self.assertFalse(result["failed"])
        self.assertEqual(result["floor_twelfths"]["abs_net"], 69)

    def test_backtrack_and_cut(self):
        data = example()
        excursion = data["path"][1:5]
        data["path"][1:1] = excursion + excursion[-2:0:-1]
        data["marks"] = [7, 35]
        result = check(data)
        self.assertEqual(result["failed"], ["initial_angle"])
        self.assertEqual(result["floor_twelfths"]["abs_net"], 21)
        data["marks"][0] = 1
        self.assertFalse(check(data)["failed"])

    def test_net_ignores_canceled_turns(self):
        loop = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 0)]
        path = loop*4 + loop[::-1]*4
        self.assertEqual(twelfths(span(path)), 48)
        self.assertEqual(net_turns(path), (0, 0))
        self.assertEqual(net_turns([(1, -1), (1, 1)]), (1, 3))
        self.assertEqual(net_turns([(1, 1), (1, -1)]), (-1, 3))
        self.assertEqual(net_turns([(1, 1), (2, 2), (2, 2)]), (0, 0))

    def test_strict_endpoints_and_band(self):
        data = example()
        data["path"][0] = data["path"][1]
        self.assertEqual(check(data)["failed"], ["endpoints"])
        data["path"][0] = [900, 0]
        self.assertEqual(check(data)["failed"], ["band"])
        equal = dict(path=[[2, 0], [2, 0], [2, 0], [2, 1]], marks=[1, 2], N=0)
        self.assertEqual(check(equal)["failed"], ["endpoints", "net_angle"])

    def test_center_hit_inside_segment(self):
        data = example()
        data["path"][2] = [-1000, 0]
        result = check(data)
        self.assertEqual(result["squared_range"][0], 0)
        self.assertEqual(result["status"], "inconclusive")
        self.assertIsNone(result["net_sign"])
        self.assertIsNone(result["side_squared_lower_bound"])

    def test_malformed(self):
        for change in [dict(N=True), dict(N=-1), dict(N=0.5), dict(marks=[1, 1]),
                       dict(marks=[0, 2]), dict(marks=[1, 30]), dict(marks=[True, 7]),
                       dict(center=[True, 0]), dict(path=[]), dict(center=["1/0", 1])]:
            with self.assertRaises(ValueError):
                check(example() | change)
