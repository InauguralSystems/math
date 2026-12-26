"""Proof draft A116 / L139. Four signed depths and their inverse on fixed edges."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from fourdepth import check, _det, _roots

DEMO = json.loads((Path(__file__).parent/"examples"/"fourdepth.json").read_text())
TEE = dict(polygon=[[-4, -5], [4, -5], [4, -2], [1, -2], [1, 2], [-1, 2], [-1, -2], [-4, -2]],
           observer=[0, 0], t="1/2", z=[0, -4])


class FourDepthTests(unittest.TestCase):
    def test_sight(self):
        report = check(DEMO, True)
        self.assertEqual(report["order"], "XYHR")
        r = report["sample"]
        self.assertEqual(r["edges"], (7, 1, 4, 4))
        self.assertEqual(r["labels"], (0, 0, 0, -1))
        self.assertEqual(r["depths_squared"], (F(1, 7200), F(81, 58000), F(29241, 174400), F(2209, 43600)))
        self.assertEqual(r["coefficient"], -F(689824000, 24111))
        self.assertEqual(r["sign"], -1)
        self.assertEqual(r["determinant_times_s4_squared"], F(464704249, 344549000))
        self.assertTrue(r["bound_verified"])
        self.assertEqual(report["inverse"], [dict(r, multiplier=1)])

    def test_positive(self):
        r = check(dict(DEMO, z=["13/4", "-3/4"]))["sample"]
        self.assertEqual((r["sign"], r["coefficient"]), (1, F(41096, 9)))
        self.assertEqual(r["edges"], (8, 4, 4, 10))

    def test_rational_jacobian(self):
        r = check(TEE, True)["sample"]
        self.assertEqual(r["labels"], (0, 0, 0, 0))
        self.assertEqual(r["xi"], [F(1, 4)]*4)
        self.assertEqual(r["determinant"], -F(3, 64))
        self.assertEqual(r["minors_squared"], [16, 4, 4, 16])
        # Here u = -t*z2 - 1, v = 5+z2-t*z1, h = v+z1, w = -(1-t)*z2-1.
        # The derivative of the normalized first three rows follows directly.
        matrix = [(0, -F(3, 16), 1), (-F(1, 8), F(3, 16), 0), (F(1, 8), F(3, 16), 0)]
        self.assertEqual(_det(matrix), r["determinant"])
        self.assertEqual(_det(matrix[::-1]), -r["determinant"])

    def test_inverse_without_sample(self):
        r = check(dict(polygon=TEE["polygon"], observer=[0, 0], edges=[5, 0, 0, 3],
                       depths_squared=[9, 25, 25, 49]))
        a, = r["inverse"]
        self.assertEqual((a["z"], a["t"], a["multiplier"]), ((0, -4), F(2, 5), F(1, 5)))
        self.assertEqual(a["xi"], [F(3, 20), F(1, 4), F(1, 4), F(7, 20)])

    def test_similarity(self):
        def move(p):
            return [5-3*p[1], 2+3*p[0]]
        m = check(dict(TEE, polygon=list(map(move, TEE["polygon"])), observer=move([0, 0]),
                       z=[12, 0]))["sample"]
        original = check(TEE)["sample"]
        self.assertEqual(m["xi"], original["xi"])
        self.assertEqual(9*m["determinant"], original["determinant"])
        self.assertEqual(m["side_squared"], 9*original["side_squared"])

    def test_invalid(self):
        for kwargs, text in [({"z": [0, -2]}, "trace"), ({"z": [0, "-7/2"]}, "tied"),
                             ({"z": [0, -1]}, "outside"), ({"observer": [3, 1]}, "observer"),
                             ({"t": 1}, "require"), ({"polygon": TEE["polygon"][::-1]}, "counter")]:
            with self.subTest(kwargs=kwargs), self.assertRaisesRegex(ValueError, text):
                check(dict(TEE, **kwargs))

    def test_inverse_exclusions(self):
        for edges, q in [([0]*4, [1]*4), ([5, 0, 0, 3], [2, 1, 1, 1]),
                         ([5, 0, 0, 3], [0, 1, 1, 1]), ([5, 0, 0, 13], [1]*4)]:
            with self.assertRaises(ValueError):
                check(dict(polygon=TEE["polygon"], observer=[0, 0], edges=edges, depths_squared=q))
        self.assertEqual(_roots(F(1), F(-3), F(2)), [1, 2])
        with self.assertRaisesRegex(ValueError, "rational"):
            _roots(F(1), F(0), F(-2))
