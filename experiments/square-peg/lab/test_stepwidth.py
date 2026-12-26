"""Projection cuts on polygons, including a double anchor and opposite signs."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from itinerary import Irregular, _at
from rootcuts import Poly
from stepwidth import check


def example(name):
    return json.loads((Path(__file__).parent/"examples"/(name+".json")).read_text())


class StepWidthTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = example("stepwidth")
        cls.out = check(cls.data, details=True)

    def test_nonzero_changes(self):
        rows = self.out["rows"]
        self.assertEqual([r["degree"] for r in rows], [0, 1, 2])
        self.assertEqual([r["contacts"] for r in rows], [0, 1, 2])
        self.assertEqual(sorted(label["width"] for label in rows[-1]["square_labels"]),
                         [F(189355837066, 452573193), F(63954310527, 150857731)])
        self.assertEqual(self.out["changes"], [
            dict(lower=418, upper=420, labels=1, positive=0, negative=1),
            dict(lower=420, upper=425, labels=1, positive=1, negative=0),
        ])

    def test_anchors_and_roots(self):
        poly = self.data["polygon"]
        anchors = []
        for row in self.out["rows"]:
            for hit in row["hits"]:
                anchors.append((hit["anchor"], hit["extreme"]))
                x, _ = _at(poly+poly[:1], hit["clock"])
                self.assertEqual(poly[hit["opposite"]][0]-x, hit["side"]*row["width"])
                self.assertEqual(int(hit["clock"]), hit["edges"][0 if hit["anchor"] == "V" else 3])
                p = Poly(hit["coefficients"])
                a, b = hit["interval"]
                self.assertTrue(0 < a <= b < 1)
                self.assertLessEqual(p(a)*p(b), 0)
        self.assertCountEqual(anchors, [("V", "max"), ("R", "max"), ("V", "min")])

    def test_reversed_rescaled_normal_and_seam(self):
        poly = self.data["polygon"]
        data = dict(polygon=poly[2:]+poly[:2], normal=["-1/2", 0],
                    widths=["425/2", 210, 209, 210])
        out = check(data)
        self.assertEqual([(r["positive"], r["negative"]) for r in out["rows"]],
                         [(0, 0), (1, 0), (1, 1)])

    def test_cancellation_and_vertex_band(self):
        data = dict(example("fourgood"), normal=[1, 0], widths=[223, 250, 256, 287, 288])
        out = check(data, details=True)
        row = out["rows"][1]
        self.assertEqual(row["degree"], 0)
        self.assertCountEqual([h["sign"] for h in row["hits"]], [-1, 1])
        self.assertEqual({h["anchor"] for h in row["hits"]}, {"R"})
        self.assertEqual({h["extreme"] for h in row["hits"]}, {"min"})
        # An interior pair of vertices has height difference 243.
        self.assertFalse(any(band["lower"] == 223 for band in out["changes"]))
        self.assertEqual(out["changes"][-1],
                         dict(lower=287, upper=288, labels=1, positive=-1, negative=0))

    def test_double_anchor(self):
        # V=(0,0), R=(0,5), S=(4,-3), Q=(4,8) are on the four open edges.
        # Both endpoints attain the minimum. The opposite vertex is (6,2).
        data = dict(polygon=[["-10/7", "20/7"], ["26/9", "-52/9"], [6, 2], ["10/3", 10]],
                    normal=[1, 0], widths=[6])
        with self.assertRaisesRegex(Irregular, "base piece endpoint"):
            check(data)
        out = check(dict(data, widths=["59/10", "61/10"]))
        self.assertEqual([(r["contacts"], r["degree"]) for r in out["rows"]], [(2, 0), (4, 0)])

    def test_exceptional_cuts(self):
        with self.assertRaisesRegex(Irregular, "vertex height difference"):
            check(dict(self.data, widths=[427]))
        with self.assertRaisesRegex(Irregular, "square on a width cut"):
            check(dict(self.data, widths=["189355837066/452573193"]))

    def test_rejected_inputs(self):
        for widths in ([], [0], [-1], [687], [688], [True], [12.5], ["1/0"]):
            with self.subTest(widths=widths), self.assertRaises(ValueError):
                check(dict(self.data, widths=widths))
        with self.assertRaisesRegex(ValueError, "nonzero"):
            check(dict(self.data, normal=[0, 0]))
        with self.assertRaisesRegex(ValueError, "distinct"):
            check(dict(self.data, normal=[52, 295]))
        with self.assertRaisesRegex(ValueError, "positive"):
            check(dict(self.data, polygon=self.data["polygon"][::-1]))
