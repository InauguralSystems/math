from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from completiongate import check
from endpoint import sub
from variation import lerp


class CompletionGateTests(unittest.TestCase):
    def test_open_corner(self):
        example = Path(__file__).with_name("examples") / "completiongate.json"
        hit, overlap, miss, tip = check(json.loads(example.read_text()))["segments"]
        for probe in hit, overlap, miss:
            self.assertTrue(probe["disjoint_from_trace"])
            self.assertEqual(probe["including_collapsed"],
                             [p["interval"] for p in probe["nondegenerate"]])
        self.assertEqual(hit["including_collapsed"], [[F(1, 2), F(1, 2)]])
        sample = hit["nondegenerate"][0]["witness"]
        self.assertEqual(sample["D"], (F(1, 2), F(1, 2)))
        self.assertEqual(sample["clocks"], [F(1, 2), 1, F(3, 2)])
        self.assertEqual(sample["side_squared"], F(1, 4))
        self.assertEqual(overlap["including_collapsed"], [[0, 1]])
        self.assertEqual(overlap["nondegenerate"][0]["closed"], [True, True])
        self.assertEqual(miss["including_collapsed"], [])
        self.assertEqual(tip["on_trace"], [[0, 0]])
        self.assertEqual(tip["nondegenerate"][0]["interval"], [0, 1])
        self.assertEqual(tip["nondegenerate"][0]["closed"], [False, True])

    def test_collinear_overlap_only_collapses(self):
        probe, = check(dict(path=[[0, 0], [1, 0]],
                            segments=[[[-1, 0], [3, 0]]]))["segments"]
        self.assertEqual(probe["on_trace"], [[F(1, 4), F(1, 2)]])
        self.assertEqual(probe["including_collapsed"], probe["on_trace"])
        self.assertEqual(probe["nondegenerate"], [])

    def test_polygon_both_types_at_same_point(self):
        probe, = check(dict(polygon=[[0, 1], [0, 0], [1, 0]],
                            segments=[[[0, 0], [1, 0]]]))["segments"]
        self.assertEqual(probe["on_trace"], [[0, 1]])
        self.assertEqual([p["interval"] for p in probe["nondegenerate"]],
                         [[t, t] for t in (0, F(1, 3), F(1, 2))])

    def test_separate_crossings_and_witnesses(self):
        polygon = [[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]
        probe, = check(dict(polygon=polygon,
                            segments=[[["1/4", "1/3"], ["3/4", "1/3"]]]))["segments"]
        self.assertTrue(probe["disjoint_from_trace"])
        self.assertEqual(probe["including_collapsed"], [[F(i, 6)]*2 for i in (1, 5)])
        self.assertEqual(len(probe["nondegenerate"]), 2)
        for part in probe["nondegenerate"]:
            sample = part["witness"]
            self.assertEqual(part["interval"], [sample["t"]]*2)
            self.assertEqual(sample["D"], lerp(*probe["segment"], sample["t"]))
            for label, clock in zip("ABC", sample["clocks"]):
                i = min(3, int(clock))
                self.assertEqual(sample[label], lerp(polygon[i], polygon[i+1], clock-i))
            x, y = sub(sample["B"], sample["A"])
            self.assertEqual(sub(sample["C"], sample["B"]), (-y, x))
            self.assertEqual(sub(sample["C"], sample["D"]), (x, y))
            self.assertGreater(sample["side_squared"], 0)

    def test_subdivision_and_reverse_probe(self):
        probe, = check(dict(path=[[0, 1], [0, "1/3"], [0, 0], [1, 0]],
                            segments=[[[2, 2], [0, 0]]]))["segments"]
        part, = probe["nondegenerate"]
        self.assertEqual(part["interval"], [F(1, 2), 1])
        self.assertEqual(part["closed"], [True, False])
        self.assertEqual(probe["on_trace"], [[1, 1]])

    def test_invalid_input(self):
        for segments in ([], [[[0, 0], [0, 0]]], [[[0, 1]]]):
            with self.assertRaises(ValueError):
                check(dict(path=[[0, 0], [1, 0]], segments=segments))
        with self.assertRaises(ValueError):
            check(dict(path=[[0, 0], [2, 0], [1, 0]], segments=[[[0, 1], [1, 1]]]))


if __name__ == "__main__":
    unittest.main()
