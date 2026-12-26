"""Proof draft A154. Moving interior disks and the sharp containment cut."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from movingdisk import _core_ok, _disk, _margin, _ratio_ok, _shift_ok, check


class MovingDiskTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"movingdisk.json").read_text())

    def test_bent_center_path(self):
        out = check(self.data, True)
        self.assertEqual(out["ratio_squared"], F(89, 16))
        self.assertEqual(out["center_diameter_squared"], 128)
        self.assertEqual(out["minimum_margin"], 0)
        self.assertEqual(len(out["edge_minima"]), 13)
        with self.assertRaisesRegex(ValueError, "shifted observer"):
            check(dict(self.data, side=2))

    def test_reversal(self):
        out = check(dict(self.data, polygon=self.data["polygon"][::-1],
                         disks=self.data["disks"][::-1]))
        self.assertEqual(out["orientation"], "cw")
        self.assertEqual(out["certified_side"], F(39, 20))

    def test_variable_radius(self):
        # The largest ratio belongs to the larger disks only.
        out = check(dict(polygon=[[-1, "-6/5"], ["48/5", "-6/5"],
                                  ["48/5", "6/5"], [-1, "6/5"]],
                         disks=[[0, 0, 1], [7, 0, "6/5"], [7, 0, "6/5"], [0, 0, 1]],
                         side=2))
        self.assertEqual(out["ratio_squared"], F(205, 36))
        self.assertFalse(_shift_ok(out["ratio_squared"], F(4)))

    def test_constant_center(self):
        data = dict(polygon=[[-1, -1], [1, -1], [1, 1], [-1, 1]],
                    disks=[[0, 0, 1]]*4, side="707/500")
        self.assertEqual(check(data)["center_diameter_squared"], 0)
        with self.assertRaisesRegex(ValueError, "containment"):
            check(dict(data, side="283/200"))
        with self.assertRaisesRegex(ValueError, "start inside"):
            check(dict(data, disks=[[4, 4, 1]]*4))

    def test_interior_minimum(self):
        a, b = _disk([-2, 0, 1]), _disk([2, 0, 1])
        self.assertEqual(_margin(a, b, (0, -1), (0, 1)), (-1, F(1, 2), F(1, 2)))
        # Diagonal shortcut across the missing quadrant. Both end disks fit.
        disks = self.data["disks"].copy()
        disks[9] = [4, 0, 1]
        with self.assertRaisesRegex(ValueError, "disk path"):
            check(dict(self.data, disks=disks))

    def test_exact_thresholds(self):
        eps = F(1, 10**25)
        self.assertTrue(_core_ok(5, 4, 8))
        self.assertFalse(_core_ok(5, 4, 8+eps))
        self.assertTrue(_shift_ok(F(5), 4))
        self.assertFalse(_shift_ok(F(5)+eps, 4))
        self.assertTrue(_shift_ok(F(577, 100), 3))
        self.assertTrue(_ratio_ok(F("5.82842712474619009760")))
        self.assertFalse(_ratio_ok(F("5.82842712474619009761")))

    def test_invalid(self):
        for row in ([], [[4, 0, 1]], [[0, 0, 0]]*13):
            with self.assertRaises(ValueError):
                check(dict(self.data, disks=row))


if __name__ == "__main__":
    unittest.main()
