"""L204. Opposite gap faces, nonzero reverse degree and straight controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from itinerary import Irregular
from rootcuts import Poly
from stepbalance import check


def example(name):
    return json.loads((Path(__file__).parent/"examples"/(name+".json")).read_text())


class StepBalanceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = example("stepbalance")
        out = check(cls.data, details=True, balance=True)
        cls.rows, cls.bands = out["rows"], out["ranges"]

    def test_notch(self):
        self.assertEqual(self.data["polygon"], example("stepgap")["polygon"])
        self.assertEqual([r["gap"] for r in self.rows], [F(33, 4), F(17, 2), F(35, 4), 9])
        self.assertEqual([r["reverse"] for r in self.rows], [0, -1, -1, 0])
        self.assertEqual([r["forward"] for r in self.rows], [0, -1, -1, 1])
        self.assertEqual([r["steps"] for r in self.rows], [0, 0, 0, 1])
        self.assertEqual([r["contacts"] for r in self.rows], [0, 1, 1, 0])

    def test_both_gap_faces(self):
        self.assertEqual([r["change"] for r in self.bands], [-1, 0, 1, 0])
        self.assertEqual([r["labels"] for r in self.bands], [1, 0, 1, 2])
        neg = dict(gap=F(108649, 13083), sign=-1)
        pos = dict(gap=F(830453, 93316), sign=1)
        self.assertEqual([r["square_labels"] for r in self.bands],
                         [[neg], [], [pos], [neg, pos]])

    def test_reverse_root_sign(self):
        for row, last in zip(self.rows[1:3], (8, 9)):
            hit, = row["hits"]
            self.assertEqual(hit["edges"], [0, 1, 7, last])
            polynomial = Poly(hit["coefficients"])
            left, right = hit["interval"]
            self.assertTrue(0 < left <= right < 1)
            self.assertLessEqual(polynomial(left), 0)
            self.assertGreaterEqual(polynomial(right), 0)
            self.assertEqual(len(polynomial), 3)
            self.assertTrue(all(polynomial.derivative()(x) > 0 for x in (left, right)))
            self.assertEqual(hit["sign"], -1)

    def test_origin_and_seam(self):
        # Move the start into the arc so that the same V,R span wraps.
        p = self.data["polygon"]
        out = check(dict(polygon=p[4:]+p[:4], ranges=[[0, "17/2"]]), details=True)
        row, = out["rows"]
        self.assertEqual(out["ranges"][0]["change"], -1)
        self.assertEqual(row["hits"][0]["edges"], [6, 7, 3, 4])

    def test_straight_terms(self):
        data = dict(example("fourgood"), gaps=["57/10"])
        row, = check(data, balance=True)["rows"]
        self.assertEqual((row["reverse"], row["steps"], row["forward"]), (0, 1, 1))
        self.assertEqual((row["circular_contacts"], row["flat_degree"]), (12, -3))

    def test_squares_on_cuts(self):
        for a, b in (("108649/13083", "17/2"), ("35/4", "830453/93316")):
            with self.assertRaisesRegex(Irregular, "reverse square"):
                check(dict(self.data, ranges=[[a, b]]))
        # A forward square is only a boundary obstruction for the extra comparison.
        positive = dict(example("stepgap"), gaps=["877739/271564"])
        self.assertEqual(check(positive)["rows"][0]["reverse"], 0)
        with self.assertRaisesRegex(Irregular, "square"):
            check(positive, balance=True)

    def test_rejected_inputs(self):
        for ranges in ([], [[0, 10]], [[7, 7]], [[-1, 7]], [[2, 1]], [[0, "1/0"]],
                       [[1, 1.1]], [[1, True]], [[1]], [1]):
            with self.subTest(ranges=ranges), self.assertRaises(ValueError):
                check(dict(self.data, ranges=ranges))
        for gap in (0, 10, False, 8.5):
            with self.subTest(gap=gap), self.assertRaises(ValueError):
                check(dict(self.data, gaps=[gap]))
        with self.assertRaisesRegex(ValueError, "positive"):
            check(dict(self.data, polygon=self.data["polygon"][::-1]))
