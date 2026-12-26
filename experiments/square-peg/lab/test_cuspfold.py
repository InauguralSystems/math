"""Proof draft A167. Exact inverse sets on the generated path."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from cuspfold import _fiber, check
from cuspray import _banks


class CuspFoldTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"cuspfold.json").read_text())
        cls.row = check(cls.data, True)["rows"][0]

    def test_one_sided(self):
        self.assertEqual((self.row["drop"], self.row["rise"], self.row["upper_min"]),
                         (F(1, 2), 2, -5))

    def test_full_interval(self):
        event = self.row["fibers"][0]
        self.assertEqual(event["intervals"], [[4, 6]])
        self.assertEqual([(e["q"], e["x"]) for e in event["endpoints"]], [(8, 8), (9, 11)])

    def test_scales(self):
        fibers = self.row["fibers"]
        self.assertEqual([i for i, t in enumerate(fibers) if t["intervals"]], [0, 1, 6, 11])
        self.assertEqual(fibers[6]["intervals"], [[F(51, 16)]*2])
        self.assertEqual(fibers[11]["intervals"], [[6, 6]])

    def test_extra_knot(self):
        bank = self.data["cases"][0]["banks"]
        rows = _banks(dict(banks=bank[:5]+[["17/2", "1/6", 5]]+bank[5:]))
        self.assertEqual(_fiber(rows, F(4), F(4)), [[4, 6]])

    def test_invalid_data(self):
        case = self.data["cases"][0]
        for patch in (dict(scales=[0]), dict(probes=[[-1, 0]]),
                      dict(banks=[[0, 0, 0], [1, -1, 2]])):
            with self.assertRaises(ValueError):
                check(dict(cases=[dict(case, **patch)]))


if __name__ == "__main__":
    unittest.main()
