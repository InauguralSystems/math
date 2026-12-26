"""Proof draft A138. Tangents approaching one and geometric checks."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from endpoint import sub
from turnbarrier import check


class TurnBarrierTests(unittest.TestCase):
    def test_fixture(self):
        data = json.loads((Path(__file__).parent/"examples"/"turnbarrier.json").read_text())
        result = check(data, True)
        self.assertEqual(result["max_turn_tangent"], F(1000, 999))
        self.assertEqual(result["positive_margins"], 50)
        self.assertEqual(result["radius"], F(1, 29970))
        self.assertTrue(all(v > 0 for g in result["margins"].values() for v in g.values()))

    def test_approaching_threshold(self):
        for n in (101, 200, 10**5, 10**40, 10**100):
            k = F(n-1, n)
            result = check(dict(k=str(k)))
            self.assertEqual(result["max_turn_tangent"]-1, F(1, n-1))
            self.assertLess(result["width_upper"], (1-k)/10**5)
            self.assertNotIn("margins", result)

    def test_square_in_downward_coordinates(self):
        result = check(dict(k="199/200"))
        p = result["square_down"]
        e = [sub(b, a) for a, b in zip(p, p[1:]+p[:1])]
        self.assertEqual(e[0], (0, result["k"]))
        for (x, y), z in zip(e, e[1:]+e[:1]):
            self.assertEqual(z, (y, -x))

    def test_matching_joins(self):
        k = F("999/1000")
        w = check(dict(k=str(k)))["width_upper"]/2
        a, e = 1-(1-k)/200, F(1, 25)
        l = 1-w
        s = 2*w+a*k-e
        self.assertEqual(1+w+a*k, l+s+e)
        right = 80-k
        h = 1-F(".01")/k
        W = 80-2*k+F(".01")
        self.assertEqual((right-k, h-e), (W-F(".01"), h-e))
        self.assertEqual((right-W)/h, k)

    def test_reject(self):
        for k in ("99/100", "1", "1.01", .999, None, "1/0"):
            with self.assertRaises((ValueError, ZeroDivisionError)):
                check(dict(k=k))


if __name__ == "__main__":
    unittest.main()
