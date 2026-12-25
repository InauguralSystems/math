"""Proof draft A108. Local contacts, signed tables and strict location."""
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
import unittest

import outside
import route
from supportarc import _hull


DEMO = json.loads((Path(__file__).parent / "examples/outside.json").read_text())
FOLD = dict(polygon=[[0, 0], [1, -1], [3, 2], [3, -2], [7, 6]], supports=[0, 1, 4])


class OutsideTests(unittest.TestCase):
    def test_same_exterior(self):
        tables = outside._controls()
        for case in tables:
            self.assertTrue(all(case["checks"].values()))
            d = case["signed"]
            self.assertEqual((d["x_inside"], d["x_outside"]), (1, -1))
            self.assertEqual((d["S_out"], d["D_out"], d["T"], d["J"]), (-1, 0, -1, 0))
        self.assertEqual([(t["signed"]["S"], t["signed"]["D"]) for t in tables],
                         [(1, 0), (0, -1)])
        self.assertEqual([(t["signed"]["H"], t["signed"]["K"]) for t in tables],
                         [(0, 0), (1, -1)])

    def test_ambient_direction(self):
        out = outside.check(DEMO, True)
        self.assertTrue(out["regular"])
        self.assertEqual(out["contacts"], 74)
        self.assertTrue(all(out["loop_checks"].values()))
        self.assertFalse(out["three_gaps_on_this_loop"])
        self.assertEqual((out["signed"]["H"], out["signed"]["K"]), (-1, 1))
        hits = [r for r in out["hits"] if r["times"] == [0, F(15, 2), F(19, 2)]]
        self.assertEqual([(r["gap"], r["entry"]) for r in hits], [("x", -1), ("y", 1)])
        for r in hits:
            self.assertTrue(r["inside"])
            self.assertEqual(r["labels"], (0, 0, 0, 1, 1, 0))
            self.assertEqual((r["triangle"], r["t"]), ((0, 0, 0), 0))
            self.assertFalse(r["P_ok"])

    def test_exterior_interval(self):
        hits = outside.check(FOLD, True)["hits"]
        times = [[F(37, 12), F(5, 3), 0], [F(361, 108), F(128, 27), 1]]
        first, last = [r for r in hits if r["gap"] == "z" and r["times"] in times]
        self.assertFalse(first["inside"] or last["inside"])
        self.assertEqual((first["t"], last["t"]), (1, 0))
        self.assertEqual((first["entry"], last["entry"]), (-1, 1))
        for r in (first, last):
            self.assertEqual((-r["triangle"][0], r["j"]), (0, 0))
            self.assertFalse(r["flag_P"])

    def test_change_of_clock(self):
        expected = outside.check(DEMO)["signed"]
        for j in (1, 4, 9):
            p = DEMO["polygon"]
            out = outside.check(dict(xy=p[j:]+p[:j],
                                     supports=sorted((s-j) % len(p) for s in DEMO["supports"])))
            self.assertEqual(expected, out["signed"])
            self.assertNotIn("hits", out)

    def test_original_loop(self):
        raw = json.loads((Path(__file__).parent / "examples/route.json").read_text())
        p = list(map(tuple, raw["polygon"]))
        for marks in combinations(sorted(p.index(v) for v in _hull(p)), 3):
            data = dict(raw, supports=list(marks))
            old, new = route.check(data), outside.check(data)
            if new["regular"]:
                self.assertTrue(old["regular"])
                self.assertEqual((old["S"], old["D"]), (new["signed"]["S"], new["signed"]["D"]))
                self.assertTrue(all(new["loop_checks"].values()))

    def test_reject_touch_and_bad_marks(self):
        square = dict(xy=[[0, 0], [1, 0], [1, 1], [0, 1]], supports=[0, 1, 2])
        out = outside.check(square)
        self.assertFalse(out["regular"])
        self.assertNotIn("signed", out)
        for marks in ([0, 2, 1], [0, 1, 2], [0, False, 4]):
            with self.assertRaises(ValueError):
                outside.check(dict(FOLD, supports=marks))
