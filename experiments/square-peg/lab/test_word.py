"""Exact geometry and CLI tests for word.py."""

import io
import itertools
import json
import random
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path

import word

I = [0, 1]


def horizontal_index(points, c):
    """Independent signed crossing count on the positive horizontal ray."""
    count = 0
    for (x, y), (u, v) in zip(points, points[1:]):
        if min(y, v) <= 0 < max(y, v):
            right = x - c + Fraction(y * (x - u), v - y)
            if right > 0:
                count += 1 if v > y else -1
    return count


class WordTests(unittest.TestCase):
    def test_examples(self):
        for name, expected, possible in (
            ("identity", "", ["P", "Q"]),
            ("power", "bb", ["P"]),
            ("commutator", "abAB", []),
        ):
            with self.subTest(name=name):
                result = word.analyze_loop(word.example(name)["loop"])
                self.assertEqual(result["word"], expected)
                self.assertEqual(result["possible_support_endpoints"], possible)
                self.assertEqual(result["meridian_power"], bool(possible))
        commutator = word.analyze_loop(word.example("commutator")["loop"])
        self.assertEqual(commutator["exponent_sums"], {"a": 0, "b": 0})

    def test_same_edge_crosses_both_cuts(self):
        loop = [I, [-1, 1], [-1, -1], [2, -1], [2, 1], I]
        self.assertEqual(word.crossing_word(loop), "ab")
        self.assertEqual(word.crossing_word(loop[::-1]), "BA")

    def test_based_and_not_cyclic_reduction(self):
        self.assertEqual(word.reduce_word("aBBbA"), "aBA")
        self.assertEqual(word.reduce_word("abaABABb"), "")
        with self.assertRaises(ValueError):
            word.reduce_word("abc")

    def test_cut_overlap_and_subdivision(self):
        loop = [I, [-1, 1], [-1, -1], [0, -1], [0, -2], [0, -2],
                ["1/2", -2], ["1/2", 1], I]
        self.assertEqual(word.crossing_word(loop), "a")
        self.assertEqual(word.crossing_word(loop[::-1]), "A")
        self.assertEqual(word.analyze_loop(loop)["possible_support_endpoints"], ["Q"])
        for x in (0, 1):
            xi = Fraction(2*x + 1, 2)
            right = [xi, -1]
            touch = [I, [xi, 1], right, [x, -1], right, [xi, 1], I]
            self.assertEqual(word.analyze_loop(touch)["word"], "")
        self.assertEqual(word.analyze_loop([I, I])["word"], "")

    def test_rational_decimal_and_exponent(self):
        stream = io.StringIO(
            '{"loop":[[0,1],[-1,1],[-1,-1e-100],'
            '["1/3",-0.0000000000000000000000000000000001],["1/3",1],[0,1]]}'
        )
        loop = word.read_loop(stream)
        self.assertEqual(loop[2][1], Fraction(-1, 10**100))
        self.assertEqual(loop[3][1], Fraction(-1, 10**34))
        self.assertEqual(word.analyze_loop(loop)["word"], "a")
        stream = io.StringIO(
            '{"loop":[[0,1],[0.99999999999999999999999,1],'
            '[0.99999999999999999999999,-1],[2,-1],[2,1],[0,1]]}'
        )
        self.assertEqual(word.analyze_loop(word.read_loop(stream))["word"], "b")

    def test_reject_punctures_including_endpoints(self):
        for loop in (
            [I, [0, -1], I],
            [I, [1, 1], [1, -1], I],
            [I, [0, 0], I],
            [I, [1, 0], I],
            [I, [-1, 1], [1, -1], I],
            [I, [2, -1], I],
            [I, [-1, 0], [2, 0], I],
        ):
            with self.subTest(loop=loop), self.assertRaisesRegex(ValueError, "puncture"):
                word.analyze_loop(loop)

    def test_invalid_input(self):
        for loop in (
            [], [I], None, [[1, 1], [1, 1]], [I, [1, 1]], [I, [1], I],
            [I, [0, True], I], [I, [0, "1/0"], I], [I, ["x", 0], I],
            [I, [0.1, 1], I],
        ):
            with self.subTest(loop=loop), self.assertRaises(ValueError):
                word.analyze_loop(loop)
        for data in ('[]', '{}', '{"loop": NaN}', '{"loop": [Infinity]}'):
            with self.subTest(data=data), self.assertRaises(ValueError):
                word.read_loop(io.StringIO(data))

    def test_all_reduced_words_through_length_four(self):
        # Build generators from rectangular loops instead of the diamond examples.
        letters = {}
        for letter, lo, hi in (("a", "-1/3", "1/3"), ("b", "2/3", "4/3")):
            arc = [I, [lo, 1], [lo, -1], [hi, -1], [hi, 1], I]
            letters[letter] = arc
            letters[letter.upper()] = arc[::-1]
        checked = 0
        for size in range(1, 5):
            for seq in itertools.product("aAbB", repeat=size):
                if any(x == y.swapcase() for x, y in zip(seq, seq[1:])):
                    continue
                path = [I]
                for letter in seq:
                    path.extend(letters[letter][1:])
                result = word.analyze_loop(path)
                self.assertEqual(result["word"], "".join(seq))
                self.assertEqual(result["meridian_power"], len(set(seq)) == 1)
                checked += 1
        self.assertEqual(checked, 160)

    def test_random_windings_reversal_and_subdivision(self):
        rng = random.Random(1683)
        checked = 0
        for _ in range(400):
            pts = [I] + [[rng.randint(-6, 6), rng.randint(-6, 6)] for _ in range(8)] + [I]
            try:
                result = word.analyze_loop(pts)
            except ValueError as exc:
                self.assertIn("puncture", str(exc))
                continue
            self.assertEqual(result["exponent_sums"],
                             {l: horizontal_index(pts, c) for c, l in enumerate("ab")})
            subdivided = [I]
            for p, q in zip(pts, pts[1:]):
                subdivided.extend(([Fraction(x+y, 2) for x, y in zip(p, q)], q))
            self.assertEqual(word.analyze_loop(subdivided), result)
            self.assertEqual(word.analyze_loop(pts[::-1])["word"], result["word"][::-1].swapcase())
            checked += 1
        self.assertGreater(checked, 150)

    def test_cli(self):
        def cli(*args, text=""):
            return subprocess.run(
                [sys.executable, str(Path(word.__file__)), *args],
                text=True, input=text, capture_output=True, check=False,
            )
        demo = cli("--example", "commutator", "--show-input")
        self.assertEqual(demo.returncode, 0)
        for args in ((), ("-",)):
            result = cli(*args, text=demo.stdout)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["word"], "abAB")
        failure = cli(text='{"loop":[[0,1],[0,0],[0,1]]}')
        self.assertEqual(failure.returncode, 2)
        self.assertIn("puncture", failure.stderr)
        self.assertNotIn("Traceback", failure.stderr)


if __name__ == "__main__":
    unittest.main()
