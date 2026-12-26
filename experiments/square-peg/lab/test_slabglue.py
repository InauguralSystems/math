"""Proof draft A137. Check turns, strict inequalities, and both moving legs."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from archull import check as hull_check
from slabglue import _positive, check


def example(name):
    return json.loads((Path(__file__).parent/"examples"/(name+".json")).read_text())


class SlabGlueTest(unittest.TestCase):
    def test_needed_suffix_bound(self):
        data = example("slabglue")
        result = check(data, True)
        self.assertEqual(result["marks"], [0, 6, 8, 9, 10])
        self.assertEqual(result["gaps"], 2)
        self.assertTrue(result["certifies_cyclic_square"])
        row = result["joins"][1]
        self.assertEqual(row["incoming"], "suffix bound")
        self.assertEqual(row["incoming_example"]["point"], (-4, F(54, 7)))
        self.assertEqual(row["outgoing"], "first support")
        self.assertTrue(hull_check(dict(data, marks=result["marks"]))["certifies_cyclic_square"])

    def test_large_turn_unresolved_both_orientations(self):
        p = [(-120, 0), (-80, 60), (-2, 60), (-5, 40), (-60, 38), (-60, 5),
             (0, 0), (-1, 10), (0, 20), (0, 120), (-120, 120)]
        for poly, mark, leg in [(p, 6, "incoming"),
                                ([(x, -y) for x, y in reversed(p)], 4, "outgoing")]:
            result = check(dict(polygon=poly), True)
            self.assertEqual(result["unresolved"], [mark])
            row, = [z for z in result["joins"] if z["mark"] == mark]
            self.assertEqual(row[leg], "unresolved")
            trial = row[leg+"_example"]
            j = trial["edge"] + (mark if leg == "outgoing" else 0)
            t = trial["parameter"]
            self.assertEqual(trial["point"], tuple((1-t)*a+t*b for a, b in zip(poly[j], poly[j+1])))
            self.assertEqual(hull_check(dict(polygon=poly, marks=result["marks"]))["failed_edges"], 2)

    def test_touching_intervals(self):
        self.assertIsNone(_positive([F(1), F(-1)], [F(-1), F(1)]))
        tiny = F(1, 10**40)
        t = _positive([F(1), F(-1)], [F(-1), 1+tiny])
        self.assertTrue(1/(2+tiny) < t < F(1, 2))

    def test_angle_equality_and_shift(self):
        poly = example("archull")["polygon"]
        shifted = poly[2:] + poly[:2]
        result = check(dict(polygon=shifted), True)
        self.assertEqual(len(result["joins"]), 8)
        self.assertTrue(all(row["rule"] == "small turn" for row in result["joins"]))
        self.assertTrue(result["certifies_cyclic_square"])

    def test_projection_overrun(self):
        poly = [(0, 0), (3, 1), (2, 0), (5, 0), (5, 4), (0, 4)]
        result = check(dict(polygon=poly))
        self.assertFalse(result["certifies_cyclic_square"])
        self.assertEqual(result["slab_failure"]["projection"], F(3, 2))

    def test_triangle_and_reversal(self):
        poly = [(0, 0), (6, 0), (1, 1)]
        self.assertTrue(check(dict(polygon=poly))["certifies_cyclic_square"])
        with self.assertRaises(ValueError):
            check(dict(polygon=poly[::-1]))


if __name__ == "__main__":
    unittest.main()
