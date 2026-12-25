"""Proof draft A19 (L42). Exact slab, graph and square-witness tests."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from passages import check
from search import search


BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "passages.json"


def high():
    return json.loads(SAMPLE.read_text(encoding="utf8"), parse_float=F)


def low():
    return {"lower": [[0, 0], [32, 0]],
            "upper": [[0, 4], [9, 4], [13, 2], [19, 2], [23, 4], [32, 4]],
            "centers": [6, 16, 26]}


def witnesses(data):
    a, b = data["lower"], data["upper"]
    report = search({"Q": a, "T": b, "P1": b, "P2": a})
    for square in report["squares"]:
        vertices = square["vertices"]
        x = (F(vertices["X"][0])+F(vertices["Y"][0]))/2
        if data["centers"][0] <= x <= data["centers"][2]:
            yield x, square


class PassageTests(unittest.TestCase):
    def test_high_with_reversals_and_interpolated_extrema(self):
        out = check(high())
        self.assertEqual(out["height"], F(25, 4))
        self.assertEqual(out["case"], "H")
        self.assertEqual(out["margins"]["H"], F(19, 8))
        left, middle, right = out["slabs"]
        self.assertEqual(left["windows"], [[F(19, 4), 5], [7, F(29, 4)]])
        self.assertEqual(left["obstructing_edges"], {"upper": [], "lower": []})
        self.assertNotIn("windows", middle)
        self.assertEqual(middle["slab"], [F(103, 8), F(153, 8)])
        self.assertEqual(middle["upper"], [F(39, 8), F(11, 2)])
        self.assertEqual(middle["lower"], [F(-3, 4), 0])
        self.assertEqual(right["D"], F(137, 64))

    def test_low_and_singleton_graph_windows(self):
        out = check(low())
        self.assertEqual(out["case"], "L")
        self.assertEqual(out["margins"], {"H": -2, "L": 12})
        self.assertEqual(out["slabs"][0]["windows"], [[4, 4], [8, 8]])

    def test_both_cases_against_independent_segment_search(self):
        for data, center in [(high(), F(12099, 707)), (low(), 14)]:
            self.assertEqual(check(data)["status"], "certified")
            found = dict(witnesses(data))
            self.assertIn(center, found)
            self.assertEqual(found[center]["residual"], "0")
            self.assertGreater(F(found[center]["side_squared"]), 0)

    def test_orientation_and_translation(self):
        data = high()
        expected = check(data)
        for name in ("upper", "lower"):
            data[name].reverse()
            self.assertEqual(check(data), expected)
        for name in ("upper", "lower"):
            data[name] = [[x, F(y)+F(123456, 7)] for x, y in data[name]]
        shifted = check(data)
        self.assertEqual(shifted["height"], expected["height"])
        self.assertEqual(shifted["margins"], expected["margins"])

    def test_low_requires_thickness_correction_and_strict_sign(self):
        data = low()
        data["upper"] = [[0, 5], [5, 8], [10, 5], [12, 4], [20, 4], [22, 5], [32, 5]]
        out = check(data)
        self.assertEqual(out["margins"]["L"], 0)  # 5^2 - (8-5)^2 - 4^2
        self.assertEqual(out["status"], "inconclusive")
        data["upper"][3][1] = data["upper"][4][1] = 4-F(1, 10**40)
        self.assertEqual(check(data)["case"], "L")

    def test_leftward_edge_touching_closed_window(self):
        data = high()
        data["upper"][3][0] = 5
        out = check(data)
        self.assertGreater(out["margins"]["H"], 0)
        self.assertEqual(out["slabs"][0]["obstructing_edges"]["upper"], [2])
        self.assertIsNone(out["case"])
        data["upper"][3][0] = 5+F(1, 10**40)
        self.assertEqual(check(data)["case"], "H")

    def test_vertical_edge_on_either_passage(self):
        data = high()
        data["upper"][1:4] = [[5, 2], [5, "5/2"]]
        self.assertEqual(check(data)["slabs"][0]["obstructing_edges"]["upper"], [1])
        data["lower"], data["upper"] = (
            [[x, -F(y)] for x, y in arc] for arc in (data["upper"], data["lower"]))
        out = check(data)
        self.assertEqual(out["slabs"][0]["obstructing_edges"]["lower"], [1])
        self.assertEqual(out["status"], "inconclusive")

    def test_strict_slab_clearance(self):
        data = low()
        for centers in ([2, 16, 26], [6, 16, 30]):
            out = check(dict(data, centers=centers))
            self.assertGreater(out["margins"]["L"], 0)
            self.assertEqual(out["status"], "inconclusive")

    def test_gap_must_be_positive_even_for_disjoint_passages(self):
        data = {"lower": [[0, 0], [4, 0], [8, 2], [10, 0], [32, 0]],
                "upper": [[0, 2], [4, 2], [8, 4], [10, 4], [13, 5], [19, 5], [22, 2], [32, 2]],
                "centers": [6, 16, 26]}
        out = check(data)
        self.assertEqual(out["slabs"][0]["d"], 0)
        self.assertGreater(out["margins"]["H"], 0)
        self.assertEqual(out["status"], "inconclusive")

    def test_inconclusive_with_and_without_squares(self):
        parallel = dict(low(), upper=[[0, 2], [32, 2]])
        wedge = dict(low(), upper=[[0, 1], [32, 3]])
        for data in (parallel, wedge):
            self.assertEqual(check(data)["status"], "inconclusive")
        a, b = parallel["lower"], parallel["upper"]
        self.assertTrue(search({"Q": a, "T": b, "P1": b, "P2": a})["squares"])
        self.assertFalse(list(witnesses(wedge)))

    def test_invalid_input(self):
        for data in [None, {}, dict(low(), lower=[[0, 0]]),
                     dict(low(), lower=[[0, 0], [31, 0]]),
                     dict(low(), lower=[[0, 0], [0, 1], [32, 0]]),
                     dict(low(), lower=[[0, 0], [32, 1], [32, 0]]),
                     dict(low(), lower=[[0, 0], [15, 0], [14, 0], [32, 0]]),
                     dict(low(), lower=[[0, 0], [16, 1], [10, 1], [20, 0], [32, 0]]),
                     dict(low(), lower=[[0, 0], [15, 2], [32, 0]]),
                     dict(low(), lower=[[0, 0], [15, 3], [32, 0]]),
                     dict(low(), lower=[[0, False], [32, 0]]),
                     dict(low(), centers=[12, 10, 26]),
                     dict(low(), centers=[6, 6, 26]),
                     dict(low(), centers=[6, 16]),
                     dict(low(), centers=[6, "1/0", 26])]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli_statuses_and_decimal_input(self):
        def run(source, content=None):
            return subprocess.run([sys.executable, "-B", str(BASE/"passages.py"), source],
                                  input=content, capture_output=True, text=True)

        self.assertEqual(run(str(SAMPLE)).returncode, 0)
        self.assertEqual(run("-", json.dumps(dict(low(), upper=[[0, 2], [32, 2]]))).returncode, 1)
        raw = json.dumps(dict(low(), centers=[2, 16, 26]))
        result = run("-", raw.replace("[2, 16, 26]", "[2.00000000000000000001, 16, 26]"))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["case"], "L")
        self.assertEqual(run("-", "{").returncode, 2)
        self.assertEqual(run("-", "[]").returncode, 2)


if __name__ == "__main__":
    unittest.main()
