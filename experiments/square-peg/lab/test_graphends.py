"""Proof draft A121 / L144. Two gap certificates and controls away from collapse."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from graphends import check


DEMO = json.loads((Path(__file__).parent/"examples"/"graphends.json").read_text())


class GraphEndsTests(unittest.TestCase):
    def test_small_gaps(self):
        a = check(DEMO, True)
        self.assertEqual(a["certified_through"], dict(S=F(1, 6), D=F(53, 913344)))
        self.assertEqual(a["support_loop"], dict(regular=True, S=0, D=1))
        self.assertEqual(a["gap"], min(a["certified_through"].values()))
        self.assertEqual(a["S"]["forward_gap"]+a["D"]["forward_gap"], 1)
        for key, count in (("S", 2), ("D", 10)):
            r = a[key]
            self.assertTrue(r["regular"] and r["covered"])
            self.assertEqual((r["contacts"], r["selected"], r["degree"]), (count, 0, 0))
        for row in a["S"]["hits"]:
            self.assertEqual(row["forward"], row["from_angles"])
            self.assertEqual(row["forward"], (1, 1))
            self.assertEqual(row["complementary"], (0, 0))
            self.assertTrue(row["bad_U"])
        for row in a["D"]["hits"]:
            self.assertEqual(row["turns_pi_over_4"], (1, 1))
            u, p, q, r = row["projected"]
            self.assertLess(u[0], q[0])
            self.assertGreater(r[1], p[1])
            self.assertFalse(row["bad_P"])

    def test_empty_vs_cancelling(self):
        r = check(dict(DEMO, gap="8/29"), True)["D"]
        self.assertFalse(r["covered"])
        self.assertEqual((r["selected"], r["degree"]), (2, 0))
        hits = [v for v in r["hits"] if v["selected"]]
        self.assertEqual(sorted(v["entry"] for v in hits), [-1, 1])
        self.assertTrue(all(v["turns_pi_over_4"] == (1, -7) for v in hits))
        r = check(dict(DEMO, gap="13/29"), True)["S"]
        self.assertFalse(r["covered"])
        self.assertEqual((r["selected"], r["degree"]), (1, 1))
        hit, = [v for v in r["hits"] if v["selected"]]
        self.assertEqual((hit["forward"], hit["complementary"]), ((0, 0), (1, 1)))

    def test_interval_and_orientation(self):
        small = check(DEMO)["gap"]
        p = DEMO["polygon"]
        for polygon in [p, p[1:]+p[:1], [[2+F(3*y, 7), 5-F(3*x, 7)] for x, y in p]]:
            for gap in [small, small/11, small/1000]:
                r = check(dict(polygon=polygon, gap=gap))
                self.assertEqual(r["certified_through"]["D"], small)
                self.assertEqual((r["S"]["selected"], r["D"]["selected"]), (0, 0))
        self.assertTrue(check(dict(DEMO, gap="1/6"))["S"]["covered"])

    def test_nontransverse_and_flat(self):
        for poly in ([[0, 0], [6, 0], [6, 6], [0, 6]],
                     [[0, 0], [2, 0], [4, 0], [4, 5], [0, 5]]):
            a = check(dict(polygon=poly), True)
            self.assertFalse(a["D"]["regular"])
            self.assertNotIn("degree", a["D"])
            self.assertTrue(a["D"]["covered"])
            self.assertTrue(all(h["height"] > 0 and h["edge_gap"] > 0 for h in a["charts"]))

    def test_invalid(self):
        for gap in (True, 0, 1, "-1/10", "11/10"):
            with self.assertRaises(ValueError):
                check(dict(DEMO, gap=gap))
        with self.assertRaises(ValueError):
            check(dict(polygon=DEMO["polygon"][::-1]))


if __name__ == "__main__":
    unittest.main()
