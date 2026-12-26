from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from anglecross import check
from endpoint import cross, dot, point, sub
from variation import lerp


class AngleCrossTests(unittest.TestCase):
    def setUp(self):
        example = Path(__file__).with_name("examples") / "anglecross.json"
        self.data = json.loads(example.read_text())

    def test_two_sheets_at_one_parameter(self):
        report = check(self.data)
        self.assertTrue(report["isolated_crossing"])
        self.assertEqual(report["area"], F(319, 32))
        self.assertEqual((report["singular_cells"], report["boundary_cells"]), (0, 0))
        a, b = report["branches"]
        self.assertEqual(a["edges"], (0, 6, 7, 1))
        self.assertEqual(b["edges"], (2, 4, 5, 3))
        self.assertTrue(set(a["points"]).isdisjoint(b["points"]))
        self.assertEqual([a["determinant"], b["determinant"]], [F(-287, 9), F(-147, 8)])
        self.assertEqual([a["B"], b["B"]], [F(10, 3), 4])
        self.assertEqual([a["g"], b["g"]], [F(320, 957), F(128, 319)])
        self.assertEqual([a["dJ_dbeta"], b["dJ_dbeta"]], [F(-15, 56), F(5, 8)])
        self.assertEqual(report["crossings"][0]["slope_difference"], F(-25, 28))

    def test_direct_clock_and_derivative_checks(self):
        report = check(self.data)
        poly = list(map(point, self.data["polygon"]))
        poly.append(poly[0])
        c, s = report["cos_beta"], report["sin_beta"]

        def rotate(u):
            return c*u[0]+s*u[1], -s*u[0]+c*u[1]

        for branch in report["branches"]:
            velocities = []
            B = dB = F(0)
            for j, (t, p, speed) in enumerate(zip(branch["clocks"], branch["points"],
                                                  branch["clock_speeds"])):
                i = int(t)
                self.assertNotEqual(t, i)
                self.assertEqual(p, lerp(poly[i], poly[i+1], t-i))
                vel = tuple(speed*v for v in sub(poly[i+1], poly[i]))
                velocities.append(vel)
                arc = poly[:i+1]+[p]
                sign = -1 if j < 2 else 1
                B += sign*sum(cross(a, b) for a, b in zip(arc, arc[1:]))/2
                dB += sign*cross(p, vel)/2

            x, z, w, y = branch["points"]
            dx, dz, dw, dy = velocities
            u, v = sub(x, z), sub(w, y)
            self.assertEqual(sub(x, w), sub(y, z))
            self.assertEqual(rotate(u), v)
            self.assertEqual(dot(u, u)/4, report["J"])
            self.assertEqual(sub(dx, dw), sub(dy, dz))
            self.assertEqual(sub(sub(dw, dy), rotate(sub(dx, dz))), (v[1], -v[0]))
            self.assertEqual(dot(v, sub(dw, dy))/2, branch["dJ_dbeta"])
            self.assertEqual((B, dB), (branch["B"], -report["J"]))

    def test_translation_scaling_and_seam(self):
        poly = [(2*x+1, 2*y-3) for x, y in map(point, self.data["polygon"])]
        result = check(dict(self.data, polygon=poly[3:]+poly[:3], J=5))
        self.assertTrue(result["isolated_crossing"])
        self.assertEqual(sorted(b["g"] for b in result["branches"]), [F(320, 957), F(128, 319)])
        self.assertEqual(sorted(b["dJ_dbeta"] for b in result["branches"]), [F(-15, 14), F(5, 2)])

    def test_symmetric_branches_are_not_transverse(self):
        polygon = [["-1/4", "1/2"], ["2/3", "-4/3"], ["9/4", "1/4"], ["23/6", "-4/3"],
                   ["19/4", "1/2"], ["23/6", "7/3"], ["9/4", "3/4"], ["2/3", "7/3"]]
        result = check(dict(self.data, polygon=polygon))
        a, b = result["branches"]
        self.assertEqual(a["dJ_dbeta"], b["dJ_dbeta"])
        self.assertFalse(result["crossings"])
        self.assertFalse(result["isolated_crossing"])

    def test_singular_and_boundary_contacts(self):
        result = check(dict(self.data, polygon=[[0, 0], [4, 0], [4, 1], [0, 1]]))
        self.assertGreater(result["singular_cells"], 0)
        self.assertGreater(result["boundary_cells"], 0)
        self.assertFalse(result["isolated_crossing"])

    def test_empty_and_invalid_inputs(self):
        result = check(dict(self.data, J=100))
        self.assertEqual(result["branches"], [])
        self.assertFalse(result["isolated_crossing"])
        for change in (dict(J=0), dict(sin_beta="-4/5"), dict(cos_beta=0, sin_beta=1),
                       dict(cos_beta="4/5"), dict(polygon=self.data["polygon"][::-1])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(dict(self.data, **change))


if __name__ == "__main__":
    unittest.main()
