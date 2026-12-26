"""Exact topology regressions for Jordan polygons."""

from fractions import Fraction as Q
import json
from pathlib import Path
import subprocess
import sys
import unittest

from components import components
from search import search


SQUARE = [[0,0],[1,0],[1,1],[0,1]]
RECTANGLE = [[0,0],[3,0],[3,1],[0,1]]
TRIANGLE = [[0,0],[4,0],[0,3]]
ARROWHEAD = [[-1,0],[0,6],[1,0],[0,12]]
OCTAGON = [[8,0],[10,0],[7,7],[5,5],[0,4],[0,2],[2,-2],[4,-4]]


class ComponentTests(unittest.TestCase):
    def analyze(self, polygon):
        result = components({"polygon": polygon}, graph=True)
        n = len(polygon)
        counts = result["counts"]
        self.assertEqual(counts["combinations"], n**4)
        self.assertEqual(counts["linear_systems"] + counts["interval_rejected"], n**4)
        self.assertEqual(counts["linear_systems"],
                         counts["infeasible"] + counts["collapsed_only"] + counts["positive_cells"])
        self.assertEqual(len(result["cells"]), counts["positive_cells"])
        records = result["components"]
        nodes = result["vertices"]
        times = [tuple(map(Q, v["times"])) for v in nodes]
        label = {t: v["component"] for t, v in zip(times, nodes)}
        self.assertEqual(len(label), counts["vertices"])
        self.assertEqual(sorted(i for orbit in result["R_orbits"] for i in orbit), list(range(len(records))))
        for t in times:
            self.assertTrue(all(0 <= a < n for a in t))
            self.assertEqual(records[label[t]]["R"], label[t[1:]+t[:1]])
        for cell in result["cells"]:
            ids = cell["vertices"]
            self.assertEqual(len({nodes[i]["component"] for i in ids}), 1)
            # Test all actual corners plus the barycentre, which is inside the cell.
            lifts = []
            for i, first in zip(ids, cell["first_time_lifts"]):
                lifted = tuple(a if a >= j else a+n for a,j in zip(times[i], cell["segments"]))
                self.assertEqual(lifted[0], Q(first))
                self.assertTrue(all(j <= a <= j+1 for a,j in zip(lifted, cell["segments"])))
                lifts.append(lifted)
            centre = tuple(sum(coord)/len(lifts) for coord in zip(*lifts))
            for t in lifts + [centre]:
                points = []
                for a in t:
                    i, f = int(a)%n, a%1
                    points.append(tuple((1-f)*Q(u)+f*Q(v) for u,v in
                                        zip(polygon[i], polygon[(i+1)%n])))
                x,z,y,w = points
                u, v = z[0]-x[0], z[1]-x[1]
                self.assertNotEqual((u,v), (0,0))
                self.assertEqual(y, (z[0]-v,z[1]+u))
                self.assertEqual(w, (x[0]-v,x[1]+u))
        return result

    def test_square_crosses_seam(self):
        r = self.analyze(SQUARE)
        self.assertEqual(r["R_orbits"], [[0]])
        c, = r["components"]
        self.assertTrue(c["separates"] and c["half_turn_invariant"])
        self.assertEqual((c["vertex_count"], c["winding_gcd"], c["dimension"]), (4,1,1))
        self.assertEqual(c["traversal_order"], "XZYW")
        self.assertIn(["3","4"], [cell["first_time_lifts"] for cell in r["cells"]])

    def test_rectangle_intervals(self):
        r = self.analyze(RECTANGLE)
        self.assertEqual(r["R_orbits"], [[0,1,2,3]])
        for c in r["components"]:
            self.assertEqual((c["vertex_count"], c["dimension"]), (2,1))
            self.assertFalse(c["separates"] or c["half_turn_invariant"] or c["isolated"])

    def test_finite_agrees_with_original_solver(self):
        for p, expected in ((TRIANGLE, 2), (ARROWHEAD, 7)):
            r = self.analyze(p)
            self.assertEqual(r["counts"]["components"], 4*expected)
            self.assertEqual(r["counts"]["unlabeled_components"], expected)
            self.assertTrue(all(c["isolated"] and c["dimension"] == 0 and not c["separates"]
                                for c in r["components"]))
            original = search({"xy": p})
            self.assertTrue(original["finite_list_complete"])
            def key(square):
                return frozenset(tuple(pt) for pt in square["vertices"].values())
            self.assertEqual({key(c["sample"]) for c in r["components"]},
                             {key(s) for s in original["squares"]})

    def test_two_parameter_cells(self):
        r = self.analyze(OCTAGON)
        self.assertEqual(len(r["components"]), 4)
        self.assertTrue(all(c["dimension"] == 2 and c["vertex_count"] == 4
                            and not c["separates"] for c in r["components"]))
        self.assertEqual(sum(len(c["vertices"]) == 4 for c in r["cells"]), 4)

    def test_collinear_subdivision_orientation_and_symmetry(self):
        p = [[0,0],[1,0],[2,0],[2,2],[0,2]]
        r = self.analyze(p[::-1])
        self.assertEqual(r["polygon_orientation"], "cw")
        c, = r["components"]
        self.assertEqual((c["traversal_order"],c["winding_gcd"],c["vertex_count"]), ("XWYZ",1,8))
        star = [[3,0],[1,1],[0,3],[-1,1],[-3,0],[-1,-1],[0,-3],[1,-1]]
        c, = self.analyze(star)["components"]
        self.assertTrue(c["separates"] and c["half_turn_invariant"])

    def test_closure_and_exact_arithmetic(self):
        original = components({"xy": TRIANGLE})
        self.assertEqual(original, components({"polygon": TRIANGLE+[["0/3","0.000"]]}))
        small = [[0,0],["1e-40",0],["1e-40","1e-40"],[0,"1e-40"]]
        c, = self.analyze(small)["components"]
        self.assertEqual(Q(c["sample"]["side_squared"]), Q(1,10**80))

    def test_reject_non_jordan(self):
        for p in (
            [[0,0],[1,1],[0,1],[1,0]],                          # crossing
            [[0,0],[4,0],[2,0],[2,2]],                          # adjacent overlap
            [[0,0],[4,0],[4,2],[1,0]],                          # overlap at the seam
            [[0,0],[4,0],[4,2],[2,0],[0,2]],                    # T junction
            [[0,0],[4,0],[4,1],[3,0],[1,0],[0,1]],              # collinear overlap
            [[0,0],[1,0],[2,0]],                                # zero area
            SQUARE + [SQUARE[0], SQUARE[0]],                    # repeated closure
            SQUARE + [SQUARE[1]], SQUARE[:2], [], [[1,0], [True,1], [0,0]],
        ):
            with self.subTest(p=p), self.assertRaises(ValueError):
                components({"polygon": p})
        for data in ({}, None, {"polygon":SQUARE,"xy":SQUARE}, {"xy":SQUARE,"Q":TRIANGLE}):
            with self.assertRaises(ValueError):
                components(data)

    def test_budget_and_stdin(self):
        with self.assertRaisesRegex(ValueError, "256 segment combinations"):
            components({"xy":SQUARE}, max_cases=255)
        command = [sys.executable, "-B", str(Path(__file__).with_name("components.py")), "-"]
        p = subprocess.run(command, input=json.dumps({"xy":SQUARE}), capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        report = json.loads(p.stdout)
        self.assertNotIn("cells", report)
        self.assertEqual(report, components({"polygon":SQUARE}, max_cases=256))


if __name__ == "__main__":
    unittest.main()
