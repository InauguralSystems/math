"""Proof draft A60 / L83. Both triangle orders and local square degrees."""
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as F
from io import StringIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from endpoint import cross, direct_winding, dot, sub
from orders import check, main


EXAMPLE = Path(__file__).parent / "examples/orders.json"
SQUARE = [[0, 0], [3, 0], [3, 3], [0, 3]]
TWIST = [[-10, 0], [110, 0], [-40, 20], [-40, -60], [200, 0],
         [90, 110], [-9, 99], [170, 10], [-20, -40]]


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def at(p, time):
    t = (time % 1)*len(p)
    a, b = p[int(t)], p[(int(t)+1) % len(p)]
    return tuple(x+(t-int(t))*(y-x) for x, y in zip(a, b))


class OrderTests(unittest.TestCase):
    def test_noncyclic_only(self):
        out = check(sample(), squares=True)
        self.assertEqual((out["proof"], out["status"]), ("Proof draft", "computed"))
        self.assertEqual((out["chord"], out["sampled_squares"]), ("AB", 9))
        self.assertEqual(set(out["orders"]), {"x", "z'"})
        for key, threshold, count, order, labels in [
                ("x", F(13, 20), 4, "ACBD", 1), ("z'", F(7, 20), 2, "ADBC", 3)]:
            row = out["orders"][key]
            self.assertEqual(row["threshold"], threshold)
            self.assertEqual(len(row["contacts"]), count)
            self.assertEqual((row["interior_degree"], row["parity"]), (1, 1))
            self.assertEqual(row["comparison"]["status"], "verified")
            readings = row["comparison"]["labelings"]
            self.assertEqual([r["order"] for r in readings], [order]*labels)
            self.assertTrue(all(r["retained_gap"] > threshold for r in readings))
        self.assertEqual(out["orders"]["x"]["comparison"]["labelings"][0]["retained_gap"],
                         F(6355, 9442))
        self.assertEqual(sorted(r["local_degree"] for r in out["orders"]["z'"]["comparison"]["labelings"]),
                         [-1, 1, 1])

    def test_all_six_ends(self):
        data = sample()
        rows = check(data, all_chords=True, squares=True)["orders"]
        expected = {"x": ("AB", 1, 1), "z'": ("BA", 1, 3), "z": ("DA", -1, 7),
                    "x'": ("AD", 0, 2), "y": ("BD", 0, 2), "y'": ("DB", 0, 4)}
        self.assertEqual(set(rows), set(expected))
        for key, row in rows.items():
            retained, signed, labels = expected[key]
            self.assertEqual(row["retained"], retained)
            self.assertEqual(row["interior_degree"], signed)
            self.assertEqual(len(row["comparison"]["labelings"]), labels)
            self.assertEqual(row["comparison"]["parity"], signed % 2)
            self.assertEqual(row["comparison"]["signed_sum"], signed)
            self.assertEqual(row["comparison"]["time_order"], row["complement_order"]+"C")
            self.assertEqual(sum(r["signed_degree"] for r in row["contacts"]), 0)
            for r in row["contacts"]:
                times = r["sample_times"]
                p, q = retained
                self.assertEqual((times[q]-times[p]) % 1, row["threshold"])
                order = "A"+"".join(sorted("BD", key=lambda k: (times[k]-times["A"]) % 1))
                self.assertEqual(order, row["order"])
                vertices = r["vertices"]
                for name in "ABD":
                    self.assertEqual(vertices[name], at(data["polygon"], times[name]))
                ab = sub(vertices["B"], vertices["A"])
                ad = sub(vertices["D"], vertices["A"])
                self.assertEqual(dot(ab, ad), 0)
                self.assertEqual(cross(ab, ad), dot(ab, ab))
                self.assertEqual(sub(vertices["C"], vertices["B"]), ad)
                self.assertEqual(r["c_inside"], bool(direct_winding(data["polygon"], vertices["C"])))

    def test_signed_distance_and_chord_reversal(self):
        direct = check(sample(), all_chords=True)["distance_windings"]
        self.assertEqual(direct, {"AB": dict(pair="DC", winding=-2),
                                  "AD": dict(pair="BC", winding=1),
                                  "BD": dict(pair="AC", winding=0)})
        reverse = check(sample() | dict(gap="7/20"), all_chords=True)["distance_windings"]
        for p, q in [("AB", "AD"), ("AD", "AB"), ("BD", "BD")]:
            self.assertEqual(direct[p]["winding"], -reverse[q]["winding"])

    def test_all_six_square_orders(self):
        rows = check(dict(polygon=TWIST, gap="9/16", chord="all"), squares=True)["orders"]
        orders = {reading["order"] for row in rows.values() for reading in row["comparison"]["labelings"]}
        self.assertEqual(orders, {"ABCD", "ABDC", "ACBD", "ACDB", "ADBC", "ADCB"})
        self.assertTrue(all(r["comparison"]["status"] == "verified" for r in rows.values()))

    def test_near_one_bend_contacts(self):
        # Interior contacts can remain at arbitrarily short complementary gaps.
        # The signs then cancel separately at each end.
        eps = F(1, 10**65)
        expected = {"x": False, "z": False, "y": True, "z'": True, "x'": True, "y'": False}
        seen = set()
        for gap in (eps, 1-eps):
            out = check(sample() | dict(gap=gap), squares=True, all_chords=True)
            for key, row in out["orders"].items():
                if row["threshold"] != 1-eps:
                    continue
                seen.add(key)
                self.assertTrue(row["contacts"])
                self.assertTrue(all(c["c_inside"] == expected[key] for c in row["contacts"]))
                self.assertEqual(row["interior_degree"], 0)
                self.assertEqual(row["comparison"]["labelings"], [])
        self.assertEqual(seen, set(expected))

    def test_vertex_local_multiplicity(self):
        data = dict(polygon=[[0, 0], [4, 0], [1, 1], [0, 4]], chord="BD", gap="1/3")
        out = check(data, squares=True)
        self.assertTrue(out["finite_list_complete"])
        self.assertEqual(out["sampled_squares"], 2)
        row = out["orders"]["y"]
        labels = row["comparison"]["labelings"]
        self.assertEqual(len(labels), 7)
        self.assertEqual(sum(label["local_parity"] == 0 for label in labels), 3)
        self.assertEqual(sorted(label["local_degree"] for label in labels), [-1, -1, 0, 0, 0, 1, 1])
        self.assertEqual(row["comparison"]["parity"], 0)
        self.assertEqual(row["parity"], 0)
        # A transverse degree can persist at a polygon vertex.
        triangle = [[-20, 0], [20, 0], [4, 8], [2, 9], [0, 10], [-2, 9], [-4, 8]]
        out = check(dict(polygon=triangle, gap="3/7"), squares=True)
        single, = out["orders"]["x"]["comparison"]["labelings"]
        self.assertEqual(single["local_degree"], 1)
        self.assertTrue(any((7*t).denominator == 1 for t in single["times"].values()))

    def test_square_threshold(self):
        for sign in (-1, 0, 1):
            gap = F(6355, 9442)+F(sign, 10**67)
            out = check(sample() | dict(gap=gap), squares=True)
            positive, negative = out["orders"]["x"], out["orders"]["z'"]
            self.assertEqual(negative["comparison"]["status"], "verified")
            if sign:
                self.assertEqual(positive["parity"], int(sign < 0))
            else:
                self.assertEqual(out["status"], "square_at_gap")
                self.assertIsNone(out["distance_windings"]["AB"]["winding"])
                self.assertIsNone(positive["interior_degree"])
                witness, = [c["boundary_square"] for c in positive["contacts"] if c["boundary_square"]]
                self.assertEqual(witness["order"], "ACBD")
                self.assertEqual(positive["comparison"]["reasons"], ["square_at_gap"])

    def test_square_in_contact_family(self):
        data = dict(polygon=[[0, 0], [3, 3], [0, 2]], gap="5/6", chord="AD")
        row = check(data, squares=True)["orders"]["z"]
        family = next(c for c in row["contacts"] if len(c["time_pairs"]) > 1)
        s = family["boundary_square"]["times"]["A"]
        self.assertEqual(s, F(3, 4))
        self.assertTrue(family["time_pairs"][0][0] < s < family["time_pairs"][-1][0])
        self.assertIsNone(family["c_inside"])
        self.assertIsNone(row["parity"])

    def test_wrapping_family_and_continuous_squares(self):
        p = [[0, 1], [1, 0], [3, 2], [2, 3], [1, 2]]
        row = check(dict(polygon=p, gap="4/5", chord="AD"))["orders"]["z"]
        family = next(c for c in row["contacts"] if c["time_pairs"][-1][0] > 1)
        self.assertEqual(family["time_pairs"],
                         [[F(4, 5), F(13, 10)], [1, F(6, 5)], [F(6, 5), F(13, 10)]])
        out = check(dict(polygon=SQUARE, gap="1/3"), squares=True)
        self.assertEqual(out["status"], "computed")
        self.assertFalse(out["finite_list_complete"])
        for order in out["orders"].values():
            self.assertEqual(order["comparison"]["reasons"], ["continuous_square_family"])
            self.assertIsNone(order["comparison"]["parity"])

    def test_similarity_clock_and_chord_selection(self):
        p = sample()["polygon"]
        q = [[2*x-y+5, x+2*y+1] for x, y in p[2:]+p[:2]]
        base = check(sample(), all_chords=True)["orders"]
        for chord in ("AB", "AD", "BD"):
            out = check(sample() | dict(chord=chord, polygon=q+q[:1]))["orders"]
            self.assertEqual(len(out), 2)
            for key, order in out.items():
                self.assertEqual(order["interior_degree"], base[key]["interior_degree"])
                self.assertIn(order["retained"], [chord, chord[::-1]])

    def test_invalid(self):
        for change in [dict(chord=t) for t in ("BA", None, [], "AC")] + [
                dict(gap=True), dict(gap=0), dict(polygon=SQUARE[::-1]),
                dict(status="accepted"), dict(extra=1)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(sample() | change)

    def test_cli(self):
        def run(args, line=""):
            out, err = StringIO(), StringIO()
            with patch.object(sys, "argv", ["orders.py"]+args), \
                 patch.object(sys, "stdin", StringIO(line)), \
                 redirect_stdout(out), redirect_stderr(err):
                try:
                    code = main()
                except SystemExit as exc:
                    code = exc.code
            return code, out.getvalue(), err.getvalue()
        code, text, err = run(["--all", "--squares", str(EXAMPLE)])
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(len(json.loads(text)["orders"]), 6)
        code, text, _ = run(["-"], json.dumps(dict(polygon=SQUARE, gap=0.25)))
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(text)["status"], "square_at_gap")
        code, text, err = run(["-"], "{}")
        self.assertEqual((code, text), (2, ""))
        self.assertNotIn("Traceback", err)


if __name__ == "__main__":
    unittest.main()
