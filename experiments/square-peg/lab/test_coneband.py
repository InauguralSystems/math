"""Proof draft A161. Annular edges, inner exceptions and rational bounds."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from coneband import _margins, _miss, check


class ConeBandTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"coneband.json").read_text())

    def test_tip_exception(self):
        row = check(self.data, True)
        self.assertTrue(row["criterion_met"])
        self.assertEqual(row["tolerance"], F(9, 6400))
        self.assertEqual(row["radius_squared"], 36)
        self.assertEqual(row["diameter_squared"], F(2304, 25))
        self.assertGreater(row["inner_squared"], F(2, 1000**2))
        self.assertLess(row["interval"][0], 0)

    def test_bend_outside_inner(self):
        p = self.data["polygon"]
        p[1:3] = [["1/100", "-1/100"], ["1/50", "-3/200"]]
        row = check(self.data)
        self.assertFalse(row["criterion_met"])
        self.assertTrue(row["opposite_endpoints"])
        self.assertEqual([int(t) for t in row["failed_clocks"]], [0, 1])

    def test_nonlocal_return(self):
        p = self.data["polygon"]
        p[-2:] = [[25, "-75/4"], [25, "75/4"]]
        row = check(self.data)
        self.assertFalse(row["criterion_met"])
        self.assertTrue(row["opposite_endpoints"])
        self.assertEqual([int(t) for t in row["failed_clocks"]], [3])

    def test_crossing_without_endpoint_witness(self):
        rays = [(1, 0), (-1, 0)]
        t = _miss((F(-10), F(1)), (F(10), F(1)), rays, 1, 4, F(9, 10))
        self.assertIsInstance(t, F)
        self.assertLess((20*t-10)**2+1, 4)
        self.assertIsNone(_miss((F(-10), F(0)), (F(10), F(0)), rays, 1, 4, F(9, 10)))

    def test_unit_rays(self):
        for rays in [[[1, 0], [1, 0]], [[2, 0], [-1, 0]], []]:
            with self.assertRaises(ValueError):
                check(dict(self.data, rays=rays))
        row = check(dict(self.data, rays=[[-1, 0], [1, 0]]))
        self.assertFalse(row["opposite_endpoints"])

    def test_constants(self):
        m = _margins()
        self.assertLess(m["separation"], F(84, 100))
        self.assertLess(m["determinant"], F(24, 100))
        self.assertGreater(m["transverse"], F(96, 100))
        self.assertLess(m["scaled_shear"], F(11, 2))


if __name__ == "__main__":
    unittest.main()
