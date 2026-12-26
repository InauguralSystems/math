"""Proof draft A123 / L146. One-length predictions and independent enumeration."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from endpoint import dot, sub
from lengthbins import check
from sight import _target


EXAMPLES = Path(__file__).parent/"examples"
DEMO = json.loads((EXAMPLES/"lengthbins.json").read_text())


class LengthBinsTests(unittest.TestCase):
    def test_two_kinds(self):
        a = check(DEMO, True, True)
        self.assertTrue(a["comparison"] and a["larger_square_forced"])
        self.assertEqual(a["clearance_squared"], F(196, 85))
        self.assertEqual(a["contacts"], 16)
        self.assertEqual(a["degrees"], [[0, 1], [-1, 0]])
        self.assertEqual((a["cyclic_odd"], a["noncyclic"]), (1, 1))
        self.assertEqual(a["signed"], [dict(r=-1, half=-1, moment=0), dict(r=0, half=1, moment=-1)])
        catalog = a["catalog"]["squares"]
        self.assertEqual(Counter(v["kind"] for v in catalog), dict(cyclic_odd=7, noncyclic=7))
        self.assertTrue(all(v["side_squared"] > F(36, 25) for v in catalog))
        for row in a["hits"]:
            u, v, w, d = row["corners"]
            self.assertEqual(dot(sub(u, v), sub(u, v)), F(36, 25))
            self.assertEqual(_target(u, v, "H"), w)
            self.assertEqual(_target(u, v, "A"), d)

    def test_length_change(self):
        for length, count in [("1/5", 15), ("1", 15), ("8/5", 13), ("21/10", 13)]:
            r = check(dict(DEMO, length=length), compare=True)
            self.assertEqual(r["catalog"]["larger"], count)
            self.assertEqual(r["degrees"], [[0, 0], [0, 0]])
            self.assertEqual((r["cyclic_odd"], r["noncyclic"]), (1, 0))
            self.assertEqual(r["signed"], [])
        self.assertFalse(check(dict(DEMO, length="3/2"))["regular"])

    def test_inconclusive(self):
        data = json.loads((EXAMPLES/"smallturn.json").read_text())
        r = check(data, True, True)
        self.assertEqual(r["degrees"], [[1, -1], [-1, 1]])
        self.assertFalse(r["larger_square_forced"])
        self.assertTrue(r["comparison"])
        self.assertEqual(r["catalog"]["larger"], 76)
        odd, = [v for v in r["hits"] if all(u % 2 for u in v["exterior"][:2])]
        self.assertEqual(odd["exterior"], (-1, -1, 0))
        data.update(observer=[6, 4], length="36/19")
        r = check(data, compare=True)
        self.assertEqual(r["degrees"], [[2, -3], [-1, 2]])
        self.assertEqual(r["signed"], [dict(r=-1, half=1, moment=0), dict(r=0, half=-1, moment=1)])

    def test_similarity_and_point(self):
        def move(p):
            return [F(4)-F(3, 7)*p[1], F(1)+F(3, 7)*p[0]]

        a = check(DEMO)
        self.assertNotIn("catalog", a)
        for o in ([7, 10], [7, F(17, 2)]):
            r = check(dict(DEMO, observer=o))
            for k in ("signed", "noncyclic", "cyclic_odd"):
                self.assertEqual(a[k], r[k])
        scaled = dict(polygon=list(map(move, DEMO["polygon"])),
                      observer=move(DEMO["observer"]), length=F(18, 35))
        r = check(scaled, compare=True)
        self.assertEqual(a["degrees"], r["degrees"])
        self.assertEqual(a["signed"], r["signed"])

    def test_rotation_identities(self):
        for h in product(range(-2, 3), repeat=4):
            n = [[0, 0], [0, 0]]
            p, q = Counter(), Counter()
            r, s = h[0]+h[2], h[1]+h[3]
            for i in range(4):
                x, y, z = (h[(i+j) % 4] for j in range(3))
                n[x % 2][y % 2] += (-1)**i
                p[x+z] += (-1)**i
                q[x+z] += y*(-1)**i
            self.assertEqual(n[0][0], n[1][1])
            self.assertEqual(n[1][1] % 2, (r*s) % 2)
            self.assertEqual(sum(n[0]) % 2, (r+s) % 2)
            for k in {r, s}:
                self.assertEqual(p[k], 2*((k == r)-(k == s)))
                self.assertEqual(q[k], s*(k == r)-r*(k == s))

    def test_validation_and_families(self):
        r = check(dict(polygon=[[0, 0], [8, 0], [8, 8], [0, 8]],
                       observer=[4, 4], length=4), compare=True)
        self.assertIsNone(r["comparison"])
        self.assertTrue(r["larger_square_forced"])
        for kw in [dict(observer=[0, 0]), dict(length=0), dict(length="11/5"),
                   dict(length=True), dict(polygon=DEMO["polygon"][::-1])]:
            with self.assertRaises(ValueError):
                check(dict(DEMO, **kw))


if __name__ == "__main__":
    unittest.main()
