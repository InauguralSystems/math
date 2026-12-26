"""Directed action checks for labeled squares and connected families."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from directed import check


LAB = Path(__file__).resolve().parent


def example(name):
    return json.loads((LAB/"examples"/(name+".json")).read_text())


class DirectedTest(unittest.TestCase):
    def test_translation_gap(self):
        result = check(example("translation-gap"))
        area = result["area"]
        self.assertEqual(area, F(299, 20))
        self.assertEqual(len(result["rows"]), 5)
        # An inner disk of radius 57/100 gives alpha > 1/2. The
        # translation by (1,1) gives alpha <= 1. See L325.
        self.assertGreater(F(31, 10)*F(57, 100)**2, 1)
        choices = [(area-c, row["sample_side_squared"]) for row in result["rows"]
                   for c in row["actions"] if F(1, 2) < area-c <= 1]
        self.assertEqual(choices, [(F(751, 780), F(2965, 1521))])
        self.assertEqual(1-choices[0][0], F(29, 780))

    def test_square_and_oblong_families(self):
        box = check(example("box"))
        self.assertEqual(box["candidates"], [F(1, 2)])
        self.assertEqual(box["l307_lower"], F(1, 8))
        for a in [F(101, 100), F(4), F(1000)]:
            result = check({"xy": [(0, 0), (a, 0), (a, 1), (0, 1)]})
            row, = result["rows"]
            self.assertTrue(row["family"])
            self.assertCountEqual(row["actions"], [F(1, 2), a-F(1, 2)])
            self.assertEqual(result["min_width_squared"], 1)
            self.assertEqual(result["l307_lower"], min(a*a/8, a/2))
            self.assertEqual(len(result["candidates"]), 1 if a >= 4 else 2)

    def test_stronger_bound(self):
        out = check({"xy": [(0, 0), (F(5, 2), 0), (F(5, 2), 1), (0, 1)]})
        self.assertEqual(out["candidates"], [2])
        self.assertEqual(out["l307_candidates"], [2])
        # At area 7/4, the old bound admits 1/2, but (A-1/2)^2 > 1.
        out = check({"xy": [(0, 0), ("7/4", 0), ("7/4", 1), (0, 1)]})
        self.assertEqual(out["l307_candidates"], [F(1, 2), F(5, 4)])
        self.assertEqual(out["candidates"], [F(5, 4)])
        # Equality at the lower bound must be retained.
        out = check({"xy": [(0, 0), ("3/2", 0), ("3/2", 1), (0, 1)]})
        self.assertEqual(out["candidates"], [F(1, 2), 1])

    def test_clock_wraps(self):
        turns = set()
        for name in ("fourgood", "stepgap"):
            p = example(name)["polygon"]
            result = check({"polygon": p})
            self.assertTrue(result["candidates"])
            for row in result["rows"]:
                turns.add(row["forward_turns"])
                self.assertEqual(sum(row["actions"]), (2-row["forward_turns"])*result["area"])
            for changed in [p[::-1], p[1:]+p[:1], [(x+17, y-9) for x, y in p]]:
                other = check({"polygon": changed})
                self.assertEqual(other["candidates"], result["candidates"])
                self.assertCountEqual([sorted(r["actions"]) for r in result["rows"]],
                                      [sorted(r["actions"]) for r in other["rows"]])
        self.assertEqual(turns, {1, 2, 3})

    def test_triangle_width_and_scaling(self):
        tri = [(0, 0), (3, 0), (0, 4)]
        result = check({"xy": tri})
        self.assertEqual(result["min_width_squared"], F(144, 25))
        self.assertTrue(result["candidates"])
        rotated = [(F(3*x-4*y, 7), F(4*x+3*y, 7)) for x, y in tri]
        other = check({"xy": rotated+rotated[:1]})
        for key in ("l307_lower", "min_width_squared", "area"):
            self.assertEqual(other[key], F(25, 49)*result[key])
        self.assertEqual(other["candidates"], [F(25, 49)*x for x in result["candidates"]])

    def test_small_square_and_cli(self):
        out = subprocess.check_output([sys.executable, "-B", str(LAB/"directed.py"), "-"],
                                      input=json.dumps(example("squarephase")), text=True)
        row = json.loads(out)["rows"][0]
        self.assertEqual(row["sample_side_squared"], "1")
        self.assertEqual(row["actions"], ["20001/2"]*2)

    def test_crossed_input(self):
        with self.assertRaises(ValueError):
            check({"xy": [[0, 0], [1, 1], [0, 1], [1, 0]]})


if __name__ == "__main__":
    unittest.main()
