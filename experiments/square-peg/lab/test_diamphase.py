from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from diamphase import _range, check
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


if __name__ == "__main__":
    unittest.main()
