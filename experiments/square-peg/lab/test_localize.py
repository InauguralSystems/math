"""Proof draft A78 / L101."""
import json
from pathlib import Path
import unittest

import localize as loc


class ArcTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = json.loads((Path(__file__).parent / "examples/localize.json").read_text())
        cls.report = loc.check(data)

    def test_notch(self):
        arc, = self.report["nonsupport"]
        self.assertEqual(arc["arc"], (2, 4))
        self.assertEqual(arc["quarter_turn_blocked"], [1])
        self.assertEqual(len(arc["blocks"]["first"]), 2)
        self.assertEqual(len(arc["blocks"]["second"]), 1)
        self.assertFalse(self.report["forces_odd_origin_if_square_free"])

    def test_endpoint_is_excluded(self):
        self.assertFalse(self.report["requested"]["blocks"]["first"])
        self.assertEqual(loc._open_arc(5, 4, 1), {0, 5, 9})

    def test_convex_and_wrap(self):
        r = loc.check(dict(polygon=[[0, 0], [3, 0], [0, 3]], arc=[2, 0]))
        self.assertFalse(r["nonsupport"])
        self.assertTrue(r["forces_odd_origin_if_square_free"])
        self.assertEqual(r["requested"]["quarter_turn_blocked"], [1])
        self.assertEqual({v["sign"] for v in r["charges"] if v["kind"] == "side"}, {-1, 1})

    def test_support_runs(self):
        p = [(1, 1), (0, 3), (0, 0), (1, 0), (3, 0), (3, 3), (1, 1)]
        self.assertEqual(loc._pockets(p), [(5, 1)])

    def test_bad_arc(self):
        for pair in [(0, 0), (-1, 2), (0, 3), ("1", 2), (True, 0)]:
            with self.assertRaises(ValueError):
                loc._open_arc(3, *pair)


if __name__ == "__main__":
    unittest.main()
