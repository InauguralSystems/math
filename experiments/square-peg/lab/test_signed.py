"""Proof draft A25 (L48). Signed return costs and independent square witnesses."""
from fractions import Fraction as F
import json
from pathlib import Path
import random
import subprocess
import sys
import unittest

import passages
import returncost
from search import search
from signed import check, contacts, primitive, window_cost


BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "signed.json"


def high():
    return json.loads(SAMPLE.read_text(encoding="utf8"), parse_float=F)


def low():
    return dict(high(), upper=[[0, 3], ["9/2", 3], ["9/2", "13/4"], [4, "13/4"], [4, "7/2"],
                               ["9/2", "7/2"], ["9/2", "15/4"], [4, "15/4"], [4, 4], [9, 4],
                               [12, "27/10"], [20, "27/10"], [23, 4], [32, 4]])


def witnesses(data):
    a, b = data["lower"], data["upper"]
    for square in search({"Q": a, "T": b, "P1": b, "P2": a})["squares"]:
        corners = square["vertices"]
        x = (F(corners["X"][0]) + F(corners["Y"][0]))/2
        if data["centers"][0] <= x <= data["centers"][2]:
            yield x, square


class SignedTests(unittest.TestCase):
    def test_high_fails_graph_and_area_tests(self):
        data = high()
        self.assertEqual(passages.check(data)["status"], "inconclusive")
        previous = returncost.check(data)
        self.assertIsNone(previous["case"])
        self.assertEqual(previous["slabs"][0]["E"], F(1, 2))
        self.assertEqual(previous["margins"]["H"], F(-39, 100))
        out = check(data)
        self.assertEqual(out["proof"], "Proof draft")
        self.assertEqual(out["case"], "H")
        self.assertEqual(out["margins"], {"H": F(11, 100), "L": F(-711, 100)})
        self.assertIsNone(out["a19_case"])
        left, middle, right = out["slabs"]
        self.assertEqual(left["windows"], [[F(9, 2), 5], [7, F(15, 2)]])
        self.assertEqual(left["E"], F(1, 4))
        self.assertNotIn("signed_returns", middle)
        self.assertEqual(right["E"], 0)
        self.assertEqual(right["signed_returns"]["upper"][1]["levels_checked"], 1)
        self.assertEqual(left["signed_returns"]["upper"][0], {
            "S": F(1, 4), "level": F(9, 2), "levels_checked": 2,
            "minimum": {"time": 7, "y": F(11, 4), "primitive": F(35, 4)},
            "maximum": {"time": F(9, 10), "y": 2, "primitive": 9}})
        # Even the true hull cost is at least 7/16 from a single return
        # at 9/2, enough to defeat the area condition independently of rounding.
        self.assertLess(middle["d"]**2, left["D"]**2 + 2*F(7, 16))

    def test_low_and_exact_witnesses(self):
        self.assertEqual(returncost.check(low())["margins"]["L"], F(-29, 100))
        self.assertEqual(check(low())["margins"]["L"], F(21, 100))
        for data, expected, center, side in [(high(), "H", F(271, 20), F(31, 10)),
                                             (low(), "L", F(267, 20), F(27, 10))]:
            self.assertIsNone(passages.check(data)["case"])
            self.assertIsNone(returncost.check(data)["case"])
            self.assertEqual(check(data)["case"], expected)
            sq = dict(witnesses(data))[center]
            self.assertEqual(F(sq["side_squared"]), side**2)
            self.assertEqual(sq["residual"], "0")

    def test_signed_cancellation_and_all_contacts(self):
        arc = passages.passage(high()["upper"], "upper")
        s = F(19, 4)
        readings = list(contacts(arc, primitive(arc), s))
        self.assertEqual([r["primitive"] for r in readings],
                         [F(19, 2), F(151, 16), F(19, 2), F(151, 16), F(19, 2)])
        self.assertEqual(window_cost(arc, [s, s])["S"], F(1, 16))
        self.assertEqual(window_cost(arc, [F(23, 5), F(47, 10)])["S"], F(7, 40))
        self.assertEqual(window_cost(arc, [4, 6])["levels_checked"], 4)
        self.assertEqual(window_cost(arc, [4, 6])["level"], F(9, 2))

    def test_oblique_edge_interpolation_and_extremal_times(self):
        arc = [[0, 0], [4, 2], [1, 4], [6, 7]]
        self.assertEqual(primitive(arc), [0, 4, -5, F(45, 2)])
        self.assertEqual(list(contacts(arc, primitive(arc), 2)), [
            {"time": F(1, 2), "y": 1, "primitive": 1},
            {"time": F(5, 3), "y": F(10, 3), "primitive": F(-4, 3)},
            {"time": F(11, 5), "y": F(23, 5), "primitive": F(-7, 10)}])
        self.assertEqual(window_cost(arc, [2, 2])["S"], F(7, 3))

    def test_vertical_and_empty_levels(self):
        arc = [[0, 3], [3, 3], [3, 5], [8, 5]]
        cost = window_cost(arc, [3, 3])
        self.assertEqual(cost["S"], 0)
        self.assertEqual(cost["minimum"]["time"], 1)
        self.assertEqual(cost["maximum"]["time"], 2)
        self.assertEqual(window_cost(arc, [7, 8])["level"], 7)
        self.assertIsNone(window_cost(arc, [10, 11])["level"])

    def test_event_maximum_against_intermediate_slices(self):
        gen = random.Random(481)
        for _ in range(15):
            # Strictly increasing y ensures simplicity even with vertical edges.
            arc = [[0, 0]] + [[gen.randint(1, 9), i] for i in range(1, 12)] + [[10, 12]]
            lo, hi = F(7, 5), F(39, 5)
            offset = primitive(arc)
            found = window_cost(arc, [lo, hi], offset)
            self.assertLessEqual(found["S"], returncost.window_bound(arc, [lo, hi])["bound"])
            for k in range(41):
                s = lo + (hi-lo)*k/40
                vals = [hit["primitive"] for hit in contacts(arc, offset, s)]
                self.assertLessEqual(max(vals)-min(vals), found["S"])

    def test_outside_slab_returns_and_strict_threshold(self):
        data = high()
        for i in [3, 4, 7, 8]:
            data["upper"][i][0] = F(439, 100)
        out = check(data)
        self.assertGreater(out["slabs"][0]["slab"][0], F(439, 100))
        self.assertEqual(out["slabs"][0]["E"], F(61, 200))
        self.assertEqual(out["margins"]["H"], 0)
        self.assertEqual(out["status"], "inconclusive")
        data["upper"][10][1] = data["upper"][11][1] = F(31, 10)+F(1, 10**40)
        self.assertEqual(check(data)["case"], "H")

    def test_orientation_translation_scaling_and_reflection(self):
        data = high()
        original = check(data)
        for key in ("upper", "lower"):
            data[key].reverse()
            self.assertEqual(check(data), original)
        data["lower"], data["upper"] = (
            [[3*F(x)+5, 10**20-3*F(y)] for x, y in arc] for arc in (data["upper"], data["lower"]))
        data["centers"] = [3*x+5 for x in data["centers"]]
        scaled = check(data)
        self.assertEqual(scaled["slabs"][0]["signed_returns"]["lower"][0]["S"], F(9, 4))
        self.assertEqual(scaled["margins"], {k: 9*v for k, v in original["margins"].items()})

    def test_controls_clearance_and_bad_gaps(self):
        flat = dict(high(), upper=[[0, 2], [32, 2]])
        self.assertEqual(check(flat)["margins"], {"H": 0, "L": 0})
        self.assertEqual(check(flat)["status"], "inconclusive")
        wedge = dict(high(), upper=[[0, 1], [32, 3]])
        self.assertEqual(check(wedge)["status"], "inconclusive")
        self.assertFalse(list(witnesses(wedge)))
        graph = dict(high(), upper=[[0, 2], [9, 2], [12, 4], [20, 4], [23, 2], [32, 2]])
        self.assertEqual(check(graph)["a19_case"], "H")
        self.assertEqual(check(graph)["case"], "H")
        for centers in ([2, 16, 26], [6, 16, 30]):
            self.assertEqual(check(dict(graph, centers=centers))["status"], "inconclusive")
        ranges = dict(high(), lower=[[0, 0], [4, 0], [8, 2], [10, 0], [32, 0]],
                      upper=[[0, 2], [4, 2], [8, 4], [10, 4], [13, 5], [19, 5],
                             [22, 2], [32, 2]])
        self.assertIsNone(check(ranges)["margins"])

    def test_invalid_input(self):
        for data in [None, {}, dict(low(), centers=[6, 6, 26]), dict(low(), centers=[6, True, 26]),
                     dict(low(), lower=[[0, 0], [31, 0]]), dict(low(), lower=[[0, 0], [32, 9]]),
                     dict(high(), lower=[[0, 0], [4, 0], [3, 0], [32, 0]])]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli(self):
        def run(source, content=None):
            return subprocess.run([sys.executable, "-B", str(BASE / "signed.py"), source],
                                  input=content, capture_output=True, text=True)
        self.assertEqual(run(str(SAMPLE)).returncode, 0)
        good = run("-", json.dumps(high()).replace('"31/10"', '3.10000000000000000001'))
        self.assertEqual(good.returncode, 0)
        self.assertEqual(json.loads(good.stdout)["height"], "310000000000000000001/100000000000000000000")
        self.assertEqual(run("-", json.dumps(dict(low(), upper=[[0, 2], [32, 2]]))).returncode, 1)
        self.assertEqual(run("-", "{").returncode, 2)
        self.assertEqual(run("-", "[]").returncode, 2)


if __name__ == "__main__":
    unittest.main()
