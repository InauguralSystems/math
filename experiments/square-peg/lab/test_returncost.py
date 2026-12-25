"""Proof draft A23 (L46). Exact bounds, graph controls and polygonal witnesses."""
from fractions import Fraction as F
import json
from pathlib import Path
import random
import subprocess
import sys
import unittest

import passages
from returncost import check, level_bounds, window_bound
from search import search


BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "returncost.json"


def high():
    return json.loads(SAMPLE.read_text(encoding="utf8"), parse_float=F)


def low():
    return dict(high(), upper=[[0, 4], [4, 4], [4, "9/2"], ["15/4", "9/2"],
                               [5, "19/4"], [9, "19/4"], [13, 2], [19, 2], [23, 4], [32, 4]])


def witnesses(data):
    a, b = data["lower"], data["upper"]
    for square in search({"Q": a, "T": b, "P1": b, "P2": a})["squares"]:
        corners = square["vertices"]
        x = (F(corners["X"][0])+F(corners["Y"][0]))/2
        if data["centers"][0] <= x <= data["centers"][2]:
            yield x, square


class ReturnCostTests(unittest.TestCase):
    def test_non_graph_high_and_interpolated_event(self):
        data = high()
        self.assertEqual(passages.check(data)["status"], "inconclusive")
        out = check(data)
        self.assertEqual(out["proof"], "Proof draft")
        self.assertIsNone(out["a19_case"])
        self.assertEqual(out["case"], "H")
        self.assertEqual(out["margins"], {"H": F(2253, 80), "L": F(-2627, 80)})
        left, middle, right = out["slabs"]
        self.assertEqual(left["windows"], [[F(37, 8), 5], [7, F(59, 8)]])
        self.assertEqual(left["obstructing_edges"]["upper"], [1, 2])
        cost = left["return_bounds"]["upper"][0]
        self.assertEqual(cost["bound"], F(11, 80))
        self.assertEqual(cost["interval"], [F(19, 4), 5])
        self.assertEqual(cost["levels_checked"], 3)
        self.assertEqual(left["E"], F(11, 80))
        self.assertNotIn("return_bounds", middle)
        self.assertEqual(right["E"], 0)
        self.assertEqual(right["return_bounds"]["upper"][1]["interval"], [27, 27])

    def test_non_graph_low_and_independent_witnesses(self):
        self.assertIsNone(passages.check(low())["case"])
        self.assertEqual(check(low())["margins"]["L"], F(893, 80))
        for data, expected, center, side in [(high(), "H", 15, 36), (low(), "L", 14, 4)]:
            self.assertEqual(check(data)["case"], expected)
            sq = dict(witnesses(data))[center]
            self.assertEqual(F(sq["side_squared"]), side)
            self.assertEqual(sq["residual"], "0")

    def test_exact_level_and_singleton(self):
        # The last return at x=4 encloses a unit rectangle, attaining the bound.
        arc = [[0, 0], [5, 0], [5, 1], [4, 1], [6, 2]]
        self.assertEqual(level_bounds(arc, 4), (1, 1))
        self.assertEqual(window_bound(arc, [4, 4])["bound"], 1)
        self.assertEqual(level_bounds(arc, F(9, 2)), (F(5, 4), F(5, 4)))
        self.assertEqual(window_bound(arc, [0, 3])["bound"], 0)
        self.assertEqual(window_bound(arc, [5, 6])["bound"], F(3, 2))
        self.assertEqual(window_bound(arc, [6, 7])["bound"], 0)

    def test_either_variation_can_be_better(self):
        narrow = [[0, 0], [6, 0], [6, 4], [4, 3], [4, 5], [8, 5]]
        zigzag = [[0, 0], [6, 1], [4, 2], [6, 3], [4, 4], [9, 5]]
        self.assertEqual(level_bounds(narrow, 4), (10, 14))
        self.assertEqual(level_bounds(zigzag, 5), (F(202, 15), F(101, 15)))
        self.assertEqual(window_bound(narrow, [4, 4])["bound"], 10)
        self.assertEqual(window_bound(zigzag, [5, 5])["bound"], F(101, 15))

    def test_vertex_cells_dominate_intermediate_rational_samples(self):
        gen = random.Random(471)
        for _ in range(20):
            arc = [[0, 0]] + [[gen.randint(1, 9), y] for y in range(1, 13)] + [[10, 13]]
            a, b = F(5, 3), F(29, 4)
            bound = window_bound(arc, [a, b])["bound"]
            for k in range(41):
                self.assertLessEqual(min(level_bounds(arc, a+(b-a)*k/40)), bound)

    def test_vertical_contact_and_graph_control(self):
        data = high()
        data["upper"][1:4] = [[5, 2], [5, "5/2"]]
        self.assertIsNone(passages.check(data)["case"])
        self.assertEqual(check(data)["slabs"][0]["E"], 0)
        self.assertEqual(check(data)["case"], "H")
        data["upper"][1:3] = [[5, 2]]
        self.assertEqual(check(data)["a19_case"], "H")
        self.assertEqual(check(data)["slabs"][0]["E"], 0)

    def test_corrections_matter_and_sign_is_strict(self):
        data = high()
        for y, case in [("279/100", None), ("14/5", "H")]:
            data["upper"][6][1] = data["upper"][7][1] = y
            self.assertGreater(passages.check(data)["margins"]["H"], 0)
            self.assertEqual(check(data)["case"], case)
        flat = dict(high(), upper=[[0, 2], [32, 2]])
        self.assertEqual(check(flat)["margins"], {"H": 0, "L": 0})
        self.assertEqual(check(flat)["status"], "inconclusive")
        wedge = dict(high(), upper=[[0, 1], [32, 3]])
        self.assertEqual(check(wedge)["status"], "inconclusive")
        self.assertFalse(list(witnesses(wedge)))

    def test_orientation_translation_scaling_and_mirror(self):
        data = high()
        original = check(data)
        for name in ("upper", "lower"):
            data[name].reverse()
            self.assertEqual(check(data), original)
        data["lower"], data["upper"] = (
            [[3*F(x)+5, 7-3*F(y)] for x, y in arc] for arc in (data["upper"], data["lower"]))
        data["centers"] = [3*x+5 for x in data["centers"]]
        transformed = check(data)
        self.assertEqual(transformed["case"], "H")
        self.assertEqual(transformed["slabs"][0]["return_bounds"]["lower"][0]["bound"], F(99, 80))
        self.assertEqual(transformed["margins"], {k: 9*v for k, v in original["margins"].items()})

    def test_gap_and_clearance(self):
        for centers in ([3, 16, 26], [6, 16, 29]):
            self.assertEqual(check(dict(high(), centers=centers))["status"], "inconclusive")
        crossed_ranges = dict(high(), lower=[[0, 0], [4, 0], [8, 2], [10, 0], [32, 0]],
                              upper=[[0, 2], [4, 2], [8, 4], [10, 4], [13, 5], [19, 5],
                                     [22, 2], [32, 2]])
        out = check(crossed_ranges)
        self.assertEqual(out["status"], "inconclusive")
        self.assertIsNone(out["margins"])

    def test_invalid_input(self):
        for data in [None, {}, dict(high(), centers=[6, 6, 26]), dict(low(), centers=[6, False, 26]),
                     dict(low(), lower=[[0, 0], [31, 0]]), dict(low(), lower=[[0, 0], [32, 9]]),
                     dict(low(), lower=[[0, 0], [4, 0], [3, 0], [32, 0]])]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli(self):
        def run(source, content=None):
            return subprocess.run([sys.executable, "-B", str(BASE / "returncost.py"), source],
                                  input=content, capture_output=True, text=True)
        self.assertEqual(run(str(SAMPLE)).returncode, 0)
        raw = json.dumps(high()).replace("[6, 16, 26]", "[3.0000000000000000001, 16, 26]")
        good = run("-", raw)
        self.assertEqual(good.returncode, 0)
        self.assertEqual(json.loads(good.stdout)["center_interval"][0],
                         "30000000000000000001/10000000000000000000")
        self.assertEqual(run("-", json.dumps(dict(low(), upper=[[0, 2], [32, 2]]))).returncode, 1)
        self.assertEqual(run("-", "{").returncode, 2)
        self.assertEqual(run("-", "[]").returncode, 2)


if __name__ == "__main__":
    unittest.main()
