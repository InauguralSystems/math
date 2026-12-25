"""Proof draft A55 / L78. Word transport, retained contacts and parity."""
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as F
from io import StringIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from marked import check, main, triple_word


EXAMPLE = Path(__file__).parent / "examples/marked.json"
CONVEX = [[-40, 0], [40, 0], [6, 17], [2, 19], [0, 20], [-2, 19], [-6, 17]]
SQUARE = [[0, 0], [3, 0], [3, 3], [0, 3]]


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


class WordTests(unittest.TestCase):
    def test_collinear_cut_runs(self):
        prefix = [(0, 0), (1, 0), (1, 1), (-1, 1), (-1, 0), (-2, 0)]
        for y, letter in [(-1, "A"), (1, "")]:
            arc = prefix + [(-2, y)]
            self.assertEqual(triple_word(arc+arc, 0, 1, 6), letter)
        arc = [(0, 0), (2, -1), (2, 0), (3, 0), (3, 1), (1, 0)]
        self.assertEqual(triple_word(arc+arc, 0, 4, 5), "b")
        reflected = [(x, -y) for x, y in arc]
        self.assertEqual(triple_word(reflected+reflected, 0, 4, 5), "B")

    def test_collinear_at_switch_between_motions(self):
        # R reaches the negative ray. The outgoing Q motion determines
        # whether this amounts to a crossing or just a touch.
        touch = [(0, 0), (1, 0), (1, 1), (-1, 1), (-1, 0)]
        cross = [(0, 0), (1, 0), (1, -1), (2, -1), (2, 1), (-1, 1), (-1, 0)]
        self.assertEqual(triple_word(touch+touch, 0, 2, 4), "")
        self.assertEqual(triple_word(cross+cross, 0, 2, 6), "A")
        with self.assertRaisesRegex(ValueError, "exterior real cut"):
            triple_word(touch+touch, 0, 1, 4)

    def test_paired_crossings_and_no_cut(self):
        arc = [(0, 0), (1, 0), (1, 1), (-1, 1), (-1, -1), (-2, -1), (-2, 1)]
        self.assertEqual(triple_word(arc+arc, 0, 1, 6), "")
        self.assertEqual(triple_word(arc+arc, 0, F(1, 3), F(5, 6)), "")


