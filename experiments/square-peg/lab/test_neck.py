"""Proof draft A36 (L59). Four-path tests and exact sharpness controls."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import unittest

from neck import check, reach_factor
from search import search

BASE = Path(__file__).resolve().parent
EXAMPLE = BASE / "examples" / "neck.json"


def rays(k, R, kind):
    """The three pairs of graphs in A36 §4, with h=1."""
    h = F(1, 2)
    flared = {"double": "ABCD", "single": "C", "triple": "ABD"}[kind]
    paths = {}
    for j in "ABCD":
        sign = -1 if j in "AB" else 1
        x = -R if j in "AD" else R
        dy = k*R if j in flared else 0
        paths[j] = [[0, sign*h], [x, sign*(h+dy)]]
    return paths


def any_assignment(paths):
    """Check every graph assignment, including 3+1 and 4+0."""
    lower = [paths["A"][-1], paths["A"][0], paths["B"][-1]]
    upper = [paths["D"][-1], paths["D"][0], paths["C"][-1]]
    for graphs in product((lower, upper), repeat=4):
        if search(dict(zip(("Q", "T", "P1", "P2"), graphs)))["squares"]:
            return True
    return False


def independent():
    return {"A": [[0, -1], [-4, -2]], "B": [[0, "-6/5"], [4, "-3/2"]],
            "C": [[0, 1], [4, 2]], "D": [[0, "6/5"], [-4, "3/2"]]}


class NeckTests(unittest.TestCase):
    def test_folds_in_every_path(self):
        paths = json.loads(EXAMPLE.read_text(encoding="utf8"))
        for label in "ABCD":
            path = paths[label]
            self.assertTrue(any(abs(F(a[0])) > abs(F(b[0]))
                                for a, b in zip(path, path[1:])))
        out = check(paths, witness=True)
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["cone"]["k"], F(1, 2))
        self.assertEqual(out["cone"]["required_reach"], F(24, 11))
        self.assertFalse(out["comparison"]["verified"])
        self.assertEqual(out["side_lower_bound"], 2)
        witness = out["witness"]
        self.assertEqual(witness["residual"], "0")
        self.assertGreaterEqual(F(witness["side_squared"]), 4)
        a, b, c, d = (tuple(map(F, witness["vertices"][j])) for j in "ABCD")
        u, v = b[0]-a[0], b[1]-a[1]
        self.assertEqual((c[0]-b[0], c[1]-b[1]), (-v, u))
        self.assertEqual((d[0]+u, d[1]+v), c)

    def test_three_active_terms_and_flat_case(self):
        cases = [(0, "double", F(1, 2)), (F(1, 4), "single", 1),
                 (F(1, 2), "triple", F(12, 11)), (F(3, 4), "double", 2)]
        for k, kind, R in cases:
            with self.subTest(k=k):
                self.assertEqual(reach_factor(k), R)
                out = check(rays(k, R, kind), witness=True)
                self.assertTrue(out["cone"]["verified"])
                self.assertIsNotNone(out["witness"])
                short = rays(k, R-F(1, 10**30), kind)
                self.assertEqual(check(short)["status"], "inconclusive")
                self.assertFalse(any_assignment(short))

    def test_double_v_threshold_all_assignments(self):
        for k in (1, F(10**30+1, 10**30), 7):
            paths = rays(k, 10**20, "double")
            out = check(paths)
            self.assertEqual(out["status"], "inconclusive")
            self.assertIsNone(out["cone"]["factor"])
            self.assertFalse(any_assignment(paths))

    def test_all_mixed_slopes_at_the_bound(self):
        k = F(1, 2)
        R = reach_factor(k)
        for slopes in product((0, k/2, k), repeat=4):
            paths = {j: rays(slope, R, "double")[j] for j, slope in zip("ABCD", slopes)}
            out = check(paths, witness=True)
            self.assertEqual(out["status"], "certified")
            self.assertIsNotNone(out["witness"])

    def test_independent_tips_and_interpolated_margins(self):
        paths = independent()
        out = check(paths, witness=True)
        self.assertFalse(out["cone"]["verified"])
        self.assertTrue(out["comparison"]["verified"])
        self.assertEqual(out["comparison"]["band"], [F(11, 5), 4])
        self.assertEqual(out["comparison"]["margins"]["C"], F(7, 20))
        self.assertEqual(out["side_lower_bound"], F(11, 5))
        # C passes at the final vertex but fails where the edge enters the band.
        paths["C"][-1][1] = "5/4"
        fail = check(paths)
        self.assertEqual(fail["comparison"]["margins"]["C"], -F(1, 16))
        self.assertEqual(fail["status"], "inconclusive")

    def test_revisiting_the_line_and_weak_tip_inequality(self):
        paths = independent()
        paths["C"] = [[0, 1], [1, "6/5"], [0, "19/20"], [2, "6/5"],
                      [3, "6/5"], [3, "7/5"], [4, 2]]
        result = check(paths, witness=True)
        self.assertTrue(result["comparison"]["verified"])
        self.assertEqual(result["comparison"]["margins"]["C"], 0)
        self.assertEqual(result["comparison"]["u"][0], F(87, 40))

    def test_inward_departure_and_separation(self):
        paths = rays(F(1, 4), 4, "double")
        paths["A"].insert(1, [0, "-1/4"])
        out = check(paths, witness=True)
        self.assertFalse(out["cone"]["verified"])
        self.assertTrue(out["comparison"]["verified"])
        paths["A"][1] = [0, "1/2"]
        out = check(paths)
        self.assertEqual(out["comparison"]["b"][0], 0)
        self.assertEqual(out["status"], "inconclusive")

    def test_inconclusive_can_still_have_a_square(self):
        paths = rays(F(1, 4), F(2, 3), "double")
        out = check(paths, witness=True)
        self.assertEqual(out["status"], "inconclusive")
        self.assertEqual(out["witness"]["side_squared"], "16/9")

    def test_invalid_inputs(self):
        for bad in (None, [], {}, {"A": [[0, 1]]}):
            with self.assertRaises(ValueError):
                check(bad)
        for path in ([[0, True], [4, 2]], [[0, "1/0"], [4, 2]], [[0, 1], [-1, 2], [4, 2]],
                     [[1, 1], [4, 2]], [[0, 1], [3, 2]], [[0, 1], [5, 2], [4, 2]]):
            with self.assertRaises(ValueError):
                check(dict(independent(), C=path))

    def test_cli(self):
        cmd = [sys.executable, "-B", str(BASE / "neck.py")]
        file_run = subprocess.run(cmd+[str(EXAMPLE), "--witness"], text=True, capture_output=True)
        self.assertEqual(file_run.returncode, 0, file_run.stderr)
        self.assertEqual(json.loads(file_run.stdout)["proof"], "Proof draft")
        raw = json.dumps(rays(1, 5, "double"), default=str)
        stdin_run = subprocess.run(cmd+["-"], text=True, input=raw, capture_output=True)
        self.assertEqual(stdin_run.returncode, 1, stdin_run.stderr)
        self.assertEqual(json.loads(stdin_run.stdout)["status"], "inconclusive")
        error_run = subprocess.run(cmd+["-"], text=True, input="[]", capture_output=True)
        self.assertEqual(error_run.returncode, 2)


if __name__ == "__main__":
    unittest.main()
