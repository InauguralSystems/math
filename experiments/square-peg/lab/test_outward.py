"""Proof draft A100 / L123. Test the outward-ray counts and lifted directions."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from outward import check, _hits, _ordered, _reduce, _blocks


DEMO = json.loads((Path(__file__).parent/"examples/outward.json").read_text())


class OutwardTests(unittest.TestCase):
    def test_signed_hits(self):
        r = check(DEMO)
        self.assertEqual(r["status"], "Proof draft")
        self.assertEqual(r["supports"], [True, True])
        self.assertEqual((r["alpha"]["word"], r["beta"]["word"]), ("", "RL"))
        self.assertEqual(r["RL_sum"], 1)
        self.assertEqual([x["sign"] for x in r["lifts"]["pairs"]], [1, -1, 1])
        self.assertEqual(r["lifts"]["degree"], 1)
        self.assertEqual(r["beta"]["witnesses"]["RL"]["squared_ratios"],
                         [2, F(121, 16), F(25, 16)])

    def test_reversed_subdivision(self):
        poly = DEMO["polygon"]
        poly = [poly[0], [8, 0], *poly[3:]]
        r = check(dict(xy=[poly[0], *poly[:0:-1], poly[0]], times=[0, "17/2"]))
        self.assertEqual(r["orientation"], "cw")
        self.assertEqual(r["side_squared"], 16)
        self.assertEqual(r["lifts"]["degree"], 1)

    def test_rigid_motion(self):
        p = [[F(5-y, 3), F(x+1, 3)] for x, y in DEMO["polygon"]]
        r = check(dict(polygon=p, times=[0, 1]))
        self.assertEqual(r["side_squared"], F(16, 9))
        self.assertEqual(r["beta"], check(DEMO)["beta"])

    def test_spiral_corrections(self):
        p = [[0, 0], [4, 0], [11, 0], [11, 10], [9, 10], [9, 1], [2, 1], [2, 6],
             [7, 6], [7, 3], [6, 3], [6, 5], [3, 5], [3, 2], [8, 2], [8, 10],
             [-4, 10], [-4, 0]]
        lifts = check(dict(polygon=p, times=[0, 1]))["lifts"]
        pairs = lifts["pairs"]
        self.assertEqual(len(pairs), 5)
        self.assertEqual(
            [(x["clocks"], x["turns"], x["sign"]) for x in pairs if any(x["turns"])],
            [([F(26, 3), F(83, 5)], [0, 0, 0, 0, 0, -1, 0, 0, 0], -1),
             ([F(21, 2), F(83, 5)], [0, 0, 0, 0, 0, -1, 0, 0, 0], 1)])
        self.assertEqual(lifts["degree"], 1)

    def test_split(self):
        poly = [[0, 0], [8, -4], [8, 8], [3, 8], [3, 2], [4, 0],
                [1, 2], [1, 8], [-4, 8], [-4, 4]]
        r = check(dict(polygon=poly, times=[0, 5]))
        self.assertEqual((r["alpha"]["word"], r["beta"]["word"]), ("R", "L"))
        self.assertEqual(r["RL_sum"], 0)
        self.assertEqual(r["supports"], [True, False])

    def test_forward_hits(self):
        p = [[0, 0], [8, -4], [8, 8], [-4, 8], [-4, 3],
             [1, 3], [1, 2], [4, 0], [1, 1], [-5, 2]]
        r = check(dict(polygon=p, times=[0, 7]))
        self.assertEqual(r["alpha"]["word"], "RL")
        self.assertEqual(r["alpha"]["degrees"]["RL"], 1)
        self.assertEqual(r["beta"]["word"], "")

    def test_flat_crossing_and_tangent(self):
        p = [(0, 0, 0), (1, 4, 1), (2, 2, 1), (3, 2, 2),
             (4, -1, 1), (5, -2, 2), (6, -3, 0)]
        hits = list(_hits(p))
        self.assertEqual([x["letter"] for x in hits], ["R", "L"])
        self.assertEqual([x["at"] for x in hits], [1, F(11, 2)])

    def test_reduction_and_concatenation(self):
        for letters in product("RrLl", repeat=5):
            w = "".join(letters)
            for pattern in ("RL", "LR", "RLR", "LRLR"):
                self.assertEqual(_ordered(w, pattern), _ordered(_reduce(w), pattern))
            u, v = w[:2], w[2:]
            self.assertEqual(_ordered(w, "RL"), _ordered(u, "RL")+_ordered(v, "RL")
                             +_ordered(u, "R")*_ordered(v, "L"))
        self.assertEqual(_blocks("RRlllrrL"), "RLRL")
        self.assertEqual(_ordered("RRlllrrL", "RLRL"), 12)

    def test_invalid_chords(self):
        for pair in ([0, 10], ["x", 1], [True, 2], [0], [0, 2], None):
            with self.assertRaises(ValueError):
                check(dict(DEMO, times=pair))


if __name__ == "__main__":
    unittest.main()
