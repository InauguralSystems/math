"""Proof draft A58 / L81. Preferred disk states and detours at punctures."""
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import pairwise
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from chambers import check, main, _clearance, _detour
from endpoint import cross, direct_winding, dot, sub
from variation import lerp


EXAMPLE = Path(__file__).parent / "examples/chambers.json"
SQUARE = [[0, 0], [3, 0], [3, 3], [0, 3]]
CONVEX = [[-40, 0], [40, 0], [6, 17], [2, 19], [0, 20], [-2, 19], [-6, 17]]


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


class TurnTests(unittest.TestCase):
    def test_straight_convex_and_reflex(self):
        convex = [(0, 0), (3, 0), (3, 2), (0, 2)]
        reflex = [(0, 0), (3, 0), (3, 1), (1, 1), (1, 2), (0, 2)]
        for polygon, before, q, after, count in [
                (convex, (0, 0), (1, 0), (3, 0), 3),
                (convex, (0, 0), (3, 0), (3, 2), 2),
                (reflex, (3, 1), (1, 1), (1, 2), 4)]:
            radius = _clearance(q, polygon, 1)
            points = _detour(before, q, after, radius)
            self.assertEqual(len(points), count)
            for a, b in pairwise(points):
                self.assertLess(cross(sub(a, q), sub(b, q)), 0)
                self.assertGreaterEqual(dot(sub(a, q), sub(b, q)), 0)
                self.assertEqual(direct_winding(polygon, lerp(a, b, F(1, 2))), 1)

    def test_thin_channel(self):
        eps = F(1, 10**75)
        polygon = [(0, 0), (10, 0), (10, eps), (0, eps)]
        q = (4, 0)
        radius = _clearance(q, polygon, 10)
        self.assertTrue(0 < radius < eps)
        turn = _detour((0, 0), q, (10, 0), radius)
        self.assertTrue(0 < turn[1][1] < eps)
        self.assertEqual(direct_winding(polygon, turn[1]), 1)


