"""Proof draft A124 / L147. Exact scale bounds on local triples."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from endpoint import point
from sharparc import _sq, _sweep, check


EXAMPLES = json.loads((Path(__file__).parent/"examples"/"sharparc.json").read_text())
TRAP, TURN = EXAMPLES["trapezoid"], EXAMPLES["sweep"]


class SharpArcTests(unittest.TestCase):
    def verify(self, result):
        u, v, w = result["triple"]
        s2 = result["side_squared"]
        k2 = result["factor_squared"]
        b2 = _sq(u, w)
        m2 = max(_sq(u, v), _sq(v, w))
        self.assertEqual(b2, result["base_squared"])
        self.assertEqual(m2, result["longer_leg_squared"])
        self.assertLess(2*b2, m2)
        self.assertLessEqual(m2, k2*b2)
        self.assertLessEqual(s2, m2)
        self.assertLessEqual(k2*b2, 2*k2*(k2-1)*s2)

    def test_trapezoid(self):
        r = check(TRAP)
        self.verify(r)
        self.assertEqual(r["kind"], "trapezoid")
        self.assertEqual(r["exterior"], (-1, -1))
        self.assertEqual(r["X"], (25, 100))
        self.assertEqual(r["ratio_squared"], F(8192, 3809))
        p = TRAP["polygon"]
        r = check(dict(TRAP, polygon=[[2, 100]]+p[1:]))
        self.verify(r)
        self.assertEqual(r["triple"][0], (2, 100))

    def test_turn(self):
        r = check(TURN)
        self.verify(r)
        self.assertEqual(r["kind"], "sweep")
        self.assertEqual(r["exterior"], (-3, 1))
        self.assertEqual((r["pole"], r["path"], r["winding"]), ("A", "BC", -2))
        self.assertEqual(r["opposite"], (-16, 0))
        self.assertEqual(r["ratio_squared"], F(160000, 73817))

    def test_seam_and_narrow_bands(self):
        for data in (TRAP, TURN):
            p = data["polygon"]
            for cut in (0, 1, 3, len(p)-2):
                q = dict(data, polygon=p[cut:]+p[:cut], start=-cut,
                         abc=[v-cut for v in data["abc"]])
                self.assertEqual(check(q)["triple"], check(data)["triple"])
                for n in (4, 100, 10**9):
                    self.verify(check(dict(q, factor_squared=2+F(1, n))))

    def test_all_ray_positions(self):
        f, y, z = map(point, [(0, 0), (1, 0), (0, 1)])
        for r, branch in [(F(1, 8), "trim"), (F(2, 3), "near"), (F(1), "near"),
                          (F(11, 10), "near"), (F(6, 5), "far"), (F(10), "far")]:
            path = list(map(point, [y, (1, -1), (-r, -1), (-r, 1), z]))
            k2 = F(221, 100) if r == F(11, 10) else F(9, 4)
            (u, v, w), p, case = _sweep(f, path, [f, y], F(1), k2)
            self.assertEqual(case, branch)
            self.assertEqual(p, (-r, 0))
            m2, b2 = max(_sq(u, v), _sq(v, w)), _sq(u, w)
            self.assertTrue(1 <= m2 <= k2*b2 <= 2*k2*(k2-1))
            self.assertGreater(m2, 2*b2)

    def test_similarity(self):
        def move(t):
            x, y = t
            return [3-2*y, 10+2*x]
        for case in (TRAP, TURN):
            r = check(dict(case, polygon=list(map(move, case["polygon"])),
                           observer=move(case["observer"]), axis=[1, 0]))
            self.verify(r)
            self.assertEqual(r["ratio_squared"], check(case)["ratio_squared"])

    def test_invalid(self):
        for changes in (dict(axis=[0, 1]), dict(abc=[1, 2, 3]), dict(start=2),
                        dict(observer=[0, 0]), dict(factor_squared=2),
                        dict(factor_squared=3), dict(polygon=TRAP["polygon"][::-1])):
            with self.assertRaises(ValueError):
                check(dict(TRAP, **changes))


if __name__ == "__main__":
    unittest.main()
