"""Exact three-step, endpoint, and cancellation controls for L200."""
import json
from pathlib import Path
import unittest

from circlestep import check
from itinerary import Irregular
from rootcuts import Poly


class CircleStepTest(unittest.TestCase):
    def test_signed_comparison(self):
        data = json.loads((Path(__file__).parent/"examples"/"circlestep.json").read_text())
        result = check(data, True)
        self.assertEqual(result["predicted"], 1)
        self.assertEqual([r["count"] for r in result["paths"]], [5, 1])
        for row in result["paths"]:
            self.assertEqual(sum(h["sign"] for h in row["hits"]), 1)
            for hit in row["hits"]:
                self.assertIn(hit["anchor"], data["supports"])
                a, b = hit["interval"]
                p = Poly(hit["coefficients"])
                self.assertTrue(0 < a <= b < 1 and p(a)*p(b) <= 0)

    def test_zero_with_contacts(self):
        result = check(dict(polygon=[[453,0],[38,48],[-45,199],[-137,66],
                                     [-218,-105],[-75,-327],[272,-342]], supports=[3,5,6]))
        self.assertEqual(result["predicted"], 0)
        self.assertEqual([r["count"] for r in result["paths"]], [2, 0])

    def test_negative_sign(self):
        result = check(dict(polygon=[[428,0],[299,375],[-55,239],[-170,82],
                                     [-150,-72],[-96,-419],[260,-326]], supports=[1,2,4]))
        self.assertEqual([r["degree"] for r in result["paths"]], [-1, -1])

    def test_flat_support(self):
        with self.assertRaisesRegex(ValueError, "extreme"):
            check(dict(polygon=[[0,0],[1,0],[2,0],[0,1]], supports=[0,1,2]))

    def test_square_at_vertex(self):
        with self.assertRaises(Irregular):
            check(dict(polygon=[[0,0],[1,0],[1,1],[0,1]], supports=[0,1,2]))
