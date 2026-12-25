"""Proof draft A47 (L70). Exact separation and first-attachment controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from attachment import check, completion_hull
from directional import distance2


def example():
    return json.loads((Path(__file__).parent / "examples/attachment.json").read_text())


class AttachmentTests(unittest.TestCase):
    def test_nearest_interior_completion(self):
        result = check(example())
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["prior_distance_squared"], F(9801, 100))
        self.assertEqual(result["completions"]["distance_squared"], F(1, 200))
        self.assertEqual(result["radius_squared_strict_limit"], F(1, 200))
        # The closest point is in a segment interior, away from every hull vertex.
        poly = result["completions"]["hull_relative_to_tip"]
        self.assertGreater(min(x*x+y*y for x, y in poly), distance2(poly))
        self.assertEqual(result["eta"], F(7, 200))
        self.assertEqual(result["spiral"]["scale"], F(7, 800))
        self.assertEqual(result["spiral"]["turns"], 16794)

    def test_separation_and_minimum_turns(self):
        for target in [F(1, 10**20), F(9, 7), 10**50]:
            result = check(example() | dict(target_over_pi=target))
            eta, spiral = result["eta"], result["spiral"]
            self.assertLess(25*eta**2, result["prior_distance_squared"])
            self.assertLess(eta**2, result["completions"]["distance_squared"])
            scale, N = spiral["scale"], spiral["turns"]
            self.assertLess(3*scale, eta)
            self.assertLess((N-1)*scale**2, target)
            self.assertLessEqual(target, N*scale**2)

    def test_single_edge_and_collapsed_triples(self):
        for arc in [[[0, 0], [3, 4]], [[-3, -4], [0, 0], [3, 4]]]:
            result = check(dict(arc=arc, target_over_pi=2))
            self.assertEqual(result["prior_distance_squared"], 25)
            self.assertEqual(result["completions"]["distance_squared"], 25)
            self.assertEqual(result["radius_squared_strict_limit"], 1)

    def test_similarity(self):
        arc = [[0, 0], [10, 0], [10, 10], [F(1, 10), 10]]
        for sign in [1, -1]:
            rotated = [[2*x-sign*y+7, x+2*sign*y-3] for x, y in arc]
            result = check(dict(arc=rotated, target_over_pi="1/2"))
            self.assertEqual(result["prior_distance_squared"], F(9801, 20))
            self.assertEqual(result["completions"]["distance_squared"], F(1, 40))

    def test_rank_deficient_edge_triple(self):
        # A=(0,a), B=(b,-b), C=(c,0). The only constraint is c=a+2b.
        triples = [((0, 0), (0, 1)), ((0, 0), (1, -1)), ((0, 0), (3, 0))]
        self.assertEqual(set(completion_hull(triples, 1)), {(0, 0), (2, 2)})
        triples[-1] = ((0, 1), (3, 1))
        self.assertEqual(completion_hull(triples, 1), [])

    def test_reject_existing_square(self):
        data = example()
        data["arc"][-1] = [-1, 10]
        result = check(data)
        self.assertEqual(result["status"], "contains_square")
        self.assertEqual(result["witness"]["side_squared"], "100")
        self.assertNotIn("spiral", result)

    def test_invalid_inputs(self):
        for bad in [None, {}, dict(arc=[[1, 0]]), dict(arc=[[0, 0], [0, 0]]),
                    dict(arc=[[0, 0], [2, 0], [1, 0]]),
                    dict(arc=[[0, 0], [2, 2], [0, 1], [2, 1]]),
                    dict(arc=[[0, 0], [True, 1]]), dict(target_over_pi=False),
                    dict(target_over_pi=0), dict(target_over_pi="-1/3")]:
            with self.assertRaises(ValueError):
                check(example() | bad if bad else bad)
