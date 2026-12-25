"""Proof draft A48 (L71). Exact controls for two square levels."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from annuli import norm2, sub
from homothety import check, gauge_range


def example():
    return json.loads((Path(__file__).parent / "examples/homothety.json").read_text())


def square(r):
    corners = [(r, r), (-r, r), (-r, -r), (r, -r)]
    return dict(radius=r, path=corners + corners[:3])


class HomothetyTests(unittest.TestCase):
    def test_example(self):
        result = check(example(), witness=True)
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["side_squared_strictly_greater_than"], 19360)
        self.assertEqual(result["tolerance"], 1)
        self.assertEqual(result["levels"][0]["gauge_range"], [F(2079, 67), 33])
        for row in result["levels"]:
            self.assertEqual(row["max_error"], 1)
            self.assertEqual(row["floor_twelfths"], 18)
        w = result["witness"]
        self.assertTrue(w["exceeds_bound"])
        pts = [tuple(map(F, w["vertices"][k])) for k in "XWYZ"]
        for i, p in enumerate(pts):
            for j in (1, 2):
                self.assertEqual(norm2(sub(p, pts[(i+j) % 4])), j * F(w["side_squared"]))

    def test_chord_minima(self):
        self.assertEqual(gauge_range([(1, 0), (0, 1)]), (F(1, 2), 1))
        self.assertEqual(gauge_range([(1, 0), (0, -2)]), (F(2, 3), 2))
        self.assertEqual(gauge_range([(2, 2), (-1, -1)]), (0, 2))
        self.assertEqual(gauge_range([(1, 1), (1, 1)]), (1, 1))

    def test_center_crossing(self):
        data = dict(levels=[square(1), square(2)])
        del data["levels"][0]["path"][1]
        result = check(data)
        self.assertEqual(result["status"], "inconclusive")
        self.assertIsNone(result["levels"][0]["floor_twelfths"])

    def test_both_ratio_boundaries(self):
        for outer in (1, 3, 4):
            result = check(dict(levels=[square(1), square(outer)]))
            self.assertFalse(result["ratio_ok"])
            self.assertIsNone(result["tolerance"])
            self.assertEqual(result["status"], "inconclusive")
        delta = F(1, 10**18)
        for outer in (1+delta, 3-delta):
            result = check(dict(levels=[square(1), square(outer)]), witness=True)
            self.assertEqual(result["tolerance"], delta/32)
            self.assertTrue(result["witness"]["exceeds_bound"])

    def test_angular_control(self):
        data = example()
        data["levels"][1]["path"].pop()
        row = check(data)["levels"][1]
        self.assertTrue(row["gauge_ok"])
        self.assertFalse(row["angle_ok"])

    def test_just_outside_tolerance(self):
        data = example()
        data["levels"][0]["path"][0][0] += F(1, 10**30)
        result = check(data)
        self.assertEqual(result["status"], "inconclusive")
        self.assertFalse(result["levels"][0]["gauge_ok"])

    def test_reordering_reversal_and_backtracking(self):
        data = example()
        baseline = check(data)
        data["levels"].reverse()
        for level in data["levels"]:
            level["path"].reverse()
            level["path"] += level["path"][::-1]
        self.assertEqual(check(data), baseline)

    def test_malformed(self):
        for bad in [None, {}, dict(levels=[]), example() | dict(axis=[0, 0]),
                    example() | dict(center=[True, 0]),
                    dict(levels=[square(0), square(1)]),
                    dict(levels=[square(1), dict(radius=3, path=[[1, 1]])]),
                    dict(levels=[square(1), dict(radius="1/0", path=[])])]:
            with self.assertRaises(ValueError):
                check(bad)
