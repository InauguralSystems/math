"""Regression tests for both uniform-tube certificates."""
from fractions import Fraction as F
import itertools
import json
import unittest
from pathlib import Path

import directional as d
import persistence as p


BOX = json.loads((Path(__file__).parent/"examples"/"box.json").read_text())


class Directions(unittest.TestCase):
    def test_closed_sectors(self):
        data = dict(BOX, error="1/5")
        self.assertEqual(d.check(data, depth=0)["status"], "inconclusive")
        result = d.check(data, include_sectors=True)
        self.assertEqual(result["side_squared_at_least"], "9/50")
        for q in range(4):
            intervals = []
            for s in result["sectors"]:
                if s["quarter_turns"] != q:
                    continue
                a, b, c, e = [F(s[key]) for key in ("lower_a","upper_b","upper_c","lower_d")]
                self.assertTrue(b <= a+e or c <= a+2*e)
                intervals.append(tuple(map(F, s["slopes"])))
            edge = -1
            for lo, hi in sorted(intervals):
                self.assertEqual(lo, edge)
                self.assertLess(lo, hi)
                edge = hi
            self.assertEqual(edge, 1)

    def test_winding(self):
        for k in (1, 2, 3):
            result = d.check(dict(BOX, polygon=BOX["polygon"][::-1]*k))
            self.assertEqual(result["winding"], -k)
            self.assertEqual(result["side_squared_at_least"], "8/25")
        self.assertEqual(d.check(dict(BOX, origin=[2, 0]))["reason"], "zero winding")

    def test_spike(self):
        result = d.check({"xy": [[-1,-1],[1,-1],[9,0],[1,1],[-1,1]]})
        self.assertEqual(result["side_squared_at_least"], "2")

    def test_clearance(self):
        pts = [tuple(map(F, t)) for t in [(1,0),(0,1),(1,0)]]
        self.assertEqual(d.distance2(pts), F(1, 2))
        self.assertEqual(d.check(dict(BOX, error="1/2"))["reason"], "tube meets observer")
        self.assertEqual(d.check(dict(BOX, error="9/20"))["reason"], "unresolved sector")
        with self.assertRaises(ValueError):
            d.check(dict(BOX, error=-1))


class Persistence(unittest.TestCase):
    def test_box(self):
        result = p.certify(BOX, subdivisions=2, include_cells=True)
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["side_squared_at_least"], "8/25")
        group, = result["separated_groups"]
        self.assertTrue(group["odd"])
        self.assertEqual(group["regular_orbits"], 1)
        self.assertEqual(len(group["cells"]), group["cell_count"])
        self.assertTrue(all(c == p.canonical(c) for c in group["cells"]))

    def test_singular_reference(self):
        result = p.certify(BOX, subdivisions=2, seed=0)
        self.assertEqual(result["status"], "inconclusive")
        group, = result["separated_groups"]
        self.assertGreater(group["unresolved_cells"], 0)
        self.assertIsNone(group["odd"])

    def test_triangle(self):
        data = {"xy": [[0,0],[4,0],[0,3]], "error": "1/50"}
        result = p.certify(data, subdivisions=8)
        self.assertEqual(result["side_squared_at_least"], "2401/1250")
        self.assertEqual(sorted((g["regular_orbits"],g["odd"]) for g in result["separated_groups"]
                                if g["regular_orbits"]), [(1, True), (2, False)])

    def test_collapsed(self):
        data = {"polygon": [[0,0],[1,0],[2,0]], "error": 0}
        self.assertEqual(p.certify(data)["status"], "inconclusive")
        self.assertIsNone(p.certify(dict(BOX, error=1), subdivisions=2)["side_squared_at_least"])
        with self.assertRaises(ValueError):
            p.certify(data, subdivisions=0)
        with self.assertRaises(ValueError):
            p.certify(dict(BOX, error=-1))

    def test_cyclic_equivariance(self):
        for points in itertools.product([(5,3),(2,-1),(-3,-2)], repeat=4):
            def residual(pts):
                return tuple(map(sum, zip(*(p.term(i,v) for i,v in enumerate(pts)))))
            x,y,u,v = residual(points)
            self.assertEqual(residual(points[1:]+points[:1]), (-x,-y,v,-u))

    def test_seam_and_quotient(self):
        cells = [(0,1,2,3), p.canonical((7,1,2,3)), (0,2,4,6)]
        self.assertEqual(sorted(map(len, p.clusters(cells, 8))), [1,2])


if __name__ == "__main__":
    unittest.main()
