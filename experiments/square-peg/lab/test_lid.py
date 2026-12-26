"""Proof draft A135. Strict half-plane tests and exact cancellation certificates."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from lid import _strict, check
from pocket import _corners
from supportarc import _at


class LidTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"lid.json").read_text())
        self.poly = self.data["polygon"]

    def test_zero_constant_excludes_strict(self):
        out = check(self.data, True)
        self.assertTrue(out["excludes_odd_D_assuming_no_square"])
        gap, = out["gaps"]
        self.assertEqual(gap["gap"], (0, 4))
        result = gap["original"]
        self.assertEqual(result["failed_vertices"], [(-5, 4)])
        failing, = [r for r in result["general"] if not r["feasible"]]
        self.assertEqual(failing["constant"], 0)
        cert = failing["certificate"]
        self.assertEqual([t["weight"] for t in cert], [1, F(1, 4), 1])
        self.assertTrue(all(_at(t["row"], (4, 3)) == 0 for t in cert))
        self.assertEqual(_corners((-5, 4), (4, 3)), ((-2, 0), (2, 3), (-1, 7)))

    def test_both_orientations_pass(self):
        data = dict(polygon=self.poly[:2]+[[-2, 8], [2, 8]]+self.poly[3:])
        self.assertEqual(check(data)["survivors"], [((0, 5), "original"), ((0, 5), "reflected")])

    def test_final_vertex_disjunction(self):
        data = dict(polygon=self.poly[:3]+self.poly[4:])
        gap, = check(data)["gaps"]
        self.assertEqual(gap["original"]["at_final_endpoint"], {"S": False, "Q": True})
        flip = dict(polygon=[[x, -y] for x, y in data["polygon"][::-1]])
        self.assertEqual(check(flip)["gaps"][0]["reflected"], gap["original"])

    def test_face_subdivision_and_clock_wrap(self):
        poly = self.poly[:6]+[[4, "13/2"]]+self.poly[6:]
        out = check(dict(polygon=poly[1:]+poly[:1]))
        self.assertEqual(out["gaps"][0]["gap"], (9, 3))
        self.assertEqual(out["survivors"], [])

    def test_no_gap(self):
        self.assertEqual(check(dict(polygon=[[0, 0], [1, 0], [0, 1]]))["gaps"], [])

    def test_wrong_orientation(self):
        with self.assertRaisesRegex(ValueError, "positive"):
            check(dict(polygon=self.poly[::-1]))

    def test_negative_certificate(self):
        rows = [tuple(map(F, row)) for row in [(1, 0, 0), (-1, 0, -1)]]
        point, cert = _strict(rows)
        self.assertIsNone(point)
        self.assertLess(sum(rows[i][2]*c for i, c in cert.items()), 0)


if __name__ == "__main__":
    unittest.main()
