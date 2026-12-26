"""Proof draft A126 / L149. Angular reconstruction at a fixed length."""
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
from random import Random
import unittest

from typetable import (ORDERS, PENALTY, PIVOT, PRICE, _clean, _negative, _orbit, _rot,
                       _shift, _valid, check, parities, restore)


DEMO = json.loads((Path(__file__).parent/"examples"/"typetable.json").read_text())


def _add_orbit(out, key, value):
    for i in range(4):
        out[_shift(key, i)] += (-1)**i*value


class TypeTableTests(unittest.TestCase):
    def test_pivots(self):
        orders = {tuple(_negative(_rot(t, i)[:3]) for i in range(4))
                  for t in permutations(range(4))}
        self.assertEqual(orders, set(ORDERS))
        for sign, penalty, price, pivot in [
                (1, PENALTY, PRICE, PIVOT),
                (-1, (1, 2, 0, 2, 0, 3), (1, 0, 2, 0, 2, 3), (0, 4, 1, 2, 3, 5))]:
            self.assertEqual(sorted(pivot), list(range(6)))
            for row in range(6):
                i, bit = divmod(row, 2)
                ranks = {j: d+4*sign*x[i-1]*(i != 2) for j, (x, d) in
                         enumerate(zip(ORDERS, penalty)) if x[i] == bit}
                self.assertEqual(max(ranks.values()), price[row])
                self.assertEqual([k for k, v in ranks.items() if v == price[row]], [pivot[row]])

    def test_synthetic_types(self):
        rng = Random(989)
        result, table = Counter(), Counter()
        for x in ORDERS:
            for _ in range(20):
                a = [rng.randint(-4, 4) for j in range(3)]
                a.append(-sum(x)//2-sum(a))
                b = [rng.randint(-4, 4) for j in range(2)]
                for j in range(2):
                    b.append(b[j]+a[j+1]+a[j+2]+x[j])
                key = x, tuple(a), tuple(b)
                self.assertTrue(_valid(key))
                _add_orbit(result, key, rng.randint(-3, 3))
        for (bits, a, b), m in result.items():
            table[bits[0], a[:3], b[:3]] += m
        self.assertEqual(len(_clean(result)), 372)
        self.assertEqual(restore(table), _clean(result))
        with self.assertRaises(ArithmeticError):
            restore({(0, (0,)*3, (0,)*3): 1})

    def test_half_turn(self):
        for key in [((0,)*4, (2, -2, 2, -2), (0, 1, 0, 1)),
                    ((1,)*4, (0, -1, 0, -1), (2, 3, 2, 3))]:
            self.assertTrue(_valid(key))
            self.assertEqual(len(_orbit(key)), 2)
            big = Counter()
            _add_orbit(big, key, 1)
            self.assertEqual(parities(big, None), Counter({min(big): 1}))

    def test_quarter_turn(self):
        for k in range(-10, 11):
            small = Counter()
            key = (1,)*4, (0, -1, -1, 0), (k, k, k-1, k)
            self.assertTrue(_valid(key))
            _add_orbit(small, key, 1)
            expected = Counter()
            if k:
                expected[(0,)*4, (0,)*4, (0,)*4] = 1
                expected[(0,)*4, (0,)*4, (k,)*4] = 1
            self.assertEqual(parities({}, small), expected)

    def test_both_sides(self):
        r = check(DEMO, compare=True, details=True)
        self.assertTrue(r["comparison"] and r["all_parities"])
        self.assertEqual((r["inside"], r["outside"]), (10, 14))
        self.assertEqual(r["catalog"], dict(larger=12, smaller=1))
        self.assertEqual(len(r["signed_larger"]), 4)
        self.assertEqual(len(r["signed_smaller_exterior"]), 4)
        self.assertEqual([v["bits"] for v in r["odd_larger"]], [(0,)*4, (0, 0, 1, 1)])
        for length in (10, 70):
            u = check(dict(DEMO, length=length), compare=True)
            self.assertTrue(u["comparison"] and u["larger_square_forced"])
            self.assertFalse(u["signed_larger"])
            self.assertEqual(u["odd_larger"], r["odd_larger"][:1])

    def test_no_clearance(self):
        d = dict(DEMO)
        del d["observer"]
        a = check(d, compare=True)
        self.assertEqual(a["signed_larger"], check(DEMO)["signed_larger"])
        self.assertEqual(len(a["odd_larger"]), 1)
        self.assertFalse(a["all_parities"])
        self.assertNotIn("signed_smaller_exterior", a)
        b = check(dict(DEMO, length=90), compare=True)
        self.assertTrue(b["comparison"])
        self.assertFalse(b["all_parities"] or b["larger_square_forced"])
        self.assertEqual(b["catalog"]["larger"], 11)
        for kw in (dict(length=False), dict(observer=[0, 0]), dict(polygon=d["polygon"][::-1])):
            with self.assertRaises(ValueError):
                check(dict(d, **kw))

    def test_irregular_cut(self):
        r = check(dict(polygon=[[0, 0], [8, 0], [8, 8], [0, 8]], length=8))
        self.assertFalse(r["regular"])


if __name__ == "__main__":
    unittest.main()
