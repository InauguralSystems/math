"""Proof draft A31 (L54). Exact horizontal-step tests and polygon controls."""
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import subprocess
import sys
import unittest

from chains import check, mismatch_bound
from passages import extremes
from search import search


BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "chains.json"


def high():
    return json.loads(SAMPLE.read_text(encoding="utf8"), parse_float=F)


def low():
    return {"lower": [[-1, 0], [31, 0]], "upper": [[0, 4], [10, 2], [20, 2], [30, 4]],
            "band": [10, 20]}


def witnesses(data):
    p, q = data["lower"], data["upper"]
    result = search({"Q": p, "T": q, "P1": q, "P2": p})
    for sq in result["squares"]:
        corners = sq["vertices"]
        center = (F(corners["X"][0]) + F(corners["Y"][0]))/2
        yield center, sq


class ChainTests(unittest.TestCase):
    def test_gap_wins_with_reversals(self):
        out = check(high())
        self.assertEqual(out["proof"], "Proof draft")
        self.assertEqual((out["case"], out["method"]), ("H", "gap"))
        self.assertEqual((out["e"], out["g"], out["G"]), (1, 2, 4))
        self.assertEqual(out["regions"]["left"]["steps"], 6)
        self.assertEqual(out["regions"]["left"]["M"], F(37, 60))
        self.assertEqual(out["regions"]["right"]["M"], 0)
        self.assertEqual(out["regions"]["middle"]["d"], F(15, 4))
        self.assertEqual(out["margins"]["height"]["H"], F(-41, 8))
        self.assertEqual(out["margins"]["adjusted_height"]["H"], F(-89, 120))
        self.assertEqual(out["margins"]["gap"]["H"], F(2, 15))

    def test_both_signs_against_independent_segment_search(self):
        for data, case, x, side in [(high(), "H", F(1232, 81), F(316, 81)), (low(), "L", 11, 2)]:
            out = check(data)
            self.assertEqual(out["case"], case)
            square = dict(witnesses(data))[x]
            self.assertEqual(square["residual"], "0")
            self.assertEqual(F(square["side_squared"]), side**2)
            self.assertGreaterEqual(side, out["g"])
            self.assertLess(out["upper_extent"][0], x)
            self.assertLess(x, out["upper_extent"][1])

    def test_adjusted_height_and_long_straight_side(self):
        data = {"lower": [[-4, 1], [-2, 0], [34, 0]],
                "upper": [[0, 3], [12, 5], [18, 5], [30, 3]], "band": [12, 18]}
        out = check(data)
        self.assertEqual(out["method"], "adjusted_height")
        self.assertEqual(out["margins"]["height"]["H"], -4)
        self.assertEqual(out["margins"]["adjusted_height"]["H"], 1)
        huge = 10**50
        data["upper"] = [[0, 3], [huge, 5], [huge+6, 5], [huge+12, 3]]
        data["band"] = [huge, huge+6]
        data["lower"][-1][0] = huge+20
        out = check(data)
        self.assertEqual(out["regions"]["left"]["steps"], huge//2)
        self.assertEqual(out["regions"]["left"]["M"], 0)
        self.assertEqual(out["case"], "H")

    def test_capacity_bound_dominates_sampled_separated_sums(self):
        p = [(F(x), F(y)) for x, y in [(-2, 0), (1, 0), (2, 1), (2, 0), (5, 0), (7, 1), (11, 0)]]
        levels = [F(i, 2) for i in range(1, 17)]
        values = {s: extremes(p, s-1, s+1) for s in levels}
        for g in (F(1), F(3, 2), F(2)):
            for count in range(4):
                bound = mismatch_bound(p, F(0), F(9), F(1), g, count)
                self.assertLessEqual(bound, count)
                for xs in combinations(levels, count):
                    if all(v-u >= g for u, v in pairwise(xs)):
                        self.assertLessEqual(sum(values[x][1]-values[x][0] for x in xs), bound)

    def test_extreme_contacts_can_be_chosen_independently(self):
        data = dict(low(), upper=[[0, 3], [0, 1], [10, 3], [15, 3], [10, 3], [20, 3],
                                  [30, 1], [30, 3]])
        out = check(data)
        self.assertEqual(out["method"], "height")
        self.assertEqual(out["regions"]["left"]["upper"], [1, 3])
        self.assertEqual(out["margins"]["height"]["H"], 2)
        self.assertEqual(out["margins"]["gap"]["H"], 0)

    def test_orientation_scale_and_translation(self):
        data = high()
        before = check(data)
        for key in ("upper", "lower"):
            data[key].reverse()
            self.assertEqual(check(data), before)
        for key in ("upper", "lower"):
            data[key] = [[3*F(x)+1, 3*F(y)-F(25, 7)] for x, y in data[key]]
        data["band"] = [3*x+1 for x in data["band"]]
        after = check(data)
        self.assertEqual(after["regions"]["left"]["M"], 3*F(37, 60))
        self.assertEqual(after["margins"]["gap"]["H"], F(2, 5))
        self.assertEqual(after["case"], "H")

    def test_strict_comparison_and_nonstrict_width(self):
        data = dict(low(), upper=[[0, 3], [13, 3], [16, 3], [30, 3]], band=[13, 16])
        self.assertEqual(check(data)["status"], "inconclusive")
        data["upper"][1][1] = data["upper"][2][1] = 3-F(1, 10**40)
        self.assertEqual(check(data)["case"], "L")
        data["band"][0] += F(1, 10**40)
        self.assertIn("the band needs width at least G", check(data)["reasons"])

    def test_bad_clearance_gap_and_wedge(self):
        for path in ([[0, 0], [31, 0]], [[-1, 0], [30, 0]], [[-5, 2], [35, 0]]):
            self.assertEqual(check(dict(low(), lower=path))["status"], "inconclusive")
        wedge = dict(low(), upper=[[0, 2], [30, 3]])
        self.assertEqual(check(wedge)["status"], "inconclusive")
        self.assertFalse(list(witnesses(wedge)))

    def test_invalid_data(self):
        for data in (None, {}, dict(low(), upper=[]), dict(low(), lower=[[1, 1]]),
                     dict(low(), band=[2, 2]), dict(low(), band=[0, 1]), dict(low(), band=[4, 30]),
                     dict(low(), band=[2, False]), dict(low(), band=["1/0", 5])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli(self):
        def run(source, content=None):
            return subprocess.run([sys.executable, "-B", str(BASE/"chains.py"), source],
                                  input=content, capture_output=True, text=True)
        self.assertEqual(run(str(SAMPLE)).returncode, 0)
        raw = json.dumps(low()).replace("[10, 20]", "[10.00000000000000000001, 20]")
        good = run("-", raw)
        self.assertEqual(good.returncode, 0)
        self.assertEqual(json.loads(good.stdout)["band"][0], "1000000000000000000001/100000000000000000000")
        self.assertEqual(run("-", json.dumps(dict(low(), upper=[[0, 2], [30, 3]]))).returncode, 1)
        self.assertEqual(run("-", "{").returncode, 2)
        self.assertEqual(run("-", "[]").returncode, 2)


if __name__ == "__main__":
    unittest.main()
