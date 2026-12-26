"""L201. Degree checks on both sides of the straight configuration."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from itinerary import Irregular, _at
from endpoint import sub
from stepgap import _flat_counts, check


def example(name):
    return json.loads((Path(__file__).parent/"examples"/(name+".json")).read_text())


class StepGapTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = example("fourgood")
        cls.rows = check(cls.data, True)["rows"]

    def test_spans(self):
        self.assertEqual([r["degree"] for r in self.rows], [0, 1, 1, 1, 1, 1])
        self.assertEqual([r["circular_hits"] for r in self.rows], [0, 1, 1, 1, 9, 12])

    def test_flat_contributions(self):
        row = self.rows[-1]
        self.assertEqual(sum(h["sign"] for h in row["hits"]), 4)
        blocks = [b for b in row["flat"] if "interval" in b]
        self.assertEqual([b["sign"] for b in blocks], [0, -1, -1, -1, 0, 1])
        point, = [b for b in row["flat"] if "clocks" in b]
        self.assertEqual(point["sign"], -1)
        poly = [tuple(map(F, p)) for p in self.data["polygon"]]
        v, s, q, r = [_at(poly+poly[:1], t) for t in point["clocks"]]
        self.assertEqual(sub(v, s), sub(r, v))
        self.assertEqual(sub(r, v), sub(q, r))

    def test_reverse_class(self):
        row, = check(example("stepgap"))["rows"]
        self.assertEqual((row["positive"], row["reverse"]), (-1, -1))
        self.assertEqual((row["degree"], row["circular_hits"]), (0, 6))

    def test_zero_width_interval(self):
        poly = [tuple(map(F, v)) for v in [(0, 0), (3, 0), (1, 2), (0, 0)]]
        with self.assertRaisesRegex(Irregular, "flat interval or vertex"):
            _flat_counts(poly, F(8, 3))
