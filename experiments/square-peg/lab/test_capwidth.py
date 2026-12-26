"""Proof draft A159. Strict rotation, contact partition and scale checks."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from capwidth import _allowed, _fits, _sign, check


class CapWidthTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"capwidth.json").read_text())

    def test_tapered_cross(self):
        result = check(self.data, True)
        self.assertTrue(result["criterion_met"])
        self.assertEqual(result["radius_squared"], 8)
        self.assertEqual([a["start"] for a in result["arcs"]], [0, 5, 10, 15])
        for a in result["arcs"]:
            self.assertEqual(a["exclusions"], ["pair@1/8"])
            self.assertEqual(a["symmetric_area"], 132)
            self.assertEqual(a["maximum_radius_squared"], 197)

    def test_wider_arms_inconclusive(self):
        p = [[2*v if abs(v) == 1 else v for v in z] for z in self.data["polygon"]]
        self.assertFalse(check(dict(self.data, polygon=p))["criterion_met"])
        self.assertFalse(check(dict(self.data, probes=["1/4"]))["criterion_met"])

    def test_edge_interiors_and_wrap(self):
        p = [[-10, -1], [10, -1], [10, 1], [-10, 1]]
        a, b = check(dict(self.data, polygon=p), True)["arcs"]
        self.assertEqual((a["start"], b["end"]), (F(1, 2), F(9, 2)))
        self.assertIn("slab", b["exclusions"])
        self.assertEqual(a["symmetric_area"], 40)
        self.assertEqual(a["symmetric_area"], b["symmetric_area"])

    def test_threshold_and_rotation(self):
        # Equality fails in the strip |x| <= 1 since both points must be interior.
        def box(w):
            return [(-w, -10), (w, -10), (w, 10), (-w, 10)]
        self.assertFalse(_fits(box(1), 1, F(0)))
        self.assertTrue(_fits(box(1+F(1, 10**30)), 1, F(0)))
        self.assertTrue(_fits(box(1), 1, F(1, 4)))
        self.assertEqual(_sign(-6, 3, 4), 0)
        self.assertEqual(_sign(6, -3, 5), -1)

    def allowed(self, cuts, r2):
        return _allowed([[cut] for cut in cuts], r2)

    def test_events(self):
        self.assertFalse(self.allowed([((1, 0), 0), ((-1, 0), 0)], 2))
        self.assertTrue(self.allowed([((1, 0), 1), ((1, 0), 1)], 1))
        self.assertTrue(self.allowed([((1, 0), 2)], 1))
        self.assertTrue(self.allowed([((1, 0), 0), ((0, 1), 0)], 2))

    def test_invalid_disks_and_probes(self):
        for params in [dict(center=["1/2", "1/2"]), dict(center=[10, 10]), dict(probes=[1])]:
            with self.assertRaises(ValueError):
                check(dict(self.data, **params))


if __name__ == "__main__":
    unittest.main()
