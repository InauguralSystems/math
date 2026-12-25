"""Proof draft. Exact cases for A107 / L130."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from armmatch import _hit, _pieces, check
from components import _polygon
from endpoint import point
from shortside import check as angular


DEMO = json.loads((Path(__file__).parent / "examples/armmatch.json").read_text())
IRR = [[0, 0], [3, "-3/2"], [6, -1], [10, 0], [7, "3/2"], [3, "3/2"]]


def hit(p, a, b):
    poly, _, orientation = _polygon(dict(xy=p), None)
    assert orientation == "ccw"
    return _hit((poly[:4], poly[3:][::-1]), [point(a), point(b)])[1]


class ArmMatchTests(unittest.TestCase):
    def test_demo(self):
        out = check(DEMO, True)
        self.assertTrue(out["verified"])
        self.assertEqual(out["status"], "Proof draft")
        self.assertTrue(all(t["excluded"] and t["rectangle"] is None for t in out["tests"]))
        self.assertTrue(out["squares"]["finite_list_complete"])
        w, = out["squares"]["witnesses"]
        self.assertEqual(w["side_squared"], F(1, 49))
        self.assertEqual(w["edges"], [2, 2, 5, 6])
        self.assertTrue(out["squares"]["open_order_exists"])
        for r in ("1/5", "2/5", "1/2", "9/10"):
            cuts = angular(dict(DEMO, radii=[r, r]))["tests"]
            self.assertTrue(all(t["angle_pass"] is False for t in cuts))

    def test_wider_opening(self):
        p = [[0, 0], [780, -39], [790, -120], [1000, 0], [100, 660], [99, 99]]
        out = check(dict(xy=p, tips=[0, 3], cuts=[dict(out="1/100")]*2), True)
        self.assertTrue(out["verified"] and out["squares"]["open_order_exists"])
        left, right = (t["support"] for t in out["tests"])
        self.assertFalse(left["sector"]["valid"])
        self.assertEqual(left["method"], "tip_exclusion")
        self.assertEqual(right["method"], "sector")

    def test_normalization(self):
        p = DEMO["polygon"]
        baseline = check(DEMO, True)
        for polygon, tips in (([p[0], *p[:0:-1], p[0]], [0, 2]), (p[3:]+p[:3], [4, 2])):
            result = check(dict(DEMO, polygon=polygon, tips=tips), True)
            self.assertEqual(result["tests"], baseline["tests"])
            self.assertEqual(result["squares"], baseline["squares"])

    def test_crossing_path(self):
        def run(x):
            path = [[0, "7/4"], [x, "7/4"], [x, 0]]
            return check(dict(polygon=IRR, tips=[0, 3],
                              cuts=[dict(path=path), dict(path=[[0, 1], [1, 0]])]))
        out = run(2)
        self.assertFalse(out["verified"])
        self.assertEqual(out["tests"][0]["rectangle"]["earlier_edges"], (0, 0))
        self.assertTrue(run("5/3")["verified"])
        self.assertNotIn("squares", out)

    def test_irrational(self):
        w = hit(IRR, (2, "27/16"), (2, "7/4"))
        self.assertEqual(w["t"], (F(-21, 2), 1, F(449, 4)))
        self.assertEqual(w["s"], (F(33, 40), F(1, 20), F(449, 4)))
        self.assertIsNone(hit(IRR, (2, "27/16"), (2, "433/256")))

    def test_double_root(self):
        def run(e):
            p = IRR[:4]+[["97/16", F(25, 32)-e], ["95/16", F(39, 32)-e], IRR[-1]]
            return hit(p, (2, 2), (2, 3))
        self.assertEqual(run(0)["t"], (F(1, 2), 0, 0))
        self.assertEqual(run(0)["s"], (2, 0, 0))
        self.assertIsNone(run(-F(1, 128)))
        self.assertGreater(run(F(1, 128))["t"][2], 0)

    def test_free_interval_and_strict_ratio(self):
        p = [[0, 0], [2, -1], [6, -1], [9, 0], [6, 1], [2, 1]]
        w = hit(p, ("13/8", "15/8"), ("15/8", "13/8"))
        self.assertEqual(w["t"], (F(1, 2), 0, 0))
        self.assertTrue(1 < w["s"][0] <= F(3, 2))
        self.assertIsNone(hit(p, ("11/8", "13/8"), ("13/8", "11/8")))

    def test_dependent_equations(self):
        p = [IRR[0], IRR[1], [7, -1], IRR[3], [7, 1], IRR[-1]]
        self.assertIsNone(hit(p, (1, 1), ("3/2", "3/2")))
        self.assertIsNotNone(hit(p, (1, 1), (2, 2)))

    def test_tip_and_endpoint(self):
        p = [[0, 0], [2, "1/4"], [4, 0], [6, 0], [4, 1], [2, 2], [0, 1]]
        w = hit(p, (2, "5/2"), (2, 3))
        self.assertEqual(w["t"], (1, 0, 0))
        self.assertEqual(w["s"], (4, 0, 0))
        self.assertIsNone(hit(p, (2, "5/2"), (2, "2999/1000")))

    def test_bad_support(self):
        p = [[0, 0], [4, -6], [10, 0], [4, 6]]
        out = check(dict(polygon=p, tips=[0, 2], cuts=[dict(out="1/2")]*2))
        self.assertFalse(out["tests"][0]["support"]["verified"])
        self.assertFalse(out["verified"])

    def test_invalid(self):
        for cut in ({}, dict(out=True), dict(out=5), {"in": 0}, dict(path=[[0, 1], [0, 0]]),
                    dict(path=[[0, 2], [5, 2], [1, 0]]), dict(path=[[1, 1], [1, 0]])):
            with self.subTest(cut=cut), self.assertRaises(ValueError):
                check(dict(DEMO, cuts=[cut, dict(out=1)]))
        for data in (dict(tips=[0, 0]), dict(cuts=[]), dict(tips=[False, 2])):
            with self.assertRaises(ValueError):
                check(dict(DEMO, **data))
        self.assertEqual(len(list(_pieces([point([0, 3]), point([3, 0])]))), 3)