class MarkedTests(unittest.TestCase):
    def test_convex_halfway_collinearity(self):
        out = check(dict(polygon=CONVEX, gap="3/7"), squares=True)
        self.assertEqual((out["outward_mod2"], out["inward_mod2"]), (1, 1))
        rows = out["contacts"]
        self.assertEqual([c["signed_degree"] for c in rows], [1, -1]*3)
        self.assertEqual([c["outward_parity"] for c in rows], [0]*5+[1])
        self.assertTrue(all(not c["ABD_word"] and c["total_parity"] == 1 for c in rows))
        hits = [hit for c in rows for hit in c["hits"]]
        self.assertTrue(all(hit["canonical"] for hit in hits))
        self.assertEqual([hit["rho_endpoints"][0] for hit in hits],
                         [F(2, 3), F(1, 2)]*2+[F(486, 581), F(714, 619)])
        square, = out["comparison"]["short_labelings"]
        self.assertEqual(square["span"], F(7, 17))
        self.assertTrue(square["canonical"])

    def test_genuine_change_in_parity(self):
        out = check(sample(), squares=True)
        self.assertEqual((out["status"], out["proof"]), ("computed", "Proof draft"))
        self.assertEqual((out["outward_mod2"], out["unmarked_D_mod2"]), (1, 0))
        rows = out["contacts"]
        self.assertEqual(len(rows), 14)
        self.assertTrue(all(c["inward_parity"]+c["outward_parity"] == 1 for c in rows))
        row, = [c for c in rows if c["suffix_winding"] == -1]
        self.assertEqual(row["outward_parity"], 0)
        self.assertEqual([hit["crossing"] for hit in row["hits"]], [1, -1, 1])
        self.assertEqual([hit["canonical"] for hit in row["hits"]], [True, False, False])
        report = out["comparison"]
        self.assertEqual(report["status"], "verified")
        self.assertEqual(report["canonical_short_parity"], 1)
        self.assertEqual(len(report["short_labelings"]), 30)
        omitted, = [s for s in report["short_labelings"] if not s["canonical"]]
        self.assertEqual(omitted["span"], F(661, 1188))
        self.assertEqual(omitted["words"], dict(ABX="", ABD="", AXD="B", BXD="B"))

    def test_nontrivial_base_words(self):
        out = check(sample() | dict(gap="9/10"), squares=True)
        self.assertEqual((out["outward_mod2"], out["unmarked_D_mod2"]), (0, 1))
        excluded = [row for row in out["contacts"] if row["ABD_word"]]
        self.assertEqual([c["ABD_word"] for c in excluded], ["ba"]*4)
        self.assertTrue(all(c["total_parity"] == 0 for c in excluded))
        self.assertTrue(all(not hit["canonical"] for c in excluded for hit in c["hits"]))
        self.assertEqual(out["comparison"]["status"], "verified")
        labels = out["comparison"]["short_labelings"]
        self.assertEqual((len(labels), sum(s["canonical"] for s in labels)), (73, 66))
        special, = [s for s in labels if s["span"] == F(769, 1188)]
        self.assertEqual(special["words"], dict(ABX="A", ABD="A", AXD="", BXD=""))

    def test_similarity_and_clock_shift(self):
        data = sample() | dict(gap="9/10")
        p = data["polygon"]
        moved = [[2*x-y+3, x+2*y+1] for x, y in p[3:]+p[:3]]
        def signatures(polygon):
            rows = check(data | dict(polygon=polygon))["contacts"]
            return sorted((r["signed_degree"], r["ABD_word"], r["inward_parity"],
                           r["outward_parity"], [h["rho_endpoints"] for h in r["hits"]])
                          for r in rows)
        self.assertEqual(signatures(p), signatures(moved+moved[:1]))

    def test_tangency_and_overlap(self):
        polygon = [[0, 0], [5, 0], [6, 1], [5, 4], [6, 5], [5, 5], [5, 6],
                   [4, 4], [2, 6], [0, 4]]
        rows = check(dict(polygon=polygon, gap="11/12"))["contacts"]
        tangent, = [h for c in rows for h in c["hits"] if h["crossing"] == 0]
        self.assertEqual(tangent["rho_endpoints"], [F(6, 5)]*2)
        polygon = [[0, 1], [0, 0], [3, 1], [4, 2], [3, 3], [4, 5], [4, 6], [0, 6], [0, 3]]
        rows = check(dict(polygon=polygon, gap="19/20"))["contacts"]
        run, = [h for c in rows for h in c["hits"] if len(set(h["time_interval"])) == 2]
        self.assertEqual(run["rho_endpoints"], [F(20, 9), F(5, 3)])
        self.assertEqual(run["crossing"], 1)

    def test_boundary_square_hidden_in_contact_family(self):
        out = check(dict(polygon=[[0, 0], [3, 3], [0, 2]], gap="5/6"), squares=True)
        family = next(c for c in out["contacts"] if len(c["time_pairs"]) > 1)
        self.assertEqual([h["zone"] for h in family["hits"]], ["inward"])
        self.assertEqual(family["boundary_square"]["times"][0], F(3, 4))
        self.assertIsNone(family["outward_parity"])
        self.assertIsNone(out["inward_mod2"])
        self.assertIn("square_at_gap", out["comparison"]["reasons"])
        polygon = [[2, 1], [1, 0], [3, 0], [3, 2], [2, 3]]
        out = check(dict(polygon=polygon, gap="2/3"))
        family = next(c for c in out["contacts"] if len(c["time_pairs"]) > 1)
        self.assertEqual((family["inward_parity"], family["outward_parity"]), (1, 0))

    def test_exact_threshold(self):
        for sign in (-1, 0, 1):
            gap = F(7, 17)+F(sign, 10**60)
            out = check(dict(polygon=CONVEX, gap=gap), squares=True)
            if sign:
                self.assertEqual(out["outward_mod2"], int(sign > 0))
                self.assertEqual(out["comparison"]["status"], "verified")
            else:
                self.assertIsNone(out["outward_mod2"])
                hit, = [h for row in out["contacts"] for h in row["hits"] if h["zone"] == "at_square"]
                self.assertEqual(hit["rho_endpoints"], [1, 1])

    def test_conservative_comparison(self):
        polygon = [[-20, 0], [20, 0], [4, 8], [2, 9], [0, 10], [-2, 9], [-4, 8]]
        for p, gap, reason in [(polygon, "9/20", "vertex_on_counted_square"),
                               (SQUARE, "7/8", "continuous_square_family")]:
            out = check(dict(polygon=p, gap=gap), squares=True)
            self.assertEqual(out["status"], "computed")
            self.assertIn(reason, out["comparison"]["reasons"])
            self.assertIsNone(out["comparison"]["canonical_short_parity"])

    def test_invalid_input(self):
        for change in [dict(gap=1), dict(gap=True), dict(polygon=CONVEX[::-1]),
                       dict(status="verified"), dict(extra=None)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(sample() | change)

    def test_cli(self):
        def run(args, line=""):
            out, err = StringIO(), StringIO()
            with patch.object(sys, "argv", ["marked.py"]+args), \
                 patch.object(sys, "stdin", StringIO(line)), \
                 redirect_stdout(out), redirect_stderr(err):
                try:
                    code = main()
                except SystemExit as exc:
                    code = exc.code
            return code, out.getvalue(), err.getvalue()
        code, text, err = run(["--squares", str(EXAMPLE)])
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(json.loads(text)["comparison"]["status"], "verified")
        code, text, _ = run(["-"], json.dumps(dict(polygon=SQUARE, gap=0.75)))
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(text)["status"], "square_at_gap")
        code, text, err = run(["-"], "{}")
        self.assertEqual((code, text), (2, ""))
        self.assertNotIn("Traceback", err)


if __name__ == "__main__":
    unittest.main()
