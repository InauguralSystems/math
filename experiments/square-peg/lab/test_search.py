"""Regression tests for the exact polygonal square search."""

from fractions import Fraction
import json
from pathlib import Path
import random
import subprocess
import sys
import unittest

from search import search


HERE = Path(__file__).resolve().parent
EXAMPLE = HERE / "search-example.json"


def translation():
    return dict(P1=[[1, 1], [2, 1]], P2=[[1, -1], [2, -1]],
                Q=[[0, 0], [1, 0]], T=[[2, 0], [3, 0]])


class SearchTests(unittest.TestCase):
    def check_square(self, data, square):
        # Reconstruct the corners independently, then check all six distances.
        points = {}
        for label, path, segment, value in zip("XYZW", square["paths"],
                                              square["segments"], square["parameters"]):
            p, q = data[path][segment:segment+2]
            t = Fraction(value)
            self.assertTrue(0 <= t <= 1)
            coords = tuple((1-t)*Fraction(str(u))+t*Fraction(str(v)) for u,v in zip(p, q))
            points[label] = coords
            self.assertEqual([str(x) for x in coords], square["vertices"][label])
        side2 = Fraction(square["side_squared"])
        self.assertGreater(side2, 0)
        for i, j in ("XZ", "ZY", "YW", "WX", "XY", "ZW"):
            d2 = sum((a-b)**2 for a, b in zip(points[i], points[j]))
            self.assertEqual(d2, side2 * (2 if i+j in ("XY", "ZW") else 1))
        self.assertEqual(square["residual"], "0")

    def test_example_cli(self):
        cmd = [sys.executable, str(HERE / "search.py"), str(EXAMPLE)]
        report = json.loads(subprocess.check_output(cmd, text=True))
        self.assertEqual(report["counts"]["unique_witnesses"], 1)
        (square,) = report["squares"]
        self.assertEqual(square["parameters"], ["1/2"] * 4)
        self.assertEqual(square["side_squared"], "2")
        self.check_square(json.loads(EXAMPLE.read_text()), square)

    def test_corner_assignment(self):
        data = json.loads(EXAMPLE.read_text())
        data["P1"], data["P2"] = data["P2"], data["P1"]
        self.assertEqual(search(data)["squares"], [])
        (square,) = search(data, either_order=True)["squares"]
        self.assertEqual(square["paths"], ["Q", "T", "P2", "P1"])
        self.check_square(data, square)

    def test_closed_polygon_deduplication(self):
        path = [[0,0], [1,0], [1,1], [0,1], [0,0]]
        data = dict(Q=path, T=path, P=path)
        report = search(data)
        # Rotating the inscribed square gives a continuum. The four endpoint
        # samples all coincide as unlabeled squares.
        self.assertFalse(report["finite_list_complete"])
        self.assertEqual(report["counts"]["ambiguous"], 4)
        self.assertEqual(report["counts"]["combinations"], 4**4)
        self.assertGreater(report["counts"]["duplicate_witnesses"], 0)
        (square,) = report["squares"]
        self.assertEqual(square["side_squared"], "1")
        self.check_square(data, square)

    def test_triangle_all_squares(self):
        path = [[0,0], [4,0], [0,3], [0,0]]
        data = dict(P=path, Q=path, T=path)
        report = search(data)
        self.assertTrue(report["finite_list_complete"])
        self.assertEqual({s["side_squared"] for s in report["squares"]},
                         {"144/49", "3600/1369"})
        for square in report["squares"]:
            self.check_square(data, square)

    def test_translation_family(self):
        data = translation()
        report = search(data)
        self.assertFalse(report["finite_list_complete"])
        self.assertEqual(report["counts"]["singular"], 1)
        self.assertEqual(report["counts"]["ambiguous"], 1)
        self.assertEqual(report["families"][0]["witness_index"], 0)
        self.check_square(data, report["squares"][0])

    def test_singular_boundary_touch(self):
        data = translation()
        data["T"] = [[3,0], [4,0]]
        report = search(data)
        self.assertTrue(report["finite_list_complete"])
        self.assertEqual(report["counts"]["singular"], 1)
        self.assertEqual(report["counts"]["single_square"], 1)
        self.check_square(data, report["squares"][0])

    def test_inconsistent_singular(self):
        data = translation()
        data["T"] = [[2, "1/10"], [3, "1/10"]]
        report = search(data)
        self.assertEqual(report["counts"]["singular"], 1)
        self.assertEqual(report["counts"]["infeasible"], 1)
        self.assertEqual(report["squares"], [])

    def test_collapse_only(self):
        line = [[0,0], [1,0]]
        report = search(dict(P=line, Q=line, T=line))
        self.assertEqual(report["counts"]["collapsed_only"], 1)
        self.assertIsNone(report["max_abs_residual"])
        self.assertEqual(report["squares"], [])

    def test_constant_segments_and_tiny_square(self):
        h = "1e-35"
        data = dict(P1=[[h,h]]*2, P2=[[h,"-1e-35"]]*2,
                    Q=[[0,0]]*2, T=[["2e-35",0]]*2)
        report = search(data)
        self.assertTrue(report["finite_list_complete"])
        self.assertEqual(report["counts"]["single_square"], 1)
        square = report["squares"][0]
        self.assertEqual(Fraction(square["side_squared"]), Fraction(2, 10**70))
        self.check_square(data, square)

    def test_planted_squares(self):
        rand = random.Random(617)
        for _ in range(100):
            a, b, c, d = [rand.randrange(-30, 31) for _ in range(4)]
            if c == d == 0:
                c = 1
            data = {}
            for key, (x, y) in dict(Q=(a-c,b-d), T=(a+c,b+d),
                                    P1=(a-d,b+c), P2=(a+d,b-c)).items():
                dx, dy = rand.randrange(-5, 6), rand.randrange(-5, 6)
                data[key] = [[x-dx, y-dy], [x+2*dx, y+2*dy]]
            report = search(data)
            self.assertTrue(report["squares"], data)
            self.check_square(data, report["squares"][0])
            if not report["counts"]["singular"]:
                self.assertEqual(report["squares"][0]["parameters"], ["1/3"]*4)

    def test_pruning_against_full_product(self):
        from itertools import product
        from search import _segments, _candidates
        rng = random.Random(2026)
        for _ in range(30):
            paths = [[(rng.randrange(-12, 13), rng.randrange(-12, 13))
                      for _ in range(rng.randrange(2, 8))] for _ in range(4)]
            groups = [list(_segments(path, k)) for path, k in zip(paths, "XYZW")]
            expected = {combo for combo in product(*groups)
                        if all(sum(s[3][i] for s in combo) <= 0 <= sum(s[4][i] for s in combo)
                               for i in range(4))}
            counts = {"interval_rejected": 0}
            found = list(_candidates(groups, counts))
            self.assertEqual(expected, set(found))
            self.assertEqual(len(found)+counts["interval_rejected"], len(list(product(*groups))))

    def test_invalid_and_budget(self):
        for bad in (None, {}, dict(P=[[0,0]], Q=[], T=[]), dict(translation(), P=[]),
                    dict(translation(), T=[[True,0], [1,2]]),
                    dict(translation(), Q=[[0,0], ["1/0",2]])):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                search(bad)
        with self.assertRaisesRegex(ValueError, "2 segment combinations"):
            search(translation(), either_order=True, max_cases=1)


if __name__ == "__main__":
    unittest.main()
