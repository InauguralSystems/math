"""Proof draft A97 / L120. Test all choices of long gaps and chronological names."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
import unittest

from seam import check, conflict, readings, reversal


def cases(start, end):
    for names in permutations("UPQ"):
        for i, j in combinations(range(3), 2):
            limits = [[], [], []]
            limits[i], limits[j] = [start], [end]
            yield list(readings("".join(names), limits))


class SeamTests(unittest.TestCase):
    def test_all_single_orders(self):
        for a, b in product((F(-1, 3), F(0), F(1, 3)), repeat=2):
            for group in cases(a, b):
                self.assertEqual(conflict([group]) is None, a <= b)

    def test_pair_orders_including_ties(self):
        ticks = [F(i, 5) for i in range(4)]
        cache = {(a, b): list(cases(a, b)) for a, b in combinations_with_replacement(ticks, 2)}
        for (a, b), (c, d) in combinations_with_replacement(cache, 2):
            interlace = a <= c <= b <= d or c <= a <= d <= b
            for first, second in product(cache[a, b], cache[c, d]):
                self.assertEqual(conflict([first, second]) is None, interlace)

    def test_translated_reversal(self):
        a = dict(lower=F(4, 5), upper=F(7, 5))
        b = dict(lower=F(-5, 3), upper=F(-1, 2))
        self.assertEqual(reversal(a, b), 2)
        self.assertEqual(reversal(b, a), -2)
        self.assertIsNone(reversal(a, dict(lower=F(-1, 5), upper=F(-3, 5))))

    def test_middle_has_two_limits(self):
        family = {"order": "UPQ", "limits": [[0], [".1", ".4"], [".6"]]}
        report = check(dict(families=[family]))
        self.assertTrue(report["compatible"])
        self.assertEqual(report["status"], "Proof draft")
        family["limits"][0] = ["1/5"]
        self.assertFalse(check(dict(families=[family]))["compatible"])

    def test_wrapping(self):
        a = dict(order="PUQ", limits=[["9/10"], ["11/10"], []])
        b = dict(order="QUP", limits=[[0], ["1/4"], []])
        self.assertTrue(check(dict(families=[a, b]))["compatible"])
        b["limits"][0] = ["1/5"]
        r = check(dict(families=[a, b]))
        self.assertFalse(r["compatible"])
        self.assertIn("reversal", r)

    def test_strict_interlacing(self):
        def entries(a, b):
            for names in permutations("UPQ"):
                order = "".join(names)
                for k in range(3):
                    times = [[a], [b]]
                    times.insert(k, [])
                    omitted = frozenset((order[k], order[(k+1) % 3]))
                    yield (omitted, order in ("UPQ", "PQU", "QUP"),
                           dict(order=order, limits=times))
        passes = 0
        for (u, pos1, a), (v, pos2, b) in product(entries(0, "1/2"), entries("1/4", "3/4")):
            r = check(dict(families=[a, b]))
            self.assertNotIn("reversal", r)
            if r["compatible"]:
                self.assertEqual(u, v)
                self.assertNotEqual(u, frozenset("UQ"))
                self.assertNotEqual(pos1, pos2)
                passes += 1
            else:
                self.assertIn("alternating", r)
        self.assertEqual(passes, 18)

    def test_right_middle_limit_is_unique(self):
        for order in ["PQU", "PUQ"]:
            f = dict(order=order, limits=[[0], [".1", ".4"], [".6"]])
            self.assertFalse(check(dict(families=[f]))["compatible"])
            f["limits"][1] = [".1"]
            self.assertTrue(check(dict(families=[f]))["compatible"])

    def test_invalid_data(self):
        valid = dict(order="PQU", limits=[[0], [0], []])
        for bad in [None, [], {}, dict(families=[]), dict(families=[42])]:
            with self.assertRaises(ValueError):
                check(bad)
        for bad in [dict(order="UUQ"), dict(limits=[[0], [1], []]),
                    dict(limits=[["1/0"], [0], []]), dict(limits=[[0], [], []])]:
            with self.assertRaises(ValueError):
                check(dict(families=[{**valid, **bad}]))


if __name__ == "__main__":
    unittest.main()
