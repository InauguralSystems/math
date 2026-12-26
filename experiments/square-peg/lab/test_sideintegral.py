"""Replay L300 certificates and check the signs by a separate atan expansion."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from circledefect import _sqrt_bounds
from sideintegral import _compare, measure, replay
from spiralcut import _atan


LAB = Path(__file__).resolve().parent
BOX = json.loads((LAB / "examples/box.json").read_text())


def direct(q):
    """asin(x) = 2 atan(x/(1+sqrt(1-x^2))), independent of the T series."""
    x, X = _sqrt_bounds(q, 128)
    y, Y = _sqrt_bounds(1-q, 128)
    return (2*_atan(x/(1+Y))[0]+x*y-q,
            2*_atan(X/(1+y))[1]+X*Y-q)


class SideIntegralTests(unittest.TestCase):
    def check(self, data, bits=32):
        result = measure(data, bits=bits)
        proof = json.loads(json.dumps(result["certificate"], default=str))
        lower = replay(data, proof)
        self.assertEqual(lower, result["shorter_side_squared_lower"])
        self.assertGreater(lower, result["elementary_lower_squared"])
        q, Q = map(F, proof["inverse_ratio_squared"])
        alpha = result["area"]/result["diameter_squared"]
        self.assertEqual(q*result["diameter_squared"], lower)
        self.assertLessEqual((Q-q)*2**bits, alpha**2)
        self.assertLess(direct(q)[1], alpha)
        self.assertGreater(direct(Q)[0], alpha)
        return result

    def test_box(self):
        r = self.check(BOX)
        self.assertEqual((r["area"], r["diameter_squared"]), (1, 2))
        self.assertEqual(r["elementary_lower_squared"], F(1, 8))
        # The box itself has m/D = 1/sqrt(2). Its certificate only
        # brackets the inverse of (6), not the actual geometric maximum.
        q, Q = r["certificate"]["inverse_ratio_squared"]
        self.assertGreater(q, F(299, 1000)**2)
        self.assertLess(Q, F(3, 10)**2)
        self.assertTrue(measure(BOX, min_ratio="299/1000")["certifies_ratio"])
        self.assertFalse(measure(BOX, min_ratio="3/10")["certifies_ratio"])

    def test_scaling_and_orientation(self):
        p = [(0, 0), (4, 0), (4, 1), (1, 1), (1, 3), (0, 3)]
        old = self.check({"xy": p})
        self.assertEqual((old["area"], old["diameter_squared"]), (6, 25))
        moved = [(1+F(3*x-4*y, 7), -2+F(4*x+3*y, 7)) for x, y in reversed(p)]
        new = self.check({"polygon": moved+[moved[0]]})
        self.assertEqual(old["certificate"], new["certificate"])
        for key in ("area", "diameter_squared", "elementary_lower_squared",
                    "shorter_side_squared_lower"):
            self.assertEqual(new[key], F(25, 49)*old[key])

    def test_large_area_and_refinement(self):
        quad = [(1, 0), (F(12, 13), F(5, 13)), (F(3, 5), F(4, 5)),
                (F(5, 13), F(12, 13))]
        points = []
        for _ in range(4):
            points.extend(quad)
            quad = [(-y, x) for x, y in quad]
        data = {"xy": points}
        r = self.check(data, bits=48)
        self.assertEqual((r["area"], r["diameter_squared"]), (F(198, 65), 4))
        q, Q = r["certificate"]["inverse_ratio_squared"]
        a, b = self.check(data, bits=6)["certificate"]["inverse_ratio_squared"]
        self.assertTrue(a <= q < Q <= b <= F(1, 2))
        # A midpoint can be unresolved at the requested tolerance.
        self.assertEqual(_compare(F(1, 4), F(707, 1000), F(1, 100))[0], 0)

    def test_thin_rectangle(self):
        t = F(1, 10**80)
        data = {"polygon": [[0, 0], [1, 0], [1, t], [0, t]]}
        r = measure(data)
        lower = replay(data, r["certificate"])
        self.assertGreater(lower, t*t/(4*(1+t*t)))
        self.assertLess(lower, t*t)

    def test_archive(self):
        cases = json.loads((LAB.parent / "observer/curves.json").read_text())
        self.assertEqual(len(cases), 20)
        hits = set()
        for data in cases:
            with self.subTest(curve=data["id"]):
                r = self.check(data)
                if r["shorter_side_squared_lower"]*100 >= 9*r["diameter_squared"]:
                    hits.add(data["id"])
        self.assertEqual(hits, {"distorted-1-32"})

    def test_cli_array_and_decimal(self):
        raw = '[{"xy":[[0,0],[0.1,0],[0,"1/3"]]},'+json.dumps(BOX)+']'
        out = subprocess.check_output(
            [sys.executable, "-B", str(LAB / "sideintegral.py"), "-", "--bits", "16",
             "--min-ratio", "1/4"], input=raw, text=True)
        tri, box = json.loads(out)
        self.assertEqual(tri["area"], "1/60")
        self.assertEqual([tri["id"], box["id"]], [0, 1])
        self.assertTrue(box["certifies_ratio"])
        self.assertEqual(box["certificate"]["bits"], 16)
        self.assertEqual(replay(BOX, box["certificate"]), F(box["shorter_side_squared_lower"]))

    def test_bad_proofs_and_inputs(self):
        proof = measure(BOX)["certificate"]
        q, Q = proof["inverse_ratio_squared"]
        for bad in (None, {}, dict(proof, terms=1), dict(proof, bits=100),
                    dict(proof, inverse_ratio_squared=[Q, q]),
                    dict(proof, inverse_ratio_squared=[q/2, Q/2])):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                replay(BOX, bad)
        for opts in (dict(bits=0), dict(bits=True), dict(min_ratio="-1/5")):
            with self.assertRaises(ValueError):
                measure(BOX, **opts)
        for bad in (None, {}, {"polygon": [[0, 0], [1, 1], [0, 1], [1, 0]]}):
            with self.assertRaises(ValueError):
                measure(bad)


if __name__ == "__main__":
    unittest.main()
