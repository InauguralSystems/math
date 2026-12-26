"""Proof draft. Tests of the three certified chord windings."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from chordrise import _cross, _root, _positive, check

DATA = json.loads((Path(__file__).parent/"examples/chordrise.json").read_text())


class ChordRiseTests(unittest.TestCase):
    def test_cassini(self):
        result = check(DATA, details=True)
        self.assertTrue(result["certified"])
        self.assertEqual(result["winding"], [-2]*3)
        self.assertEqual(result["zeros_in_q"], [1]*3)
        arcs = result["arcs"]
        self.assertEqual(len(arcs), result["pieces"])
        for a, b in zip(arcs, arcs[1:]+arcs[:1]):
            self.assertEqual((a["hi"]+a["quadrant"]) % 4, b["lo"]+b["quadrant"])
            for z, w, e in zip(a["start"], b["start"], a["errors"]):
                self.assertGreater(z[0]**2+z[1]**2, e**2)
                self.assertGreater(z[0]*w[0]+z[1]*w[1], 0)

    def test_change(self):
        for v in ("0", "89/100", "901/1000", "999/1000"):
            report = check(dict(DATA, coefficient_squared=v))
            self.assertEqual(report["winding"], [-2 if F(v) > F(9, 10) else 0]*3)

    def test_withhold(self):
        for c2, depth in [("9/10", 22), ("576/625", 2)]:
            result = check(dict(DATA, coefficient_squared=c2), depth)
            self.assertFalse(result["certified"])
            self.assertIn("unresolved", result)
            self.assertNotIn("winding", result)

    def test_different_chords(self):
        ds = [[-12, -5], [12, 5], [-5, 12], [-12, 5]]
        result = check(dict(DATA, coefficient_squared="99/100", squared_directions=ds))
        self.assertEqual(result["winding"], [-2, 0, 0])

    def test_sheets(self):
        for sign in (-1, 1):
            d = (F(-3), F(sign))
            q = (F(0), F(-2*sign))
            z, _, _ = _root(d, q)
            self.assertLess(z[0], 0)
            self.assertGreater(z[1]*sign, 0)
            self.assertTrue(_positive(z, d))
        self.assertTrue(_positive((1, 0), (1, 0)))

    def test_cross(self):
        path = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 0)]
        self.assertEqual(sum(_cross(a, b) for a, b in zip(path, path[1:])), 1)
        self.assertEqual(sum(_cross(b, a) for a, b in zip(path, path[1:])), -1)

    def test_invalid(self):
        for v in [True, "1", "3/0", -1, "nan"]:
            with self.assertRaises(ValueError):
                check(dict(DATA, coefficient_squared=v))
        ds = DATA["squared_directions"]
        for bad in [ds[:3], ds[::-1], [ds[0]]*4, [[-1, 0]]*4, ds[1:]+[[3, 0]]]:
            with self.assertRaises(ValueError):
                check(dict(DATA, squared_directions=bad))
        with self.assertRaises(ValueError):
            check(DATA, -1)


if __name__ == "__main__":
    unittest.main()
