"""A41 / L64. Status: Proof draft. Check exact labelled families and winding witnesses."""
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from components import components
from lifts import check


HERE = Path(__file__).resolve().parent
EXAMPLE = json.loads((HERE / "examples/lifts.json").read_text(encoding="utf-8"))
BOX = [[0, 0], [1, 0], [1, 1], [0, 1]]


def position(polygon, t):
    u = F(t) % len(polygon)
    i = int(u)
    a, b = polygon[i], polygon[(i+1) % len(polygon)]
    return tuple(F(x)+(u-i)*(F(y)-F(x)) for x, y in zip(a, b))


class LiftTests(unittest.TestCase):
    def assert_square(self, polygon, times):
        a, b, c, d = (position(polygon, t) for t in times)
        self.assertEqual(len({a, b, c, d}), 4)
        side2 = sum((x-y)**2 for x, y in zip(a, b))
        for p, q, factor in ((b, c, 1), (c, d, 1), (d, a, 1), (a, c, 2), (b, d, 2)):
            self.assertEqual(sum((x-y)**2 for x, y in zip(p, q)), factor*side2)
        self.assertGreater((b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0]), 0)

    def assert_witness(self, polygon, loop):
        walk = loop["lifted_times"]
        self.assertNotEqual(loop["winding"], 0)
        for x, y in zip(walk[0], walk[-1]):
            self.assertEqual(y-x, len(polygon)*loop["winding"])
        for a, b in pairwise(walk):
            # Each lifted segment stays in one closed unit box.
            for x, y in zip(a, b):
                self.assertLessEqual(max(x, y), min(x, y)//1+1)
            self.assert_square(polygon, a)
            self.assert_square(polygon, [(x+y)/2 for x, y in zip(a, b)])

    def assert_potentials(self, report):
        self.assertTrue(report["certified"])
        n = report["edges"]
        vertices = report["vertices"]
        for piece in report["polytopes"]:
            shifts = set()
            for i in piece["vertices"]:
                v = vertices[i]
                local = [x if x >= j else x+n for x, j in zip(v["times"], piece["edges"])]
                for x, j in zip(local, piece["edges"]):
                    self.assertTrue(j <= x <= j+1)
                shifts.add(v["tree_shift"]-local[0]//n)
            self.assertEqual(len(shifts), 1)

    def assert_components(self, data, result):
        old = components(data)
        def groups(report):
            return sorted((c["vertex_count"], c["winding_gcd"]) for c in report["components"])
        self.assertEqual(groups(old), groups(result))
        self.assertTrue(all(c["winding_gcd"] in (0, 1) for c in result["components"]))

    def test_two_dimensional_nonconvex_family(self):
        report = check(EXAMPLE, details=True)
        self.assert_components(EXAMPLE, report)
        self.assert_potentials(report)
        for i in range(4):
            times = [v["times"][0]+8*v["tree_shift"] for v in report["vertices"]
                     if v["component"] == i]
            self.assertEqual((min(times), max(times)), (2*i, 2*i+1))
        poly = EXAMPLE["polygon"]
        for (x, y), (u, v) in pairwise(poly+poly[:1]):
            self.assertGreater((u-x)*(1-y)-(v-y)*(2-x), 0)
        self.assertEqual(report["counts"]["vertices"], 32)
        self.assertEqual(report["counts"]["components"], 4)
        self.assertEqual([c["vertex_count"] for c in report["components"]], [8]*4)
        cell = next(p for p in report["polytopes"] if p["edges"] == (0, 2, 4, 6))
        corners = [report["vertices"][i]["times"] for i in cell["vertices"]]
        polygon = EXAMPLE["polygon"]
        xy = {(position(polygon, t[0])[0], position(polygon, t[2])[1]) for t in corners}
        self.assertEqual(xy, {(10, 4), (10, 8), (12, 2), (12, 10),
                              (16, 2), (16, 10), (18, 4), (18, 8)})
        self.assert_square(polygon, [sum(values)/len(corners) for values in zip(*corners)])
        for v in report["vertices"]:
            self.assert_square(polygon, v["times"])

    def test_square_both_orientations_and_subdivision(self):
        for poly in (BOX, BOX[::-1], [BOX[0], ["1/3", 0]]+BOX[1:]):
            r = check({"xy": poly+[[str(x) for x in poly[0]]]})
            self.assert_components({"polygon": poly}, r)
            self.assertFalse(r["certified"])
            self.assertEqual(r["counts"]["winding_components"], 1)
            self.assertEqual(r["components"][0]["winding_gcd"], 1)
            self.assert_witness(poly, r["components"][0]["loop"])

    def test_rotational_nonconvex_polygon(self):
        plus = [[-1, -3], [1, -3], [1, -1], [3, -1], [3, 1], [1, 1],
                [1, 3], [-1, 3], [-1, 1], [-3, 1], [-3, -1], [-1, -1]]
        r = check({"polygon": plus})
        self.assert_components({"polygon": plus}, r)
        self.assertEqual(r["counts"]["components"], 33)
        self.assertEqual(r["counts"]["winding_components"], 1)
        self.assertEqual(sum(c["vertex_count"] == 1 for c in r["components"]), 32)
        self.assert_witness(plus, next(c["loop"] for c in r["components"] if c["loop"]))

    def test_two_corners_on_one_edge(self):
        r = check({"polygon": [[0, 0], [4, 0], [4, 2], [0, 2]]}, details=True)
        self.assert_potentials(r)
        families = [p for p in r["polytopes"] if len(p["vertices"]) > 1]
        self.assertEqual(len(families), 4)
        self.assertTrue(all(len(set(p["edges"])) == 2 for p in families))
        self.assertEqual(r["counts"]["components"], 4)

    def test_consistent_component_crossing_seam(self):
        notch = [[0, 0], [4, 0], [4, 4], [3, 4], [3, 3], [1, 3], [1, 4], [0, 4]]
        r = check({"polygon": notch}, details=True)
        self.assert_potentials(r)
        self.assertTrue(any(v["tree_shift"] for v in r["vertices"]))
        for i in range(1, len(notch)):
            moved = check({"polygon": notch[i:]+notch[:i]})
            self.assertTrue(moved["certified"])
            self.assertEqual(moved["counts"]["components"], r["counts"]["components"])

    def test_isolated_triangle_squares_and_pruning(self):
        triangle = {"polygon": [[0, 0], [4, 0], [0, 3]]}
        r = check(triangle, details=True)
        self.assert_potentials(r)
        self.assertEqual(r["counts"]["components"], 8)
        self.assertEqual(r["counts"]["family_polytopes"], 0)
        self.assertGreater(r["counts"]["collapsed_only"], 0)
        for data in (triangle, EXAMPLE, {"polygon": BOX}):
            with patch("search._candidates", side_effect=lambda groups, stats: product(*groups)):
                exhaustive = check(data, details=True)
            pruned = check(data, details=True)
            def canonical(report):
                # The two traversals assign vertex and component IDs in different orders.
                cells = {p["edges"]: {report["vertices"][i]["times"] for i in p["vertices"]}
                         for p in report["polytopes"]}
                groups = sorted((c["vertex_count"], c["winding_gcd"]) for c in report["components"])
                return cells, groups

            self.assertEqual(canonical(pruned), canonical(exhaustive))

    def test_tiny_break_in_symmetry(self):
        x = "1.0000000000000000000000001"
        r = check({"polygon": [[0, 0], [x, 0], [x, 1], [0, 1]]})
        self.assertTrue(r["certified"])
        self.assertEqual(r["counts"]["family_polytopes"], 4)

    def test_malformed_and_budget(self):
        for d in (None, {}, {"polygon": []}, {"polygon": BOX, "xy": BOX},
                  {"polygon": BOX[:2]}, {"polygon": [[0, 0], [1, 0], [2, 0]]},
                  {"polygon": [[0, 0], [2, 2], [2, 0], [0, 2]]},
                  {"polygon": [[0, 0], [1, 0], [0, "1/0"]]}):
            with self.subTest(d=d), self.assertRaises(ValueError):
                check(d)
        with self.assertRaisesRegex(ValueError, "4096 segment combinations"):
            check(EXAMPLE, max_cases=4095)

    def test_cli(self):
        for d, code in ((EXAMPLE, 0), ({"polygon": BOX}, 1), ({}, 2)):
            p = subprocess.run([sys.executable, "-B", str(HERE / "lifts.py"), "-", "--details"],
                               input=json.dumps(d), text=True, capture_output=True)
            self.assertEqual(p.returncode, code, p.stderr)
            if code != 2:
                r = json.loads(p.stdout)
                self.assertEqual(r["status"], "Proof draft")
                self.assertEqual(r["certified"], code == 0)
                self.assertIn("polytopes", r)


if __name__ == "__main__":
    unittest.main()
