"""Proof draft. Tests of the anchored two-clock comparison."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from clockbridge import _Jet, _projections, check

DATA = json.loads((Path(__file__).parent/"examples/clockbridge.json").read_text())


class ClockBridgeTests(unittest.TestCase):
    def test_certificate(self):
        report = check(DATA, details=True)
        self.assertTrue(report["certified"])
        self.assertEqual([(r["exterior"], r["interior"], r["degree"])
                          for r in report["results"]],
                         [(-2, 2, 4), (-2, 2, 4), (-6, 2, 8), (-2, 0, 2)])
        arcs = report["arcs"]
        self.assertEqual(len(arcs), report["pieces"])
        for a, b in zip(arcs, arcs[1:]+arcs[:1]):
            self.assertEqual((a["hi"]+a["quadrant"]) % 4, b["lo"]+b["quadrant"])
            for z, w, e in zip(a["start"], b["start"], a["errors"]):
                self.assertGreater(z[0]**2+z[1]**2, e**2)
                self.assertGreater(z[0]*w[0]+z[1]*w[1], 0)

    def test_circle(self):
        report = check(dict(DATA, coefficient_squared=0))
        self.assertEqual([v["degree"] for v in report["results"]], [0]*4)

    def test_second_transition(self):
        result = check(dict(DATA, coefficient_squared="99/100"))
        self.assertEqual(result["results"][-1]["interior"], 4)

    def test_inconclusive(self):
        for c2, depth in [("9/10", 22), ("576/625", 2)]:
            result = check(dict(DATA, coefficient_squared=c2), depth)
            self.assertFalse(result["certified"])
            self.assertIn("unresolved", result)
            self.assertNotIn("results", result)

    def test_complex_row(self):
        result = check(dict(DATA, rows=[[[1, 0], ["1/2", F(3, 4)]],
                                        [[0, 4], [-3, 2]]]))
        self.assertEqual([v["degree"] for v in result["results"]], [4, 4])

    def test_fractional_linear_substitution(self):
        def evaluate(z):
            a, b, c, d = z
            u, v, w, t = b-a, c-b, d-c, d-a
            return (u+w)/t+2j*(u*w-v*t)/t**2

        a, b, c, d = (3-2j, 2-1j, 1+2j, 2+3j)
        points = a, b, c, d
        entries = [_Jet(int(z.real), int(z.imag)) for z in points]
        ext, inner = _projections(entries, [(_Jet(1, 0), _Jet(0, 2))])
        self.assertAlmostEqual(complex(*ext.center)/(d-a)**2, evaluate(points))
        self.assertAlmostEqual(complex(*inner.center)/((d-a)**2*b*c).conjugate(),
                               evaluate([1/z.conjugate() for z in points]))

    def test_invalid(self):
        for rows in (None, [], [[1, 2]], [[[0, 0], [0, 0]]], [[[0, 1], [1, "a"]]]):
            with self.assertRaises(ValueError):
                check(dict(DATA, rows=rows))
        with self.assertRaises(ValueError):
            check(DATA, depth=-1)


if __name__ == "__main__":
    unittest.main()
