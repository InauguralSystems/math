"""Proof draft A77 / L100. Opposing secant envelope controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from packing import _cell, _combine, _restricted_peak, _roof, packing


HERE = Path(__file__).resolve().parent


def example():
    return json.loads((HERE/"examples"/"packing.json").read_text(encoding="utf-8"))


def edge(x, u, y, v):
    return ((0, F(x), F(u)), (1, F(y), F(v)))


class PackingTests(unittest.TestCase):
    def test_match_and_whole_interval_obstruction(self):
        result = packing(example(), witness=True)
        self.assertTrue(result["both_excluded"])
        self.assertGreater(F(result["square"]["side_squared"]), 0)
        for tip in result["tips"]:
            row, = tip["probes"]
            self.assertEqual(row["failures"], ["F", "G"])
            self.assertEqual(row["threshold"], F(21, 20000))
            self.assertEqual(row["G"]["integral"], F(333, 1000000))
            self.assertEqual(row["F"]["integral"], F(1341, 3872000))
            match = row["single_match"]
            self.assertEqual(match["width"], F(11, 200))
            self.assertEqual(match["k"], F(11, 2000))
            self.assertEqual(match["excess"], F(1, 2000))
            self.assertEqual(match["Z"]["r"], F(901, 2000))
            for key in ("F", "G"):
                pieces = row[key]["pieces"]
                total = sum((b-a)*(f+g)/2 for a,b,f,g in pieces)
                self.assertEqual(total, row[key]["integral"])
                self.assertTrue(all(p[1] <= q[0] for p,q in zip(pieces, pieces[1:])))

    def test_equality_excludes_and_higher_inconclusive(self):
        data = example()
        for i in (4, 5, 6):
            data["polygon"][i][0] += 11
        for i in (7, 8, 9):
            data["polygon"][i][0] -= 11
        for depth in ("-40", "-40.000000000001"):
            for i in (5, 8):
                data["polygon"][i][1] = depth
            result = packing(data)
            row, = result["tips"][0]["probes"]
            self.assertEqual(result["both_excluded"], depth == "-40")
            if depth == "-40":
                self.assertEqual(row["G"]["integral"], row["threshold"])
                self.assertEqual(row["failures"], ["G"])
            else:
                self.assertGreater(row["G"]["integral"], row["threshold"])

    def test_tilted_secant(self):
        data = example()
        data["lambda"] = "1/50"
        result = packing(data)
        self.assertTrue(result["both_excluded"])
        for tip in result["tips"]:
            row, = tip["probes"]
            pair = row["contributing_secant"]
            z, b = pair["Z"], pair["B"]
            w, d = b["r"]-z["r"], z["height"]-b["height"]
            c = w-b["height"]
            self.assertTrue(0 < z["r"] < b["r"] < 1)
            self.assertTrue(row["cutoff"] < c <= row["H"])
            self.assertTrue(b["r"] < row["R"]+min(c, d))
            self.assertGreater(d, w/50)
            self.assertEqual(row["threshold"], F(21, 20000)-row["R"]*row["W"]/50)

    def test_no_positive_threshold(self):
        data = example()
        data["lambda"] = "100"
        report = packing(data)
        self.assertFalse(report["both_excluded"])
        row, = report["tips"][0]["probes"]
        self.assertLess(row["threshold"], 0)
        self.assertFalse(row["failures"])
        self.assertIsNone(row["contributing_secant"])

    def test_zero_envelope(self):
        d = dict(tips=[0, 2], probes=[1],
                 polygon=[[0, 0], [20, 2], [100, 0], [50, -5]])
        row, = packing(d)["tips"][0]["probes"]
        self.assertEqual(row["F"], dict(integral=F(0), pieces=[]))
        self.assertEqual(row["G"], row["F"])
        self.assertIsNone(row["contributing_secant"])
        self.assertEqual(row["failures"], ["F", "G"])

    def test_folds_and_cut_prefix(self):
        data = dict(tips=[0, 4], probes=["5/2"],
                    polygon=[[0, 0], [35, 15], [20, 5], [40, 4],
                             [100, 0], [70, -2], [15, -2], [18, -5]])
        row, = packing(data)["tips"][0]["probes"]
        self.assertEqual(row["R"], F(3, 10))
        self.assertEqual(row["height"], F(9, 200))
        self.assertEqual(row["H"], F(9, 70))
        self.assertEqual(_restricted_peak([(0,F(0),F(0)), (1,F(8),F(2)), (2,F(2),F(0))]),
                         F(1, 2))

    def test_cell_strictness_and_same_edge(self):
        z = edge("1/10", "1/10", "1/10", "1/5")
        b = edge("3/10", "1/20", "3/10", "1/25")
        R = F(1, 2)
        # c ranges over [3/20,4/25]. A face with c=H is admissible.
        self.assertIsNotNone(_cell(z, b, False, R, F(3, 20), F(1, 10), F(0)))
        self.assertIsNone(_cell(z, b, False, R, F(1, 4), F(4, 25), F(0)))
        sloping = edge("1/20", "1/10", "2/5", "1/100")
        self.assertIsNotNone(_cell(sloping, sloping, True, R, F(1, 4), F(1, 10), F(0)))
        back = sloping[::-1]
        self.assertIsNone(_cell(back, back, True, R, F(1, 4), F(1, 10), F(0)))

    def test_roof_and_slope_change(self):
        one, two, zero = F(1), F(2), F(0)
        first = list(_roof([(zero,zero),(one,one),(two,zero),(one,zero)], two))
        second = [(zero,two,zero,F(1,2))]
        both = _combine(first, second)
        self.assertEqual([p[0] for p in both], [0,F(1,2),1,F(3,2)])
        for i in range(1, 40):
            x = F(i, 20)
            y = max(m*x+c for a,b,m,c in both if a <= x <= b)
            self.assertEqual(y, max(F(1, 2), 1-abs(1-x)))

    def test_validation_and_stdin(self):
        for update in ({"cutoff_fraction": 0}, {"cutoff_fraction": 1},
                       {"lambda": -1}, {"tips": [0, 0]}, {"probes": [0]}):
            with self.subTest(update=update), self.assertRaises(ValueError):
                packing({**example(), **update})
        run = subprocess.run([sys.executable, str(HERE/"packing.py"), "-"],
                             input=json.dumps(example()), text=True,
                             capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), json.loads(json.dumps(packing(example()), default=str)))


if __name__ == "__main__":
    unittest.main()
