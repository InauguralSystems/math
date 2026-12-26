"""Proof draft A164. Exact signed passages of three output rays."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from cuspray import _banks, _face, _value, check
from itinerary import Irregular


class CuspRayTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"cuspray.json").read_text())
        cls.rows = check(cls.data, True)["rows"]

    def test_three_rays(self):
        self.assertEqual([r["degree"] for r in self.rows], [0, 0, 0, 2, -1, 0, 2, -2, -1])
        for row in self.rows:
            self.assertEqual(row["degree"], -sum(t["sign"] for t in row["hits"]))
            for events in row["events"].values():
                self.assertEqual(row["degree"], sum(e["sign"] for e in events))

    def test_cancellation(self):
        row = self.rows[5]
        self.assertEqual(row["rectangles"], 6)
        self.assertEqual(row["crossings"], dict(horizontal=0, vertical=2, diagonal=0))

    def test_strict_width_increase(self):
        rows = _banks(self.data)
        for row in self.rows:
            q = row["q"]
            for event in row["events"]["diagonal"]:
                x = event["x"]
                h = _value(rows, q, 2)-_value(rows, x, 1)
                self.assertGreater(h, 0)
                self.assertGreater(min(q, x), h)
                self.assertGreater(_value(rows, q-h, 2)-_value(rows, x-h, 1), h)

    def test_square_face_rejected(self):
        # Horizontal sections of a square from 2 to 4, at heights 0 and 2.
        rows = _banks(dict(banks=[[0, 0, 0], [1, 0, 2], [9, 0, 2]]))
        with self.assertRaisesRegex(Irregular, "square"):
            _face(rows, F(4))

    def test_right_edge_and_input(self):
        for banks, anchors in [([[0, 0, 0], [5, 0, 2]], [4]),
                               ([[0, 0, 0], [1, 1, 1]], ["1/2"]),
                               (self.data["banks"], [7]),
                               (self.data["banks"], [1.5])]:
            with self.assertRaises(ValueError):
                check(dict(banks=banks, anchors=anchors))


if __name__ == "__main__":
    unittest.main()
