"""Proof draft A101 / L124. Endpoint tests from triple itineraries."""
from itertools import permutations, product
import json
from pathlib import Path
import unittest

from slitmarks import audit, check, _itinerary, _rotation, _selected


DEMO = json.loads((Path(__file__).parent/"examples/slitmarks.json").read_text())


class SlitTests(unittest.TestCase):
    def test_reverse_square(self):
        record = check(DEMO)
        self.assertEqual(record["order"], "ADCB")
        self.assertEqual(record["status"], "Proof draft")
        self.assertEqual([r["defects"] for r in record["readings"]],
                         [(0, 0, 0, 0, 0), (0, 0, 1, 1, 1), (-1, 0, 1, 0, 0), (-1, -1, 0, 0, -1)])
        self.assertEqual([r["retained"] for r in record["readings"]], [True, True, False, True])
        self.assertEqual(record["triples_by_omission"]["A"]["itinerary"], "C")

    def test_convex(self):
        record = check(dict(xy=[[0, 0], [2, 0], [2, 2], [0, 2]], times=[3, 0, 1, 2]))
        for row in record["readings"]:
            self.assertTrue(row["retained"])
            self.assertEqual(row["defects"], (0,)*5)

    def test_rotating_and_reversing_clocks(self):
        original = check(DEMO)["readings"]
        pts = DEMO["polygon"]
        for k in range(len(pts)):
            for step in (-1, 1):
                moved = [pts[(k+j*step) % len(pts)] for j in range(len(pts))]
                times = [(t-k)*step for t in DEMO["times"]]
                self.assertEqual(check(dict(polygon=moved, times=times))["readings"], original)

    def test_fractional_clock(self):
        p = [[-1, 0], [1, 0], [1, 2], [-1, 2], [-1, 0]]
        result = check(dict(polygon=p, times=["1/2", "3/2", "5/2", "7/2"]))
        self.assertTrue(all(r["retained"] for r in result["readings"]))

    def test_itineraries(self):
        for length in range(8):
            for seq in product("ABC", repeat=length):
                if any(x == y for x, y in zip(seq, seq[1:])):
                    continue
                cuts = "".join(("Aa" if x == "A" else "bB")[i % 2]
                               for i, x in enumerate(seq) if x != "B")
                self.assertEqual(_itinerary("ABC", cuts, length % 2 == 0), "".join(seq))
                counts = {x: sum(1 if j % 2 else -1 for j, c in enumerate(seq) if c == x)
                          for x in "ABC"}
                for x, y in permutations("ABC", 2):
                    if counts[x] == counts[y] == 0:
                        self.assertEqual(x in seq, y in seq)

    def test_branch_information(self):
        self.assertEqual(_itinerary("ABC", "abAB", True), "BACBAC")
        self.assertEqual(_itinerary("ABC", "", True), "")

    def test_rotations(self):
        for neg in (0, 1):
            for vals in product(range(-1, 2), repeat=5):
                w = vals
                for _ in range(4):
                    w = _rotation(w, neg)
                self.assertEqual(w, vals)
        self.assertTrue(_selected((2, 2, 0, 0, 2)))
        self.assertFalse(_selected((2, 2, 0, 0, 1)))

    def test_audit(self):
        report = audit(3)
        self.assertEqual(len(report["orbits"]), 12)
        self.assertEqual(report["orbits"]["N0"], 36)
        self.assertEqual(report["patterns"], 388)

    def test_bad_inputs(self):
        for times in [None, [0, 1, 2], [0, 0, 0, 0], [0, 1, 2, 3], [0, 3, 2, "1/3"]]:
            with self.assertRaises(ValueError):
                check(dict(DEMO, times=times))
        with self.assertRaises(ValueError):
            audit(0)


if __name__ == "__main__":
    unittest.main()
