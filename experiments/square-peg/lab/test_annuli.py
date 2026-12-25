import cmath
from fractions import Fraction as F
import json
import math
from pathlib import Path
from random import Random
import unittest

import annuli
import search


def example(name):
    return json.loads((Path(__file__).parent / "examples" / (name+".json")).read_text(),
                      parse_float=F)


class AnnuliTests(unittest.TestCase):
    def test_lift(self):
        path = [(1, 0), (0, 1), (-1, 0), (0, -1)]*6 + [(1, 0), (0, 1)]
        for p in [path, path[::-1], path+path[::-1]]:
            self.assertEqual(annuli.twelfths(annuli.span(p)), 75)
        self.assertEqual(annuli.twelfths(annuli.span([(1, -1), (2, 2)])), 3)

    def test_exact_thresholds(self):
        # Bracket sqrt(3) at a separation smaller than a float ulp.
        p, q = 2, 1
        for _ in range(30):
            p, q = 2*p+3*q, p+2*q
        self.assertEqual(p*p-3*q*q, 1)
        self.assertEqual(annuli.twelfths((1, (q, p))), 14)
        self.assertEqual(annuli.twelfths((1, (q, p-1))), 13)
        self.assertEqual(annuli.twelfths((0, (-q, -p))), 8)

    def test_lift_numerical_control(self):
        rng = Random(137)
        for _ in range(300):
            path = [(rng.randrange(-100, 101), rng.randrange(-100, 101)) for _ in range(25)]
            if any(annuli.det(p, q) == 0 for p, q in zip(path, path[1:])):
                continue
            z = [complex(*v) for v in path]
            angles = [0]
            for a, b in zip(z, z[1:]):
                angles.append(angles[-1]+cmath.phase(b/a)/math.tau)
            approx = 12*(max(angles)-min(angles))
            if abs(approx-round(approx)) > 1e-9:
                self.assertEqual(annuli.twelfths(annuli.span(path)), math.floor(approx))

    def test_segment_minimum(self):
        data = example("winding")
        data["P"][1] = [-data["P"][0][0], 0]
        self.assertIn("P leaves the middle band", annuli.check(data)["failed"])

    def test_exact_witnesses(self):
        for name, count in [("winding", 8), ("transverse", 4)]:
            data = example(name)
            report = annuli.check(data)
            self.assertEqual(report["status"], "conditions_met")
            result = search.search(data, either_order=True)
            self.assertEqual(result["counts"]["unique_witnesses"], count)
            self.assertTrue(result["finite_list_complete"])
            for witness in result["squares"]:
                z = [tuple(map(F, witness["vertices"][key])) for key in "XZYW"]
                s = F(witness["side_squared"])
                self.assertGreater(s, F(report["side_strictly_greater_than"])**2)
                for i, p in enumerate(z):
                    for j in (1, 2):
                        self.assertEqual(annuli.norm2(annuli.sub(p, z[(i+j)%4])), j*s)

    def test_inconclusive_has_squares(self):
        data = example("transverse")
        data["Q"][-1] = [0, "1/20"]
        self.assertEqual(annuli.check(data)["status"], "inconclusive")
        self.assertTrue(search.search(data)["squares"])

    def test_origin_and_order(self):
        data = example("transverse")
        data["P1"], data["P2"] = data["P2"], data["P1"]
        for key in ["P1", "P2", "Q", "T"]:
            data[key] = [[x+3, 5-y] for x, y in reversed(data[key])]
        data["origin"] = [3, 5]
        self.assertEqual(annuli.check(data)["status"], "conditions_met")
        data["P2"] = data["P1"]
        self.assertEqual(annuli.check(data)["status"], "inconclusive")

    def test_opposite_sides(self):
        data = example("winding")
        data.update(mode="transverse", Q=[[0, "-1/2"], [0, "1/2"]])
        self.assertEqual(annuli.check(data)["status"], "conditions_met")
        data["T"] = [[1.4, 0], [1.6, 0]]
        self.assertEqual(annuli.check(data)["status"], "inconclusive")

    def test_bad_input(self):
        for change in [dict(r=0), dict(d=-1), dict(P=[None, [0, 0]]),
                       dict(mode="unknown"), dict(Q=[[True, 0], [0, 1]])]:
            with self.assertRaises(ValueError):
                annuli.check(example("winding") | change)
