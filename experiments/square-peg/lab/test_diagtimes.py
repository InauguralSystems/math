"""Proof draft A99 / L122. Checks of the simultaneous limits and the two blocks."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

import charged
from diagtimes import check, _balance, _blocks, _vertices


EXAMPLE = json.loads((Path(__file__).parent / "examples/diagtimes.json").read_text())


class DiagTimesTests(unittest.TestCase):
    def test_two_times(self):
        report = check(EXAMPLE)
        self.assertEqual(report["status"], "Proof draft")
        self.assertEqual(report["covers"], [[1, 2]])
        self.assertEqual(len(report["ordered"]), 1)
        for row, (j, size) in zip(report["lists"], report["ordered"][0]["blocks"], strict=True):
            group = row["cycle"]
            self.assertEqual(len(group), 4)
            for i, charge in enumerate(group[j:]+group[:j]):
                self.assertIn(1 if i < size else 2, charge["vertices"])

    def test_reversed_and_scaled(self):
        p = [[F(x, 5), F(y, 5)] for x, y in EXAMPLE["polygon"][::-1]]
        report = check(dict(xy=p+p[:1]))
        self.assertEqual(report["orientation"], "cw")
        self.assertEqual(report["covers"], [[0, 1]])

    def test_transposition(self):
        tests = check(EXAMPLE)["lists"]
        for first, second in zip(tests[::2], tests[1::2], strict=True):
            charges = {x["component"]: x for x in second["cycle"]}
            for x in first["cycle"]:
                y = charges[x["component"]]
                self.assertEqual(x["degree"], -y["degree"])
                self.assertEqual(x["vertices"], y["vertices"])
                self.assertEqual((x["a"], x["c"], x["k"]), (y["c"], y["a"], 1-y["k"]))

    def test_independent_lists(self):
        data = dict(polygon=[[0, 0], [8, 0], [8, 6], [5, 3], [0, 6]])
        for row in check(data)["lists"]:
            result, = charged.check(dict(data, multiplier=row["multiplier"]))["tests"]
            def signature(x):
                return x["degree"], x["k"], x["a"], x["c"]
            self.assertCountEqual(map(signature, row["cycle"]),
                                  [signature(x) for x in result["components"] if x["degree"]])

    def test_diagonal_is_joint(self):
        poly = [(0, 0), (3, 0), (0, 4), (0, 0)]
        cells = [((0, 0), (1, 0), (0, 1)), ((1, 0), (2, 0), (1, 1))]
        self.assertEqual(_vertices(poly, cells, [(5, 3, 0)]), [0])
        self.assertEqual(_vertices(poly, cells, [(5, 3, 1)]), [])
        self.assertEqual(_vertices(poly, cells, [(0, 1, 0), (2, 0, 0)]), [])

    def test_cycle_solver(self):
        # Brute force all allowed assignments of two times on up to five edges.
        for size in range(6):
            for allowed in product(([0], [1], [0, 1], []), repeat=size):
                cycle = [dict(vertices=a) for a in allowed]
                answer = any(sum(a != b for a, b in zip(seq, seq[1:]+seq[:1])) <= 2
                             for seq in product(*allowed))
                self.assertEqual(_blocks(cycle, 0, 1) is not None, answer)

    def test_angular_adjacency(self):
        positive = dict(degree=1, a=0, c=1)
        negative = dict(degree=-1, a=0, c=1)
        self.assertTrue(_balance([positive, negative]))
        self.assertFalse(_balance([positive, dict(negative, c=0)]))
        self.assertFalse(_balance([positive, dict(negative, a=1)]))

    def test_empty_and_invalid(self):
        report = check(dict(polygon=[[0, 0], [1, 0], [1, 1], [0, 1]]))
        self.assertTrue(report["passes"])
        self.assertEqual(len(report["ordered"]), 10)
        with self.assertRaises(ValueError):
            check(dict(polygon=[[0, 0], [1, 1], [1, 0], [0, 1]]))


if __name__ == "__main__":
    unittest.main()