class ChamberTests(unittest.TestCase):
    def test_all_states(self):
        out = check(sample())
        self.assertEqual((out["proof"], out["status"]), ("Proof draft", "computed"))
        self.assertEqual(out["z_gap"], F(13, 28))
        self.assertEqual(out["unmarked_indices"], [6, 7])
        self.assertEqual(out["states"], {
            "I": dict(components=4, signed_degree=2, parity=0),
            "X": dict(components=1, signed_degree=-1, parity=1),
            "Y": dict(components=8, signed_degree=-2, parity=0),
            "Z": dict(components=1, signed_degree=1, parity=1)})
        table = {"I": (0, 1, 0), "X": (-1, 1, 0), "Y": (0, 0, 0), "Z": (0, 1, -1)}
        for row in out["contacts"]:
            self.assertEqual(sum(row["sample_gaps"].values()), 1)
            self.assertEqual(tuple(row["counts"][k] for k in "xyz"), table[row["state"]])
            for probe in "ABD":
                sums = tuple(sum(h["crossing"] for h in row["hits"] if
                                 h["probe"] == probe and h["arc"] == k and not h["word"])
                             for k in "xyz")
                self.assertEqual(sums, table[row["state"]])
        self.assertEqual({r["state"] for r in out["contacts"] if r["c_inside"]}, set("IXYZ"))

    def test_both_double_passages(self):
        rows = check(sample())["contacts"]
        z, = [r for r in rows if r["state"] == "Z"]
        self.assertEqual(z["sample"], dict(a=(0, 0), b=(10, 0), c=(10, 10), d=(0, 10)))
        self.assertEqual(z["passages"]["y"]["points"], [(15, 10), (15, 13), (10, F(252, 19))])
        self.assertEqual(z["passages"]["z"]["points"], [(10, 13), (13, 13), (13, 10)])
        self.assertEqual(z["passages"]["z"]["time_interval"], [F(27, 35), F(13, 16)])
        self.assertEqual(z["radial_pairs"]["A"], dict(near_t=F(3, 10), far_t=F(31, 100)))
        self.assertEqual([(h["arc"], h["word"], h["t_endpoints"][0]) for h in z["hits"]
                          if h["probe"] == "A"],
                         [("y", "", F(31, 100)), ("y", "d", F(1, 5)), ("z", "", F(3, 10))])
        x, = [r for r in rows if r["state"] == "X"]
        self.assertEqual(x["radial_pairs"]["A"], dict(near_t=F(146, 199), far_t=F(192, 199)))
        self.assertEqual([(h["arc"], h["word"]) for h in x["hits"] if h["probe"] == "A"],
                         [("x", ""), ("y", ""), ("z", "a")])
        for row in rows:
            arcs = {"X": "xy", "Z": "yz", "I": "y", "Y": ""}
            self.assertEqual(set(row["passages"]), set(arcs[row["state"]]))
            for interval in row["passages"].values():
                self.assertEqual(set(interval["probes"]), {"B", "D"})
                s = row["sample"]
                for u, v in pairwise(interval["points"]):
                    w = sub(lerp(u, v, F(1, 2)), s["c"])
                    self.assertTrue(all(dot(w, sub(s["c"], s[k])) > 0 for k in "bd"))
            if row["state"] in ("X", "Z"):
                self.assertEqual(set(row["radial_pairs"]), set("ABD"))
                for pair in row["radial_pairs"].values():
                    self.assertTrue(0 < pair["near_t"] < pair["far_t"])
            else:
                self.assertEqual(row["radial_pairs"], {})

    def test_reflection_swaps_x_and_z(self):
        # Reflect and reverse traversal, fixing A and interchanging B and D.
        p = [[y, x] for x, y in sample()["polygon"][::-1]]
        out = check(dict(polygon=p, gap="121/126"))
        row, = [r for r in out["contacts"] if r["sample"]["a"] == (0, 0)]
        self.assertEqual(row["state"], "X")
        self.assertEqual(row["radial_pairs"]["A"], dict(near_t=F(3, 10), far_t=F(31, 100)))

    def test_clock_shift_and_direct_similarity(self):
        p = sample()["polygon"]
        q = [[2*x-y+5, x+2*y-1] for x, y in p[5:]+p[:5]]
        def signatures(polygon):
            out = check(sample() | dict(polygon=polygon))
            return sorted((r["state"], r["signed_degree"], r["c_inside"],
                           [(h["probe"], h["arc"], h["word"], h["crossing"], h["t_endpoints"])
                            for h in r["hits"]]) for r in out["contacts"])
        self.assertEqual(signatures(p), signatures(q+q[:1]))

    def test_square_on_each_arc(self):
        for gap, index, arc in [("1/7", 2, "y"), ("1/4", 1, "z"), ("13/28", 3, "x")]:
            out = check(sample() | dict(gap=gap))
            self.assertEqual(out["status"], "square_at_gap")
            self.assertIsNone(out["states"])
            row, = [r for r in out["contacts"] if r["index"] == index]
            self.assertIsNone(row["state"])
            witness = row["square"]
            self.assertEqual(witness["arc"], arc)
            a, b, c, d = [witness["times"][k] for k in "abcd"]
            self.assertEqual(d-a, F(gap))
            self.assertTrue(a < b < d < a+1 and a < c < a+1)
            self.assertEqual("x" if c < b else "y" if c < d else "z", arc)
            self.assertTrue(any(r["state"] is not None for r in out["contacts"]))

    def test_contact_interval(self):
        out = check(dict(polygon=[[0, 0], [3, 3], [0, 2]], gap="5/6"))
        row = next(r for r in out["contacts"] if len(r["time_pairs"]) > 1)
        a = row["square"]["times"]["a"]
        self.assertTrue(row["time_pairs"][0][0] < a < row["time_pairs"][-1][0])
        self.assertIsNone(row["state"])
        out = check(dict(polygon=[[2, 1], [1, 0], [3, 0], [3, 2], [2, 3]], gap="2/3"))
        row = next(r for r in out["contacts"] if len(r["time_pairs"]) > 1)
        self.assertEqual(row["state"], "Y")

    def test_tangent_and_overlap(self):
        polygon = [[0, 0], [5, 0], [6, 1], [5, 4], [6, 5], [5, 5], [5, 6],
                   [4, 4], [2, 6], [0, 4]]
        rows = check(dict(polygon=polygon, gap="11/12"))["contacts"]
        touches = [h for r in rows for h in r["hits"] if h["crossing"] == 0]
        self.assertEqual({h["probe"] for h in touches}, {"A", "D"})
        polygon = [[0, 1], [0, 0], [3, 1], [4, 2], [3, 3], [4, 5], [4, 6], [0, 6], [0, 3]]
        rows = check(dict(polygon=polygon, gap="19/20"))["contacts"]
        run, = [h for r in rows for h in r["hits"] if len(set(h["time_interval"])) == 2]
        self.assertEqual(run["t_endpoints"], [F(11, 9), F(2, 3)])
        self.assertEqual(run["crossing"], 1)

    def test_convex_threshold(self):
        for sign in (-1, 1):
            h = F(7, 17)+F(sign, 10**60)
            out = check(dict(polygon=CONVEX, gap=h))
            self.assertEqual(out["states"]["I"]["parity"], int(sign > 0))
            self.assertEqual({r["state"] for r in out["contacts"]} - {"I", "Y"}, set())
            self.assertTrue(all(r["c_inside"] == (r["state"] == "I") for r in out["contacts"]))
        out = check(dict(polygon=SQUARE, gap="1/3"))
        self.assertEqual(out["contacts"], [])

    def test_invalid(self):
        for change in [dict(gap=True), dict(gap=0), dict(polygon=SQUARE[::-1]),
                       dict(status="accepted"), dict(extra=1)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(sample() | change)

    def test_cli(self):
        def run(args, line=""):
            out, err = StringIO(), StringIO()
            with patch.object(sys, "argv", ["chambers.py"]+args), \
                 patch.object(sys, "stdin", StringIO(line)), \
                 redirect_stdout(out), redirect_stderr(err):
                try:
                    code = main()
                except SystemExit as exc:
                    code = exc.code
            return code, out.getvalue(), err.getvalue()
        code, text, err = run([str(EXAMPLE)])
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(json.loads(text)["states"]["Z"]["parity"], 1)
        code, text, _ = run(["-"], json.dumps(dict(polygon=SQUARE, gap=0.75)))
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(text)["status"], "square_at_gap")
        code, text, err = run(["-"], "{}")
        self.assertEqual((code, text), (2, ""))
        self.assertNotIn("Traceback", err)


if __name__ == "__main__":
    unittest.main()
