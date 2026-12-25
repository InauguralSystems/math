"""Proof draft A57 / L80. Cosets, signed paths and exact polygon examples."""
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
import json
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch

from fiber import difference
from treepath import check, coset, endpoint_signs, main, order_path


EXAMPLE = Path(__file__).parent / "examples/treepath.json"
SQUARE = [[0, 0], [3, 0], [3, 3], [0, 3]]
TWIST = [[-10, 0], [110, 0], [-40, 20], [-40, -60], [200, 0],
         [90, 110], [-9, 99], [170, 10], [-20, -40]]


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def same_coset(v, w):
    # Independent token test in the original alphabet.
    return re.fullmatch(r"(?:a|A|bd|DB)*", difference(v, w)) is not None


class CosetTests(unittest.TestCase):
    def test_tokens_and_side(self):
        self.assertEqual(coset("d"), "d")
        self.assertEqual(coset("B"), "d")
        self.assertEqual(coset("aB"), "ad")
        self.assertEqual(coset("bd"), "")
        self.assertEqual(coset("DB"), "")
        self.assertNotEqual(coset("db"), "")
        self.assertNotEqual(coset("BD"), "")
        self.assertEqual(coset("DdAaaBDdbd"), coset("aB"))
        with self.assertRaises(ValueError):
            coset("c")

    def test_coset_codes_against_tokens(self):
        words = ["".join(p) for n in range(3) for p in product("abdABD", repeat=n)]
        words.extend(["bdaDB", "adBdbD", "BdDBabdb", "AbaDBbdD", "bdDADb"])
        codes = [coset(w) for w in words]
        for u, a in zip(words, codes):
            self.assertEqual(a, coset(a))
            self.assertTrue(same_coset(u, a))
            for v, b in zip(words, codes):
                self.assertEqual(a == b, same_coset(u, v), (u, v))

    def test_endpoint_word(self):
        for word in ["", "d", "B", "DdAB", "bDadB", "dabBDa", "abaDdbd", "DBdAAbd"]:
            signs = endpoint_signs(word)
            self.assertEqual(signs, endpoint_signs(word+"bdAabda"))
            winding = 1+word.count("b")-word.count("B")-word.count("d")+word.count("D")
            self.assertEqual(sum(signs), winding)


class PathTests(unittest.TestCase):
    def test_unordered_and_empty(self):
        path = order_path([("dd", 1), ("", 1), ("d", 1)])
        self.assertEqual(path["vertices"], ["d", "", "D", "DD"])
        self.assertEqual(path["signed_sum"], 3)
        self.assertEqual(order_path([]), dict(vertices=["d"], edges=[], endpoint="d",
                                              length=0, signed_sum=0))

    def test_negative_and_mixed(self):
        path = order_path([("AdADD", -1), ("D", -1), ("dADD", 1)])
        self.assertEqual(path["vertices"], ["d", "dd", "ddaD", "ddaDad"])
        self.assertEqual(path["signed_sum"], -1)
        self.assertEqual([e["sign"] for e in path["edges"]], [-1, 1, -1])
        star = order_path([("a", -1), ("", 1)])
        self.assertEqual(star["vertices"], ["d", "", "Ad"])
        self.assertEqual(star["signed_sum"], 0)

    def test_invalid_support(self):
        cases = [[("abB", 1)], [("c", -1)], [("", 0)], [("", 2)], [("", True)],
                 [("", -1)], [("d", 1)], [("", 1), ("dd", 1)],
                 [("", 1), ("", -1)], [("", 1), ("daD", 1)]]
        for support in cases:
            with self.subTest(support=support), self.assertRaises(ValueError):
                order_path(support)

    def test_long_path(self):
        path = order_path(("B"*j, 1) for j in reversed(range(100)))
        self.assertEqual(path["length"], 100)
        self.assertEqual(path["endpoint"], "b"*99)


class PolygonTests(unittest.TestCase):
    def test_three_turns(self):
        out = check(sample())
        self.assertEqual((out["status"], out["proof"]), ("computed", "Proof draft"))
        self.assertEqual((len(out["contacts"]), len(out["unmarked_contacts"])), (24, 20))
        row = out["contacts"][0]
        self.assertEqual(row["time_pairs"], [[F(1, 132), F(7, 264)]])
        self.assertEqual(row["sample"], dict(a=(0, 0), b=(10, 0), c=(10, 10), d=(0, 10)))
        self.assertEqual((row["signed_degree"], row["suffix_winding"]), (1, 3))
        self.assertEqual(row["path"], order_path([("", 1), ("d", 1), ("dd", 1)]))
        self.assertEqual(out["canonical_outward_mod2"], 1)
        for row in out["contacts"]:
            path = row["path"]
            self.assertEqual(len(set(path["vertices"])), path["length"]+1)
            self.assertEqual(path["signed_sum"], row["suffix_winding"])
            for i, edge in enumerate(path["edges"]):
                w = edge["word"][::-1].swapcase()
                v, u = (w+"d", w) if edge["sign"] > 0 else (w, w+"d")
                self.assertTrue(same_coset(path["vertices"][i], v))
                self.assertTrue(same_coset(path["vertices"][i+1], u))

    def test_reversed_reflection(self):
        p = sample()["polygon"]
        out = check(dict(polygon=[[y, x] for x, y in p[::-1]], gap="259/264"))
        row, = [r for r in out["contacts"] if r["sample"]["a"] == (0, 0)]
        self.assertEqual(row["path"]["vertices"], ["d", "", "b", "bb"])
        self.assertEqual(row["path"], order_path([("B", 1), ("BB", 1), ("", 1)]))

    def test_negative_edge(self):
        out = check(dict(polygon=TWIST, gap="9/16"))
        row, = [r for r in out["contacts"] if r["suffix_winding"] < 0]
        self.assertEqual(row["path"]["vertices"], ["d", "dd"])
        self.assertEqual(row["path"]["edges"], [dict(word="D", sign=-1)])
        self.assertEqual(row["canonical_outward"], 0)

    def test_boundary_and_empty(self):
        out = check(dict(polygon=SQUARE, gap="3/4"))
        self.assertEqual(out["status"], "square_at_gap")
        row, = out["contacts"]
        self.assertIsNone(row["path"])
        self.assertEqual(row["boundary_word"], "")
        out = check(dict(polygon=SQUARE, gap="1/3"))
        self.assertEqual(out["contacts"], [])
        self.assertEqual(out["canonical_outward_mod2"], 0)

    def test_invalid(self):
        for change in [dict(gap=0), dict(gap=True), dict(polygon=SQUARE[::-1]),
                       dict(status="final"), dict(extra=1)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(sample() | change)

    def test_cli(self):
        def run(args, line=""):
            out, err = StringIO(), StringIO()
            with patch.object(sys, "argv", ["treepath.py"]+args), \
                 patch.object(sys, "stdin", StringIO(line)), \
                 redirect_stdout(out), redirect_stderr(err):
                try:
                    code = main()
                except SystemExit as exc:
                    code = exc.code
            return code, out.getvalue(), err.getvalue()
        code, text, err = run([str(EXAMPLE)])
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(json.loads(text)["contacts"][0]["path"]["endpoint"], "DD")
        code, text, _ = run(["-"], json.dumps(dict(polygon=SQUARE, gap=0.75)))
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(text)["status"], "square_at_gap")
        code, text, err = run(["-"], "{}")
        self.assertEqual((code, text), (2, ""))
        self.assertNotIn("Traceback", err)


if __name__ == "__main__":
    unittest.main()
