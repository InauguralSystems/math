"""Proof draft A151. Outward translations, cyclic orders and both clock ends."""
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from endpoint import cross, dot, sub
from itinerary import _at
from sidefan import check, opposite
from sight import _Root


class SideFanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"sidefan.json").read_text())
        cls.rows = check(cls.data, True)["readings"]

    def test_five_directions(self):
        self.assertEqual([r["side"] for r in self.rows], [0, 1, 1, 2])
        self.assertEqual([[p["contacts"] for p in row["probes"]] for row in self.rows],
                         [[0]*5, [1, 3, 3, 3, 3], [7, 1, 1, 1, 3], [8, 14, 12, 8, 8]])
        for row in self.rows:
            expected = Counter()
            if row["side"]:
                expected["VSQR"] = -1
            if row["side"] == 2:
                expected["VSRQ"] = -1
            for probe in row["probes"]:
                self.assertEqual(Counter(probe["orders"]), expected)
                self.assertEqual(probe["degree"], -row["side"])

    def test_reconstruct_in_the_exact_field(self):
        poly = [tuple(map(F, p)) for p in self.data["polygon"]]
        n = len(poly)
        poly.append(poly[0])
        irrational = False
        for row in self.rows:
            for probe in row["probes"]:
                c, d = probe["direction"]
                for hit in probe["hits"]:
                    clocks = hit["clocks"]
                    t = hit["t"]
                    irrational |= isinstance(t, _Root)
                    self.assertGreater(t, 0)
                    self.assertEqual((clocks[-1]-clocks[0]) % n, row["gap"])
                    v, s, q, r = [_at(poly, f) for f in clocks]
                    w, z = sub(r, v), sub(s, v)
                    self.assertEqual(sub(q, s), w)
                    self.assertEqual(sub(q, r), z)
                    self.assertEqual(dot(w, z), c*t*dot(w, w))
                    self.assertEqual(cross(z, w), (1+d*t)*dot(w, w))
                    self.assertGreater(dot(z, z), dot(w, w))
                    self.assertEqual(hit["area"], cross(z, w))
                    self.assertGreater(hit["area"], 0)
                    if c == 0:
                        self.assertEqual(opposite(v, r, hit["area"]), (q, s))
                        self.assertEqual(opposite(q, s, hit["area"]), (v, r))
        self.assertTrue(irrational)

    def test_fixed_area_law_off_the_curve(self):
        for base in [(3, -7), (-8, 4), (0, 2), (5, 0)]:
            x, y = base
            area = F(13, 7)
            q, s = opposite((0, 0), base, area)
            self.assertEqual(opposite(q, s, area), ((0, 0), base))
            for dw in [(1, 0), (0, 1), (2, 5)]:
                self.assertEqual(cross(s, dw), area*dot(base, dw)/(x*x+y*y))
        with self.assertRaises(ValueError):
            opposite((2, 1), (2, 1), F(1))

    def test_near_both_ends(self):
        a, b = check(dict(self.data, gaps=["1/101", "605/101"]))["readings"]
        self.assertEqual([a["side"], b["side"]], [0, 0])
        self.assertEqual(sum(p["contacts"] for p in a["probes"]), 0)
        self.assertEqual(sum(p["contacts"] for p in b["probes"]), 64)

    def test_perturbed_polygons(self):
        for i in range(3):
            pts = [row.copy() for row in self.data["polygon"]]
            pts[i][0] += 1
            rows = check(dict(self.data, polygon=pts))["readings"]
            self.assertEqual([r["side"] for r in rows], [0, 1, 1, 2])

    def test_ray_rescaling(self):
        row, = check(dict(self.data, gaps=["23/10"], directions=[[0, "2/3"]]), True)["readings"]
        base = self.rows[1]["probes"][2]["hits"]
        hits = row["probes"][0]["hits"]
        self.assertEqual(len(base), len(hits))

        # Rescaling can change the radicand by a rational square.
        def canonical(x):
            if isinstance(x, _Root):
                return x.a, x.b > 0, x.b*x.b*x.d
            return x, False, 0

        for a, b in zip(base, hits):
            self.assertEqual([canonical(x) for x in a["clocks"]],
                             [canonical(x) for x in b["clocks"]])
            self.assertEqual(canonical(a["t"]), canonical(F(2, 3)*b["t"]))

    def test_reject_invalid(self):
        for opts in (dict(gaps=[]), dict(gaps=[0]), dict(gaps=[6]), dict(gaps=[True]),
                     dict(directions=[]), dict(directions=[[0, 0]]), dict(directions=[[1, -1]]),
                     dict(directions=[["1/0", 0]]), dict(directions=[[1]])):
            with self.assertRaises(ValueError):
                check(dict(self.data, **opts))


if __name__ == "__main__":
    unittest.main()
