"""Proof draft A115 / L138. Check both signs, exact balance and box localization."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from endpoint import point
from sideflux import _in_band, _inverse, _slider, _target, check

DEMO = json.loads((Path(__file__).parent/"examples"/"sideflux.json").read_text())


class SideFluxTests(unittest.TestCase):
    def test_demo(self):
        out = check(DEMO, details=True)
        self.assertTrue(out["localized"] and out["comparison"])
        self.assertEqual((out["degree"], out["area"], out["flux"]), (1, F(1, 10000), F(1, 10000)))
        hit, = out["hits"]
        self.assertEqual(hit["times"], (F(129, 17), F(24, 17)))
        self.assertEqual(hit["labels"], (0, 0, 0, -1))
        self.assertEqual(hit["passes"], (True, False))
        self.assertEqual(hit["q"], F(4, 7))
        self.assertEqual((hit["H_squared"], hit["R_squared"]), (F(2304, 31501), F(1296, 31501)))
        self.assertTrue(hit["mixed"] and hit["in_band"] and hit["box_certified"])
        for p in ("H", "R"):
            lo, hi = hit["box_"+p+"_squared_bounds"]
            self.assertTrue(0 < lo <= hit[p+"_squared"] <= hi)
        terms = out["terms"]
        self.assertEqual(out["interior_product_length"], F(33439, 760000))
        self.assertEqual(out["exterior_product_length"], F(129437, 2280000))
        self.assertEqual(len(terms), 16)
        self.assertEqual(sum(t["term"] for t in terms), out["flux"])
        self.assertEqual(sum(t["kernel"] for t in terms), 0)
        self.assertEqual(terms[0]["fraction"], F(9, 85))
        self.assertEqual(terms[0]["kernel"], F(17, 1800))
        self.assertTrue(any(r["term"] < 0 for r in terms))

    def test_negative_branch_and_irrational_balance(self):
        out = check(dict(DEMO, gate=[["3/2", "-3/2"], ["5/2", "-1/2"]], band=["1/10", "19/20"]))
        self.assertEqual((out["degree"], out["flux"]), (-1, -F(1, 10000)))
        self.assertTrue(out["localized"])
        hit, = out["hits"]
        self.assertEqual(hit["q"], "1/(1+sqrt(39349/1030225))")
        self.assertTrue(_in_band(hit["H_squared"], hit["R_squared"], (F(83, 100), F(84, 100))))

    def test_both_pass(self):
        r = check(dict(DEMO, gate=[["-3/2", "3/2"], ["-1/4", "11/4"]], t="3/4",
                       band=["1/10", "19/20"]))
        self.assertTrue(r["localized"])
        self.assertEqual(r["hits"][0]["labels"], (0, 0, 0, 0))

    def test_center_and_box_differ(self):
        for band in [["4/7", "2/3"], ["1/2", "4/7"]]:
            r = check(dict(DEMO, band=band))
            self.assertFalse(r["hits"][0]["in_band"] or r["localized"])
            self.assertEqual(r["degree"], 1)
        r = check(dict(DEMO, band=["57/100", "58/100"]))
        self.assertTrue(r["hits"][0]["in_band"])
        self.assertFalse(r["localized"])

    def test_no_selection_and_total_cancellation(self):
        empty = check(dict(DEMO, t="1/2"))
        self.assertEqual((empty["hits"], empty["flux"]), ([], 0))
        self.assertFalse(empty["localized"])
        all_hits = check(dict(DEMO, gate=[[-5, -10], [15, 15]]))
        self.assertEqual((len(all_hits["hits"]), all_hits["degree"], all_hits["flux"]), (14, 0, 0))
        self.assertEqual(sum(h["mixed"] for h in all_hits["hits"]), 2)
        self.assertFalse(all_hits["localized"])

    def test_scale_and_reconstruction(self):
        def move(q):
            x, y = point(q)
            return (3*x+2, 3*y-1)
        moved = {k: [move(z) for z in DEMO[k]] for k in ("polygon", "box", "gate")}
        o = move(DEMO["observer"])
        r = check(dict(DEMO, observer=o, **moved))
        h, = r["hits"]
        self.assertEqual((r["degree"], r["flux"], h["q"]), (1, F(9, 10000), F(4, 7)))
        self.assertEqual(_slider(h["X"], h["Y"], r["t"]), o)
        self.assertEqual(_inverse(o, h["X"], r["t"]), h["Y"])
        self.assertEqual(_target(h["X"], h["Y"], "A"), h["R"])
        self.assertEqual(_target(h["X"], h["Y"], "H"), h["H"])

    def test_singular_or_vertex(self):
        for poly, x, u in [([[0, 0], [4, 0], [4, 4], [0, 4]], 1, 3),
                           ([[0, 0], ["5/2", 0], ["9/2", 4], [0, 4]], F(3, 2), 2)]:
            with self.assertRaisesRegex(ValueError, "edge pair"):
                check(dict(DEMO, polygon=poly, t="1/2", observer=[x, "1/2"],
                           box=[[x-F(1, 100), "49/100"], [x+F(1, 100), "51/100"]],
                           gate=[[u-F(1, 10), "-1/10"], [u+F(1, 10), "1/10"]]))

    def test_signed_faces(self):
        result = check(DEMO, faces=True)
        self.assertEqual(result["faces"], [
            dict(labels=(0, 0, 0, -1), R=1, H=1), dict(labels=(0, 0, 0, 0), R=0, H=0)])
        empty = check(dict(DEMO, t="1/2"), faces=True)
        self.assertEqual(empty["degree"], 0)
        self.assertEqual(empty["faces"], result["faces"])

    def test_bad_input(self):
        for change in [dict(t=0), dict(t=True), dict(t=1), dict(band=[1, 0]),
                       dict(observer=[4, 1]), dict(box=[[0, 0], [5, 2]]),
                       dict(gate=[[0, 0], [1, 1]]), dict(gate=[["3/17", "-3/5"], ["3/4", "1/2"]]),
                       dict(polygon=DEMO["polygon"][::-1])]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(dict(DEMO, **change))
