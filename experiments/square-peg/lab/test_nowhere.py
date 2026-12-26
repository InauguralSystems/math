"""Proof draft A50 / L73. Exact checks for preserving polygonal square sets."""
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as F
from io import StringIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from endpoint import dot, point, sub
from nowhere import check, main
from search import search


EXAMPLE = Path(__file__).parent / "examples/nowhere.json"
RECTANGLE = [[0, 0], [10, 0], [10, 4], [0, 4]]


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def corner_sets(report):
    return {frozenset(point(p) for p in square["vertices"].values())
            for square in report["squares"]}


class NowhereTests(unittest.TestCase):
    def test_one_square_on_obtuse_triangle(self):
        data = json.loads(EXAMPLE.with_name("obtuse.json").read_text(encoding="utf-8"))
        out = check(data, inventory=True)
        self.assertTrue(out["inventory"]["finite_list_complete"])
        self.assertEqual(corner_sets(out["inventory"]), {
            frozenset((x, y) for x in (F(-2, 5), F(2, 5)) for y in (0, F(4, 5)))})
        self.assertEqual(out["slot"]["cuts"], [(F(-11, 250), 0), (F(11, 250), 0)])
        self.assertEqual(out["slot"]["turns"], 2067)

    def test_two_original_squares(self):
        out = check(sample(), inventory=True)
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["edge"], 0)
        self.assertEqual(out["edge_parameter"], F(11, 24))
        self.assertEqual(out["other_edges_distance_squared"], F(169, 8))
        self.assertEqual(out["radius_squared_strict_limit"], F(1, 5))
        self.assertEqual(out["eta"], F(1, 5))
        self.assertTrue(out["inventory"]["finite_list_complete"])
        self.assertEqual(corner_sets(out["inventory"]), {
            frozenset([(0, 0), (0, 6), (6, 0), (6, 6)]),
            frozenset([(0, 4), (4, 0), (4, 8), (8, 4)])})
        slot = out["slot"]
        self.assertEqual(slot["cuts"], [(F(27, 5), 0), (F(28, 5), 0)])
        self.assertEqual(slot["scale"], F(1, 20))
        self.assertEqual(slot["turns"], 400)
        self.assertEqual(slot["V_area_magnitude_over_pi_exceeds"], 1)

    def test_nearest_completion_interior(self):
        result = check(sample())["completions"]
        self.assertEqual(result["closest_edges"], [1, 2, 2])
        # The absolute completion segment runs from (6,0) to (0,12).
        self.assertEqual(set(result["hull_relative_to_p"]),
                         {(F(-11, 2), 12), (F(1, 2), 0)})
        foot = (F(2, 5), F(1, 5))
        self.assertEqual(dot(foot, (-6, 12)), 0)
        self.assertEqual(dot(foot, foot), result["distance_squared"])
        self.assertGreater(min(dot(p, p) for p in result["hull_relative_to_p"]),
                           result["distance_squared"])

    def test_remaining_arc_independent_inventory(self):
        data = sample()
        out = check(data, inventory=True)
        left, right = out["slot"]["cuts"]
        kept = [right]+data["polygon"][1:]+[data["polygon"][0], left]
        report = search(dict(Q=kept, T=kept, P=kept))
        self.assertTrue(report["finite_list_complete"])
        self.assertEqual(corner_sets(report), corner_sets(out["inventory"]))

    def test_vertex_of_existing_square(self):
        for p in [[4, 0], [6, 0], [0, 6], [8, 4]]:
            out = check(sample() | {"p": p})
            self.assertEqual(out["status"], "square_vertex")
            self.assertEqual(out["completions"]["distance_squared"], 0)
            self.assertNotIn("eta", out)
            self.assertNotIn("slot", out)
            self.assertEqual(point(out["witness"]["vertices"]["X"]), tuple(p))

    def test_family_can_be_preserved(self):
        data = sample() | {"polygon": RECTANGLE, "p": [10, 2]}
        out = check(data, inventory=True)
        self.assertFalse(out["inventory"]["finite_list_complete"])
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["other_edges_distance_squared"], 4)
        self.assertEqual(out["completions"]["distance_squared"], 2)
        self.assertEqual(out["radius_squared_strict_limit"], F(4, 25))

    def test_family_samples_can_miss_vertex(self):
        data = sample() | {"polygon": RECTANGLE, "p": [7, 0]}
        out = check(data, inventory=True)
        self.assertFalse(out["inventory"]["finite_list_complete"])
        self.assertTrue(all((7, 0) not in square for square in corner_sets(out["inventory"])))
        self.assertEqual(out["status"], "square_vertex")
        self.assertEqual(point(out["witness"]["vertices"]["X"]), (7, 0))
        self.assertEqual(out["witness"]["side_squared"], "16")

    def test_cyclic_order_and_reversal(self):
        data = sample()
        polygon = data["polygon"]
        for i in range(3):
            order = polygon[i:]+polygon[:i]
            for sign in (-1, 1):
                ring = order[::sign]
                out = check(data | {"polygon": ring+ring[:1]})
                edge = out["edge"]
                self.assertEqual(ring[edge], [0 if sign == 1 else 12, 0])
                self.assertEqual(out["edge_parameter"], F(11 if sign == 1 else 13, 24))
                self.assertEqual(out["slot"]["cuts"][::sign], [(F(27, 5), 0), (F(28, 5), 0)])
                self.assertEqual(out["completions"]["distance_squared"], F(1, 5))

    def test_oblique_irrational_edge_length(self):
        for sign in (-1, 1):
            def move(q):
                x, y = point(q)
                return [x-sign*y+7, x+sign*y-3]

            data = sample()
            polygon = list(map(move, data["polygon"]))
            p = move(data["p"])
            out = check(data | {"polygon": polygon, "p": p}, inventory=True)
            self.assertEqual(out["other_edges_distance_squared"], F(169, 4))
            self.assertEqual(out["completions"]["distance_squared"], F(2, 5))
            eta, slot = out["eta"], out["slot"]
            self.assertEqual(slot["half_length_squared"], eta**2/8)
            self.assertGreater(slot["half_length_squared"], (5*slot["scale"]/4)**2)
            a, b = slot["cuts"]
            self.assertEqual([x+y for x, y in zip(a, b)], [2*x for x in p])
            self.assertEqual(sub(p, a), (eta/4, eta/4))

    def test_near_vertex_and_area_targets(self):
        for x in [F(1, 10**45), F(6)-F(1, 10**45), F(4)+F(1, 10**45)]:
            for target in [F(1, 10**120), 10**50]:
                out = check(sample() | {"p": [x, 0], "target_over_pi": target})
                eta, slot = out["eta"], out["slot"]
                self.assertGreater(eta, 0)
                self.assertLess(25*eta**2, out["other_edges_distance_squared"])
                self.assertLess(eta**2, out["completions"]["distance_squared"])
                self.assertLess((slot["turns"]-1)*slot["scale"]**2, target)
                self.assertGreaterEqual(slot["turns"]*slot["scale"]**2, target)

    def test_bad_inputs(self):
        for change in [{"p": [0, 0]}, {"p": [1, 1]}, {"p": [30, 0]}, {"p": [True, 0]},
                       {"p": [0, "1/0"]}, {"p": None}, {"polygon": [[0, 0], [1, 0]]},
                       {"polygon": [[0, 0], [12, 0], [0, 1], [12, 1]]},
                       {"polygon": [[0, 0], [12, 0], [12, 0], [0, 12]]},
                       {"target_over_pi": 0}, {"target_over_pi": True},
                       {"target_over_pi": "-1/2"}, {"eta": 1}, {"status": "certified"}]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(sample() | change)

    def test_cli(self):
        def run(args, text=""):
            out, err = StringIO(), StringIO()
            with patch.object(sys, "argv", ["nowhere.py"]+args), \
                 patch.object(sys, "stdin", StringIO(text)), \
                 redirect_stdout(out), redirect_stderr(err):
                try:
                    code = main()
                except SystemExit as exc:
                    code = exc.code
            return code, out.getvalue(), err.getvalue()

        code, text, errors = run(["--inventory", str(EXAMPLE)])
        self.assertEqual((code, errors), (0, ""))
        self.assertEqual(len(json.loads(text)["inventory"]["squares"]), 2)
        code, text, errors = run(["-"], json.dumps(sample() | {"p": [4, 0]}))
        self.assertEqual((code, errors), (1, ""))
        self.assertEqual(json.loads(text)["status"], "square_vertex")
        code, text, errors = run(["-"], "{}")
        self.assertEqual((code, text), (2, ""))
        self.assertNotIn("Traceback", errors)


if __name__ == "__main__":
    unittest.main()
