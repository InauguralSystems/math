from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from actioncross import _atan, _root, check
from anglecross import _branch, _rows
from components import _polygon
from radial import pair
from squarephase import _prefix
from variation import lerp


def sample():
    return json.loads((Path(__file__).parent/"examples/actioncross.json").read_text())


class ActionCrossTests(unittest.TestCase):
    def test_transverse_crossing_above_every_square(self):
        report = check(sample())
        self.assertEqual(report["status"], "certified")
        self.assertEqual(report["area"], F(1986, 25))
        self.assertEqual(report["square_J_upper_bound"], F(169, 8))
        self.assertGreater(report["beta_separation_lower_bound"], F("0.7175"))
        lo, hi = report["action_difference"]
        self.assertTrue(F("0.000278") < lo[0] <= lo[1] < F("0.000279"))
        self.assertTrue(F("-0.000440") < hi[0] <= hi[1] < F("-0.000439"))
        for branch in report["branches"]:
            for end in branch["ends"]:
                self.assertTrue(F("0.599") < end["action"][0] <= end["action"][1] < F("0.602"))
                self.assertGreater(end["dc_dr"][0], 0)

    def test_independent_clock_jacobians_at_r_25(self):
        # At r=25 the four points on each branch are rational edge midpoints.
        data = sample()
        data["bracket"][0] = 25
        report = check(data)
        raw, scale, orientation = _polygon(report, None)
        self.assertEqual(orientation, "ccw")
        poly = [tuple(F(x, scale) for x in p) for p in raw]
        prefix = _prefix(poly)
        for branch, h, B in zip(report["branches"], (F(3), F(7, 5)), (F(13, 2), F(49, 2))):
            i, j = branch["edges"]
            n = len(data["upper"])
            edges = (i, 2*n-2-j, 2*n-2-i, j)
            ts = [F(1, 2)]*4
            points = [lerp(poly[k], poly[k+1], t) for k, t in zip(edges, ts)]
            a = branch["width"]/2
            d = 625
            angle = (int(d*(a*a-h*h)/25), int(d*2*a*h/25), d)
            rows = _rows(raw, edges, angle)
            for row in rows:
                self.assertEqual(sum(t*u for t, u in zip(ts, row)), row[-1])
            result = _branch(poly, prefix, edges, ts, points, rows, scale*d, F(25))
            self.assertNotEqual(result["determinant"], 0)
            self.assertEqual(result["dJ_dbeta"], 25*h/a)
            self.assertEqual(result["dB_dbeta"], -25)
            self.assertEqual(result["B"], B)
            self.assertEqual(branch["ends"][0]["B"], (B, B))

    def test_change_between_ramps(self):
        data = sample()
        data["upper"][7][1] = "5/2"
        report = check(data)
        self.assertEqual(report["status"], "inconclusive")
        self.assertTrue(all(hi < 0 for _, hi in report["action_difference"]))

    def test_scaling(self):
        data = sample()
        data["upper"] = [[3*x-7, 3*y] for x, y in map(pair, data["upper"])]
        data["bracket"] = [9*r for r in pair(data["bracket"])]
        report = check(data)
        self.assertEqual(report["status"], "certified")
        self.assertEqual(report["area"], 9*F(1986, 25))
        self.assertGreater(report["beta_separation_lower_bound"], F("0.7175"))

    def test_outward_arithmetic(self):
        self.assertEqual(_root(F(49, 25)), (F(7, 5), F(7, 5)))
        a, b = _root(F(13, 7))
        self.assertTrue(a*a < F(13, 7) < b*b)
        self.assertEqual(_atan(F(0)), (0, 0))
        lo, hi = _atan(F(1, 2))
        self.assertTrue(F("0.463647608") < lo < hi < F("0.463647610"))

    def test_invalid_inputs(self):
        data = sample()
        for edit in (dict(upper=[]), dict(ramps=[0, 3, 5, 7]),
                     dict(ramps=[0, 3, 3, 8]), dict(bracket=[20, 25]),
                     dict(bracket=[26, 27]), dict(bracket=[25, 25])):
            with self.assertRaises(ValueError):
                check(dict(data, **edit))


if __name__ == "__main__":
    unittest.main()
