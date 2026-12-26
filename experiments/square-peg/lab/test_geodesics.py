"""Proof draft A35 / L58. Exact radial integrals and sector areas."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from geodesics import check, polynomial, radial, norm2


class Geodesics(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples/geodesics.json").read_text())

    def test_quadratic(self):
        result = check(self.data)
        self.assertTrue(result["verified"])
        sector = result["sectors"][0]
        # On the positive real axis the centered path is (t,t^2/4).
        self.assertEqual(sector["start"], F(4, 5)**3/24)
        self.assertEqual(sector["end"], 0)
        self.assertEqual(sector["arc"], [F(-24, 125), F(108, 625)])
        self.assertEqual(sector["area"], [F(-64, 375), F(108, 625)])

    def test_affine(self):
        z = check(dict(coefficients=[[0, 0], [3, 4]]))
        for k, row in enumerate(z["sectors"], 1):
            self.assertEqual(row["area"], [0, F(25*k, 4)])
            self.assertEqual(row["area"], row["arc"])
            self.assertEqual(row["start"], row["end"])

    def test_translation(self):
        old = check(self.data)
        self.data["coefficients"][0] = [-9, 8]
        self.assertEqual(old["sectors"], check(self.data)["sectors"])

    def test_reflection_on_rays(self):
        a = polynomial(self.data)
        b = [(x, -y) for x, y in a]
        for q in range(4):
            self.assertEqual(radial(a, F(3, 5), q), -radial(b, F(3, 5), -q))

    def test_full_disk_identity(self):
        for n in range(1, 12):
            raw = [[0, 1], [1, -1]] + [[F(1, 4096), F(i, 4096)] for i in range(n)]
            data = dict(coefficients=raw, radius="7/9")
            result = check(data)
            self.assertTrue(result["verified"])
            area = sum(i*norm2(z)*F(7, 9)**(2*i)
                       for i, z in enumerate(polynomial(data)))
            self.assertEqual(result["sectors"][-1]["area"], [0, area])

    def test_input(self):
        for data in (None, {}, {"coefficients": [[0, 0], [1, 0], ["1/2", 0]]},
                     dict(self.data, radius=0), dict(self.data, radius="1/0"),
                     dict(self.data, radius=True), dict(self.data, radius=2)):
            with self.assertRaises(ValueError):
                check(data)
