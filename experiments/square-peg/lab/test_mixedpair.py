"""Proof draft A122 / L145. Signed counts on two nested polygons."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from mixedpair import check


EXAMPLES = Path(__file__).parent/"examples"
DEMO = json.loads((EXAMPLES/"mixedpair.json").read_text())


class MixedPairTests(unittest.TestCase):
    def test_signs_and_multiplicities(self):
        r = check(DEMO, True)
        self.assertEqual(r["status"], "Proof draft")
        expected = dict(side=([[-2, 1], [1, 0]], 8), diagonal=([[-1, 1], [1, -1]], 2),
                        outer_three=([[0, -1], [0, 1]], 8), inner_three=([[0, -1], [0, 1]], 12))
        for key, (table, count) in expected.items():
            v = r[key]
            self.assertTrue(v["certified"] and v["regular"])
            self.assertEqual(v["degrees"], table)
            self.assertEqual(v["geometric_squares"], count)
            self.assertEqual(len(v["cells"]), count*(2 if key == "diagonal" else 1))
        self.assertEqual(r["side"]["windings"], (1, 1))
        self.assertEqual(r["side"]["long_outer_good"], 1)
        self.assertEqual(r["side"]["long_outer_other"], 0)
        self.assertEqual(r["outer_three"]["long_AB_good"], 1)
        self.assertEqual(r["outer_three"]["long_AC_bad"], 0)

    def test_exterior(self):
        r = check(DEMO)
        self.assertEqual(r["side"]["exterior"]["degrees"], [[-1, -1], [0, 0]])
        self.assertEqual(r["inner_three"]["exterior"]["degrees"], [[1, -1], [-1, 1]])
        wide = check(dict(DEMO, reference=[800, 200]))
        self.assertEqual(wide["side"]["exterior"]["degrees"], [[-2, 0], [0, 0]])
        self.assertEqual(wide["inner_three"]["exterior"]["degrees"], [[0, 0], [1, -1]])
        on_cut = check(dict(DEMO, reference=["59480/103", "21330/103"]))["side"]
        self.assertTrue(on_cut["certified"])
        self.assertFalse(on_cut["exterior"]["certified"])
        self.assertIn("antipodal", on_cut["exterior"]["reason"])
        with self.assertRaises(ValueError):
            check(dict(DEMO, reference=[0, 0]))

    def test_order_and_exterior_formulas(self):
        # Each column corresponds to one rooted chronological order in A122.
        orders = "ABCD ABDC ACBD ACDB ADBC ADCB".split()
        for column, order in enumerate(orders):
            counts = [0]*4
            for offset in range(4):
                t = [order.index("ABCD"[(i+offset) % 4]) for i in range(4)]
                x = [int(t[i] > t[(i+1) % 4]) for i in range(4)]
                z = [int(t[i] > t[(i+2) % 4]) for i in range(4)]
                sign = (-1)**sum(u > v for j, v in enumerate(t) for u in t[:j])
                for k, sector in enumerate([(0, 0), (1, 1), (1, 0)]):
                    if (x[0], x[2]) == sector:
                        counts[k] += sign
                if (z[0], z[1]) == (0, 0):
                    counts[3] += sign
                if x[0] == x[2]:
                    self.assertEqual((x[0]-z[0]+x[2]-z[2]) % 2, 1)
                for mask in range(16):
                    values = [(mask >> i) % 2 for i in range(4)]
                    h = [(v+x[i]+x[i-1]-1) % 2 for i, v in enumerate(values)]
                    a, b = [(values[i]+values[i+2]+sum(x)) % 2 for i in (0, 1)]
                    pairs = list(zip(h, h[1:]+h[:1]))
                    for i in range(2):
                        for j in range(2):
                            self.assertEqual(pairs.count((i, j)) % 2,
                                             (a*b+(i != j)*(a+b)) % 2)
            rows = [[2, 0, -2, 2, 0, 0], [0, 0, 2, -2, 0, 2],
                    [-1, 0, 0, 0, 0, -1], [1, -1, -1, -1, -1, 1]]
            self.assertEqual(counts, [r[column] for r in rows])


    def test_recut(self):
        r = check(dict(DEMO, side_cuts=["1/3", "2/3"]))
        self.assertEqual(r["side"]["degrees"], [[-2, 2], [0, 0]])
        self.assertEqual(r["side"]["windings"], (0, 2))
        self.assertEqual(r["side"]["geometric_squares"], 8)
        r = check(dict(DEMO, side_cuts=["233633/616710", "1/2"]))
        self.assertFalse(r["side"]["certified"])
        self.assertIn("gap cut", r["side"]["reason"])
        self.assertTrue(r["diagonal"]["certified"])

    def test_vertex_and_seam(self):
        outer = DEMO["outer"]+[["3094260/20557", "2380200/20557"]]
        for path in (outer, outer[-1:]+outer[:-1]):
            r = check(dict(DEMO, outer=path), True)["side"]
            self.assertFalse(r["regular"] or r["families"])
            self.assertEqual(r["degrees"], [[-2, 1], [1, 0]])
            self.assertEqual(r["windings"], (1, 1))
            self.assertEqual(len(r["cells"]), 9)
            self.assertEqual(sum(abs(c["degree"]) for c in r["cells"]), 8)
            self.assertNotIn("geometric_squares", r)

    def test_singular_family(self):
        r = check(dict(outer=[[0, 0], [20, 0], [20, 20], [0, 20]],
                       reference=[10, 10], inner=[[6, 6], [14, 6], [14, 14], [6, 14]]))
        self.assertTrue(r["side"]["families"])
        self.assertFalse(r["side"]["exterior"]["certified"])
        self.assertEqual(r["side"]["degrees"], [[4, -4], [0, 0]])
        self.assertEqual(r["side"]["windings"], (0, -4))
        self.assertEqual(r["diagonal"]["geometric_squares"], 0)

    def test_nonzero_angle_defects(self):
        data = json.loads((EXAMPLES/"levelgap.json").read_text())
        # Trisect the first outer edge to move the clock cut.
        data["outer"][1:1] = [["-67/50", "141/100"], ["-117/50", "-7/5"]]
        r = check(data)
        self.assertEqual(r["side"]["windings"], (0, 1))
        self.assertEqual(r["side"]["long_outer_good"], -1)
        self.assertEqual(r["side"]["long_outer_other"], 1)
        self.assertEqual(r["outer_three"]["long_AB_good"], -1)
        self.assertEqual(r["outer_three"]["long_AC_bad"], 1)
        self.assertEqual(r["inner_three"]["long_AB"], 0)

    def test_validation_and_common_scale(self):
        scaled = {k: [[F(3*y, 7), 2-F(3*x, 7)] for x, y in DEMO[k]]
                  for k in ("outer", "inner")}
        scaled["reference"] = [F(480, 7), 2-F(1380, 7)]
        self.assertEqual(check(scaled), check(DEMO))
        for row in (dict(outer=DEMO["outer"][::-1]), dict(inner=DEMO["outer"]),
                    dict(inner=DEMO["outer"], outer=DEMO["inner"]), dict(side_cuts=[0, 1]),
                    dict(inner=[[0, 0], [200, 40], [80, 100]])):
            with self.assertRaises(ValueError):
                check(dict(DEMO, **row))


if __name__ == "__main__":
    unittest.main()
