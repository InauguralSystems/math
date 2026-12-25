"""Proof draft A56 / L79. Full-diagonal normalization and projected words."""
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as F
from io import StringIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from fiber import check, difference, forget, _intersections, main


EXAMPLE = Path(__file__).parent / "examples/fiber.json"
SQUARE = [[0, 0], [3, 0], [3, 3], [0, 3]]
CONVEX = [[-40, 0], [40, 0], [6, 17], [2, 19], [0, 20], [-2, 19], [-6, 17]]
TWIST = [[-10, 0], [110, 0], [-40, 20], [-40, -60], [200, 0],
         [90, 110], [-9, 99], [170, 10], [-20, -40]]


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


class FiberTests(unittest.TestCase):
    def test_two_odd_classes(self):
        out = check(sample())
        self.assertEqual((out["status"], out["proof"]), ("computed", "Proof draft"))
        self.assertEqual(len(out["contacts"]), 14)
        self.assertEqual([c["index"] for c in out["unmarked_contacts"]], [6, 7])
        row = out["contacts"][0]
        self.assertEqual(row["sample"], dict(a=(0, 0), b=(10, 0), c=(10, 10), d=(0, 10)))
        self.assertEqual(row["time_pairs"], [[F(1, 84), F(13, 252)]])
        self.assertEqual((row["signed_degree"], row["suffix_winding"]), (1, 2))
        self.assertEqual(row["odd_outward"], ["", "d"])
        self.assertEqual(row["odd_marked_outward"], [""])
        self.assertEqual(row["odd_inward"], ["d"])
        self.assertEqual(row["canonical_outward"], 1)
        identity, other = row["classes"]
        self.assertEqual(identity["sums"], dict(diagonal=1, inward=0, A=1, B=1, D=1))
        self.assertEqual(other["sums"], dict(diagonal=0, inward=-1, A=1, B=1, D=1))
        self.assertEqual(other["words"], dict(ABX="", ABD="", AXD="b", BXD="b"))
        self.assertEqual(out["outward_by_word"],
                         [dict(word="", signed_sum=2, parity=0),
                          dict(word="d", signed_sum=1, parity=1)])
        self.assertEqual(out["unmarked_D_mod2"], 1)
        self.assertEqual((out["marked_outward_mod2"], out["canonical_outward_mod2"]), (0, 0))

    def test_signed_probe_invariance(self):
        for data in (sample(), dict(polygon=TWIST, gap="9/16"), dict(polygon=TWIST, gap="99/100")):
            for row in check(data)["contacts"]:
                self.assertTrue(row["probes_agree"])
                self.assertEqual(row["odd_diagonal"], [""])
                for group in row["classes"]:
                    w, sums = group["word"], group["sums"]
                    self.assertEqual(sums["diagonal"], int(not w))
                    self.assertEqual(sums["inward"]+sums["A"], sums["diagonal"])
                    for key in "ABD":
                        total = sum(h["crossing"] for h in row["hits"]
                                    if h["probe"] == key and h["zone"] == "outward"
                                    and h["word"] == w)
                        self.assertEqual(total, sums["A"])
                        self.assertLessEqual(abs(total), 1)
                    self.assertEqual(group["marked"], all(not forget(w, x) for x in "abd"))

    def test_normalization_uses_odd_class_not_first(self):
        out = check(dict(polygon=TWIST, gap="9/10"))
        row, = [r for r in out["contacts"] if len(r["classes"]) == 2]
        self.assertEqual([(hit["word"], hit["crossing"]) for hit in row["hits"]],
                         [("B", 1), ("B", -1), ("", 1)])
        self.assertEqual(row["odd_outward"], [])
        self.assertEqual(row["odd_inward"], [""])

    def test_negative_class_and_cancelled_class(self):
        out = check(dict(polygon=TWIST, gap="9/16"))
        row, = [r for r in out["contacts"] if r["odd_outward"] == ["D"]]
        self.assertEqual(row["classes"][1]["sums"], dict(diagonal=0, inward=1, A=-1, B=-1, D=-1))
        self.assertEqual(row["odd_marked_outward"], [])
        out = check(dict(polygon=TWIST, gap="99/100"))
        row = out["contacts"][0]
        self.assertEqual([(h["probe"], h["crossing"]) for h in row["hits"] if h["word"] == "dab"],
                         [("D", 1), ("D", -1)])
        self.assertEqual(row["odd_outward"], [""])

    def test_word_algebra(self):
        self.assertEqual(difference("abD", "abd"), "dd")
        self.assertEqual(difference("adb", "adb"), "")
        # Algebraic test only. No assumption that this commutator occurs
        # on a particular polygon.
        word = "abABdbaBAD"
        self.assertEqual(difference("", word), word)
        self.assertTrue(all(not forget(word, x) for x in "abd"))
        self.assertEqual(forget("adBAD", "b"), "adAD")

    def test_direct_similarity_and_clock_shift(self):
        p = sample()["polygon"]
        moved = [[2*x-y+3, x+2*y+1] for x, y in p[5:]+p[:5]]
        def signature(polygon):
            result = check(sample() | dict(polygon=polygon))
            return sorted((row["signed_degree"], row["odd_outward"], row["odd_inward"],
                           [(g["word"], g["sums"]["A"]) for g in row["classes"]])
                          for row in result["contacts"])
        self.assertEqual(signature(p), signature(moved+moved[:1]))

    def test_collinear_run_signs(self):
        # Same routine for projected probes and for the three cuts.
        for last, delta in ((1, 1), (-1, 0)):
            ring = [(1, -1), (2, 0), (3, 0), (4, last)]
            knots = [(F(i), p) for i, p in enumerate(ring)]
            run, = _intersections(ring, knots, (0, 0), (1, 0))
            self.assertEqual(run, (F(1), F(2), delta, [2, 3]))
        ring = [(-1, 0), (-2, 0), (-2, 1), (3, 1), (3, -1)]
        knots = [(F(i), p) for i, p in enumerate(ring)]
        hit, = _intersections(ring, knots, (0, 0), (1, 0))
        self.assertEqual(hit, (F(7, 2), F(7, 2), -1, [3, 3]))

    def test_tangent_and_overlapping_diagonal(self):
        polygon = [[0, 0], [5, 0], [6, 1], [5, 4], [6, 5], [5, 5], [5, 6],
                   [4, 4], [2, 6], [0, 4]]
        rows = check(dict(polygon=polygon, gap="11/12"))["contacts"]
        touch, = [h for r in rows for h in r["hits"] if h["crossing"] == 0]
        self.assertEqual(touch["t_endpoints"], [F(1, 5)]*2)
        polygon = [[0, 1], [0, 0], [3, 1], [4, 2], [3, 3], [4, 5], [4, 6], [0, 6], [0, 3]]
        rows = check(dict(polygon=polygon, gap="19/20"))["contacts"]
        run, = [h for r in rows for h in r["hits"] if len(set(h["time_interval"])) == 2]
        self.assertEqual(run["t_endpoints"], [F(11, 9), F(2, 3)])
        self.assertEqual(run["crossing"], 1)

    def test_gap_square_and_family(self):
        out = check(dict(polygon=SQUARE, gap="3/4"))
        self.assertEqual(out["status"], "square_at_gap")
        self.assertIsNone(out["canonical_outward_mod2"])
        row, = out["contacts"]
        self.assertEqual(row["odd_diagonal"], [""])
        self.assertIsNone(row["odd_outward"])
        hit, = row["hits"]
        self.assertEqual((hit["zone"], hit["word"]), ("at_square", ""))
        out = check(dict(polygon=[[0, 0], [3, 3], [0, 2]], gap="5/6"))
        family = next(c for c in out["contacts"] if len(c["time_pairs"]) > 1)
        self.assertEqual(family["boundary_square"]["times"][0], F(3, 4))
        self.assertEqual(family["boundary_word"], "")
        self.assertEqual([h["zone"] for h in family["hits"]], ["inward"])
        self.assertIsNone(family["probes_agree"])

    def test_square_with_nonempty_word(self):
        out = check(dict(polygon=TWIST, gap="661/1188"))
        row, = [r for r in out["contacts"] if r["boundary_square"]]
        self.assertEqual(row["boundary_word"], "D")
        hit, = [h for h in row["hits"] if h["zone"] == "at_square"]
        self.assertFalse(hit["marked"])
        self.assertEqual(hit["word"], "D")

    def test_exact_threshold_and_no_contacts(self):
        for sign in (-1, 1):
            gap = F(7, 17)+F(sign, 10**60)
            out = check(dict(polygon=CONVEX, gap=gap))
            self.assertEqual(out["canonical_outward_mod2"], int(sign > 0))
            self.assertTrue(all(g["word"] == "" for r in out["contacts"] for g in r["classes"]))
        out = check(dict(polygon=SQUARE, gap="1/3"))
        self.assertEqual(out["contacts"], [])
        self.assertEqual(out["canonical_outward_mod2"], 0)

    def test_invalid(self):
        for change in [dict(gap=True), dict(gap=1), dict(polygon=SQUARE[::-1]),
                       dict(status="accepted"), dict(extra=2)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(sample() | change)

    def test_cli(self):
        def run(args, line=""):
            out, err = StringIO(), StringIO()
            with patch.object(sys, "argv", ["fiber.py"]+args), \
                 patch.object(sys, "stdin", StringIO(line)), \
                 redirect_stdout(out), redirect_stderr(err):
                try:
                    code = main()
                except SystemExit as exc:
                    code = exc.code
            return code, out.getvalue(), err.getvalue()
        code, text, err = run([str(EXAMPLE)])
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(json.loads(text)["contacts"][0]["odd_outward"], ["", "d"])
        code, text, _ = run(["-"], json.dumps(dict(polygon=SQUARE, gap=0.75)))
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(text)["status"], "square_at_gap")
        code, text, err = run(["-"], "{}")
        self.assertEqual((code, text), (2, ""))
        self.assertNotIn("Traceback", err)


if __name__ == "__main__":
    unittest.main()
