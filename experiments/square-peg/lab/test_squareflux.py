"""Proof draft A113. Two independent area calculations on orthogonal polygons."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from squareflux import check


DEMO = json.loads((Path(__file__).parent/"examples"/"squareflux.json").read_text())


class FluxTests(unittest.TestCase):
    def test_notch(self):
        r = check(DEMO, True)
        self.assertEqual((r["inside_flux"], r["outside_flux"]), (F(291, 25), F(841, 50)))
        self.assertEqual(r["mean_area3"], F(1423, 100))
        self.assertEqual(len(r["cuts"]), 19)
        for w in r["pivots"]:
            self.assertEqual(w["area3"], w["inside"]+w["outside"])

    def test_zero(self):
        for u in (["3/5", "4/5"], ["-12/13", "5/13"]):
            r = check(dict(DEMO, side=0, direction=u))
            self.assertEqual((r["area4"], r["inside_flux"], r["outside_flux"]), (26, 26, 26))

    def test_rectangle(self):
        r = check(dict(DEMO, polygon=[[0, 0], [6, 0], [6, 4], [0, 4]]))
        width = F(7, 5)
        self.assertEqual(r["inside_flux"], (6-width)*(4-width))
        self.assertEqual(r["outside_flux"], F(407, 25))

    def test_rotate(self):
        a = check(DEMO, True)
        b = check(dict(DEMO, direction=["-4/5", "3/5"]), True)
        for k in ("inside_flux", "outside_flux", "area4", "mean_area3"):
            self.assertEqual(a[k], b[k])
        for i in range(4):
            self.assertEqual(b["pivots"][i]["inside"], a["pivots"][(i+1) % 4]["inside"])

    def test_scale(self):
        p = [[F(x+10, 2), F(y-3, 2)] for x, y in DEMO["polygon"]]
        a = check(dict(DEMO, polygon=p, side="1/2"))
        self.assertEqual(4*a["outside_flux"], F(841, 50))

    def test_vanish(self):
        r = check(dict(DEMO, side=40))
        self.assertEqual((r["inside_flux"], r["outside_flux"]), (0, 0))
        self.assertNotIn("pivots", r)

    def test_reject(self):
        for override in [dict(direction=[1, 0]), dict(direction=[1, 2]), dict(side=-1),
                         dict(side=True), dict(polygon=[[0, 0], [2, 0], [2, 2]])]:
            with self.assertRaises(ValueError):
                check(dict(DEMO, **override))
