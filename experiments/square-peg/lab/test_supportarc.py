"""Rational controls for unsupported vertices, Proof draft A61 / L84."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from supportarc import supportarc


HERE = Path(__file__).resolve().parent


def example():
    return json.loads((HERE/"examples"/"supportarc.json").read_text(encoding="utf-8"))


def point(z):
    return tuple(map(F, z))


def area(poly, j, z):
    x, y = poly[j]
    u, v = poly[(j+1) % len(poly)]
    return (u-x)*(z[1]-y)-(v-y)*(z[0]-x)


def square_points(t, e, case):
    d = t[0]-e[0], t[1]-e[1]
    r = -d[1], d[0]
    if case == "opposite":
        middle = tuple((x+y)/2 for x, y in zip(e, t))
        return {name: tuple(a+s*b/2 for a, b in zip(middle, r))
                for name, s in (("U", 1), ("V", -1))}
    s = 1 if case == "adjacent_plus" else -1
    return {name: tuple(a+s*b for a, b in zip(p, r))
            for name, p in (("U", t), ("V", e))}


class SupportArcTests(unittest.TestCase):
    def verify(self, result):
        k = list(map(point, result["K"]))
        for arc in result["arcs"]:
            p = list(map(point, arc["P"]))
            for case, row in arc["tests"].items():
                if row["feasible"]:
                    self.assertEqual(list(map(lambda v: point(v["T"]), row["witnesses"])), k)
                    for sample in row["witnesses"]:
                        t, e = point(sample["T"]), point(sample["E"])
                        for i in range(len(p)):
                            self.assertGreaterEqual(area(p, i, e), 0)
                        for name, z in square_points(t, e, case).items():
                            self.assertEqual(z, point(sample[name]))
                            for i in range(len(k)):
                                self.assertGreaterEqual(area(k, i, z), 0)
                else:
                    t = point(row["T"])
                    self.assertEqual(t, k[row["obstructed_vertex"]])
                    # Independently evaluate every cited original half-plane
                    # at three affinely independent choices of E.
                    for e in ((F(0), F(0)), (F(1), F(0)), (F(0), F(1))):
                        points = dict(E=e, **square_points(t, e, case))
                        total = 0
                        for term in row["certificate"]:
                            w = F(term["weight"])
                            self.assertGreater(w, 0)
                            label = term["point"]
                            value = area(p if label == "E" else k, term["edge"], points[label])
                            a, b, c = map(F, term["coefficients"])
                            self.assertEqual(value, a*e[0]+b*e[1]+c)
                            total += w*value
                        self.assertEqual(total, -1)

    def test_face_subdivisions_and_certificates(self):
        r = supportarc(example())
        self.assertEqual(r["support_vertices"], [0, 1, 3, 4, 5, 6, 7, 9, 10])
        self.assertEqual([a["indices"] for a in r["arcs"]], [[1, 2, 3], [7, 8, 9]])
        self.assertEqual(r["survivors"], [dict(arc=1, case="opposite")])
        self.assertFalse(r["all_excluded"])
        self.verify(r)

    def test_large_but_infeasible(self):
        d = example()
        d["polygon"][8] = [5, 6]
        r = supportarc(d)
        self.assertTrue(r["all_excluded"])
        self.assertFalse(r["survivors"])
        self.verify(r)

    def test_exact_threshold(self):
        d = example()
        d["polygon"][8] = [5, 5]
        self.assertFalse(supportarc(d)["all_excluded"])
        d["polygon"][8] = [5, "5.0000000000000000000001"]
        r = supportarc(d)
        self.assertTrue(r["all_excluded"])
        self.verify(r)

    def test_independent_adjacent_signs(self):
        poly = [[-2, 2], [3, 0], [3, 9], [7, 9], [7, 0],
                [10, 3], [10, 7], [7, 10], [3, 10], [0, 7]]
        for s, name in ((1, "adjacent_minus"), (-1, "adjacent_plus")):
            reflected = [[x, s*y] for x, y in poly]
            r = supportarc(dict(polygon=reflected))
            self.assertEqual([c["case"] for c in r["survivors"]], [name, "opposite"])
            self.verify(r)

    def test_wrap_and_rational_scale(self):
        poly = example()["polygon"]
        xy = [[str(F(x, 7)), str(F(y, 7))] for x, y in poly[2:]+poly[:2]]
        r = supportarc(dict(xy=xy+[xy[0]]))
        self.assertEqual(r["arcs"][-1]["indices"], [10, 0, 1])
        self.assertEqual(r["survivors"], [dict(arc=0, case="opposite")])
        self.verify(r)

    def test_convex_polygon(self):
        r = supportarc(dict(polygon=[[0, 0], [1, 0], [2, 0], [2, 2], [0, 2]]))
        self.assertTrue(r["all_excluded"])
        self.assertFalse(r["arcs"])
        self.assertEqual(r["support_vertices"], list(range(5)))

    def test_invalid_inputs(self):
        for poly in ([[0, 0], [2, 2], [0, 2], [2, 0]],
                     [[0, 0], [2, 0], [1, 0], [0, 2]], [[0, 0], [1, 0]]):
            with self.assertRaises(ValueError):
                supportarc(dict(polygon=poly))

    def test_stdin(self):
        result = subprocess.run([sys.executable, str(HERE/"supportarc.py"), "-"],
                                input=json.dumps(example()), text=True,
                                capture_output=True, check=True)
        self.assertEqual(json.loads(result.stdout), supportarc(example()))


if __name__ == "__main__":
    unittest.main()
