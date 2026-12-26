from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from diamphase import _angle, _clockwise, _inside_window, _range, _window_hits, check
from endpoint import cross, dot, sub
from variation import lerp


class DiagonalPhaseTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).with_name("examples") / "diamphase.json"
        self.data = json.loads(path.read_text())

    def test_nontrivial_absence(self):
        result = check(self.data)
        self.assertEqual(result["decision"], "absent")
        stats = result["stats"]
        self.assertGreater(stats["rank_one"], 0)
        self.assertGreater(stats["splits"], 0)
        self.assertGreater(stats["gap_rejected"], 0)
        self.assertGreater(stats["length_rejected"], 0)
        # Every root is accounted for, each binary split adds one leaf.
        self.assertEqual(stats["systems"]+stats["splits"],
                         stats["empty"]+stats["gap_rejected"]+stats["length_rejected"])

    def test_same_diagonal_lower_threshold(self):
        result = check(dict(self.data, min_gap="1/4"))
        self.assertEqual(result["decision"], "witness")
        witness = result["witness"]
        x, z, w, y = witness["points"]
        self.assertEqual(sub(x, w), sub(y, z))
        for d in (sub(x, z), sub(w, y)):
            self.assertEqual(dot(d, d), F(5, 4))
        # Verify the primitive using a direct shoelace sum for each prefix.
        poly = self.data["polygon"]+self.data["polygon"][:1]
        total = F(0)
        for t, p, sign in zip(witness["clocks"], witness["points"], (1, 1, -1, -1)):
            i = min(int(t), 3)
            self.assertEqual(lerp(poly[i], poly[i+1], t-i), p)
            arc = poly[:i+1]+[p]
            total += sign*F(sum(cross(a, b) for a, b in zip(arc, arc[1:])), 2)
        self.assertEqual(total, witness["phase"])
        self.assertEqual(min(total % 2, (-total) % 2), F(1, 4))
        self.assertEqual(witness["gap"], F(1, 4))

    def test_depth_limit(self):
        result = check(dict(self.data, depth=0))
        self.assertEqual(result["decision"], "undecided")
        box = result["unresolved"]
        for lo, hi in box["diagonal_ranges"]:
            self.assertTrue(lo <= F(5, 4) <= hi)
        self.assertGreaterEqual(box["gap_range"][1], F(3, 4))

    def test_half_area_at_diameter(self):
        result = check(dict(self.data, diagonal_squared=5, min_gap=1, depth=0))
        self.assertEqual(result["decision"], "witness")
        self.assertEqual(result["witness"]["gap"], 1)
        self.assertEqual(check(dict(self.data, diagonal_squared="501/100"))["decision"], "absent")

    def test_continuous_rectangle_families(self):
        # Every width w in (0,2) gives translates of a w by 1 rectangle on
        # the two parallel edges. The primitive gap is w/2, including equality.
        for w in (F(1, 3), F(7, 8), F(5, 3)):
            result = check(dict(self.data, diagonal_squared=1+w*w, min_gap=w/2, depth=5))
            self.assertIn(result["decision"], ("witness", "undecided"))

    def test_scaled_and_translated(self):
        poly = [["1/3", 3], ["4/3", 3], ["4/3", "7/2"], ["1/3", "7/2"]]
        data = dict(self.data, polygon=poly, diagonal_squared="5/16", min_gap="3/16")
        self.assertEqual(check(data)["decision"], "absent")
        self.assertEqual(check(dict(data, min_gap="1/16"))["decision"], "witness")

    def test_convex_distance_uses_edges_and_interior(self):
        points = [(F(-1), F(1)), (F(1), F(1))]
        self.assertEqual(_range(points), (1, 2))
        self.assertEqual(_range(points+[(F(0), F(-1))]), (0, 2))
        self.assertEqual(_range(points[:1]), (2, 2))

    def test_validation(self):
        for change in (dict(diagonal_squared=0), dict(min_gap=0), dict(min_gap="11/10"),
                       dict(depth=-1), dict(depth=True), dict(polygon=self.data["polygon"][::-1])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(dict(self.data, **change))


class ClockwiseTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).with_name("examples") / "clockwise.json"
        self.data = json.loads(path.read_text())

    def test_one_side_only(self):
        out = check(self.data)
        self.assertEqual(out["decision"], "absent")
        stats = out["stats"]
        self.assertGreater(stats["window_rejected"], 0)
        self.assertEqual(stats["systems"]+stats["splits"], stats["empty"]+
                         sum(stats[k+"_rejected"] for k in ("gap", "length", "window")))
        data = dict(self.data, clockwise_window=["5/4", "7/4"])
        w = check(data)["witness"]
        self.assertEqual(w["clockwise_residue"], F(5, 4))
        x, z, y1, y2 = w["points"]
        self.assertGreater(dot(sub(x, z), sub(y1, y2)), 0)
        self.assertLess(cross(sub(x, z), sub(y1, y2)), 0)
        p = self.data["polygon"]+self.data["polygon"][:1]
        area = 0
        for t, q, sign in zip(w["clocks"], w["points"], (1, 1, -1, -1)):
            i = min(int(t), 3)
            self.assertEqual(lerp(p[i], p[i+1], t-i), q)
            arc = p[:i+1]+[q]
            area += sign*sum(cross(a,b) for a,b in zip(arc, arc[1:]))/F(2)
        self.assertEqual(area, w["phase"])

    def test_different_diagonal(self):
        w = check(dict(self.data, diagonal_squared="5/4"))["witness"]
        self.assertEqual(w["clockwise_residue"], F(1, 4))
        self.assertEqual(check(dict(self.data, depth=0))["decision"], "undecided")

    def test_clockwise_relabeling(self):
        first, second = [(2,1), (-2,-1)], [(2,-1), (-2,1)]
        for a in (first, first[::-1]):
            for b in (second, second[::-1]):
                for pts, signed in ((a+b, 7), (b+a, -7)):
                    q, labels, phase = _clockwise(pts, list(range(4)), signed)
                    self.assertEqual(phase, 7)
                    self.assertEqual(q, [pts[i] for i in labels])
                    self.assertCountEqual(q[:2], first)
                    self.assertLess(cross(q[0], q[2]), 0)
                    self.assertGreater(dot(q[0], q[2]), 0)
        self.assertIsNone(_clockwise(first+first, list(range(4)), 1))
        self.assertIsNone(_clockwise(first+[(-1,2),(1,-2)], list(range(4)), 1))

    def test_window_laps_and_validation(self):
        for n in (-12, 0, 15):
            self.assertTrue(_window_hits(7*n, 7*n+2, 7, (2,4)))
            self.assertFalse(_window_hits(7*n+5, 7*n+8, 7, (2,4)))
            self.assertTrue(_window_hits(7*n+4, 7*n+4, 7, (2,4)))
        for window in ([0,1], [1,2], [1,0], None, [1]):
            with self.assertRaises(ValueError):
                check(dict(self.data, clockwise_window=window))
        with self.assertRaises(ValueError):
            check(dict(self.data, min_gap=1))


class ActionWindowTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).with_name("examples") / "actionwindow.json"
        self.data = json.loads(path.read_text())

    def test_confinement(self):
        out = check(self.data)
        self.assertEqual(out["decision"], "absent")
        self.assertGreater(out["stats"]["window_rejected"], 0)
        # The raw residue is in the excluded window before correction.
        raw = {k: v for k, v in self.data.items() if k not in ("action_window", "min_gap")}
        w = check(dict(raw, clockwise_window=[1, "3/2"]))["witness"]
        self.assertEqual(w["clockwise_residue"], F(5, 4))

    def test_corrected_witness(self):
        for window in (["1/4", "1/3"], ["-7/4", "-5/3"]):
            w = check(dict(self.data, action_window=window))["witness"]
            lo, hi = w["action_bounds"]
            self.assertTrue(F("0.29449") < lo < hi < F("0.29450"))
            self.assertEqual(w["clockwise_residue"], F(5, 4))
        scaled = dict(self.data, polygon=[[0,0],[4,0],[4,2],[0,2]],
                      diagonal_squared=13, min_gap=1, action_window=[1, "4/3"])
        self.assertEqual(check(scaled)["witness"]["action_bounds"], (4*lo, 4*hi))

    def test_half_angle_and_periods(self):
        self.assertEqual(_angle(F(0)), (0, 0))
        lo, hi = _angle(F(1))
        self.assertTrue(lo < F("1.57079632679") < hi)
        self.assertTrue(hi-lo < F(1, 10**8))
        self.assertTrue(_inside_window(-6, -5, 7, (1, 2)))
        self.assertFalse(_inside_window(-6, 2, 7, (1, 2)))
        self.assertFalse(_inside_window(1, 3, 7, (1, 2)))

    def test_window_validation(self):
        for window in (None, [1], [1, 0], [0, 2]):
            with self.assertRaises(ValueError):
                check(dict(self.data, action_window=window))
        with self.assertRaises(ValueError):
            check(dict(self.data, clockwise_window=[1, "3/2"]))
        with self.assertRaises(ValueError):
            check({k: v for k, v in self.data.items() if k != "min_gap"})


if __name__ == "__main__":
    unittest.main()
