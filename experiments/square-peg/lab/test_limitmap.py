"""Proof draft A93 / L116. Exact V fibers and limiting comparisons."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import unittest

from limitmap import C, ZERO, ONE, check, _encode, _fiber, _maps, _number, _point


EXAMPLE = json.loads((Path(__file__).parent / "examples/limitmap.json").read_text())
ROOT = ONE+C


class LimitMapTest(unittest.TestCase):
    def test_field(self):
        self.assertEqual(ROOT*ROOT, _number(2))
        self.assertEqual((ONE-C)/(ONE+C), C)
        self.assertEqual(ONE/ROOT, _number([0, "1/2"]))
        self.assertLess(_number("1.414213562373095"), ROOT)
        self.assertGreater(_number("1.414213562373096"), ROOT)
        self.assertLess(-ROOT, -ONE)
        self.assertGreater(-C, -ONE)
        self.assertEqual(_number(_encode(C)), C)

    def test_forward_fiber_and_moving_inputs(self):
        seg, graph, below = check(EXAMPLE)["forward"]
        self.assertEqual(seg["kind"], "segment")
        self.assertEqual([p["parameters"] for p in seg["endpoints"]],
                         [(ZERO, -ONE), (ONE/ROOT, ZERO)])
        self.assertEqual([p["other"] for p in seg["endpoints"]],
                         [(-C*ROOT, ROOT), (-C/ROOT, ONE/ROOT)])
        self.assertEqual(seg["fixed_input_limit"]["parameters"], (ROOT/_number(4), -ONE/_number(2)))
        for row in seg["approximants"]:
            self.assertNotEqual(row["moving_inputs"][0]["target"], row["moving_inputs"][1]["target"])
            for i, item in enumerate(row["moving_inputs"]):
                self.assertEqual(item["parameters"], seg["endpoints"][i]["parameters"])
        self.assertEqual(graph["endpoints"], [dict(parameters=(ONE, ONE), other=(ONE, C))])
        self.assertEqual(below["kind"], "point")
        self.assertGreater(below["endpoints"][0]["other"][0], ONE)

    def test_inverse_selection(self):
        r = check(EXAMPLE)
        seg, step = r["inverse"][0], r["steps"][0]
        t = _number("5/4")
        self.assertEqual(seg["target"], step["target"])
        self.assertEqual([p["parameters"] for p in seg["endpoints"]],
                         [(ZERO, -t/ROOT), (t, ZERO)])
        self.assertEqual([p["passes"] for p in step["endpoints"]], [False, True])
        self.assertFalse(step["fixed_input_limit"]["passes"])
        self.assertEqual(step["fixed_input_limit"]["delta"][1], -ROOT/_number(16))
        for row in step["approximants"]:
            self.assertTrue(row["passes"])
            self.assertEqual(row["parameters"], (t, ZERO))
        self.assertEqual(json.loads(json.dumps(r, default=_encode))["slope"], ["-1", "1"])

    def test_translated_v(self):
        result = check(dict(vertex=[1, [1, -1]], n=[1, 100],
                            forward=[[["1/2", "1/2"], ["3/2", -1]], [0, 0]]))
        seg, graph = result["forward"]
        self.assertEqual(seg["endpoints"][0]["parameters"], (ONE, _number("1/2")))
        self.assertEqual(seg["fixed_input_limit"]["parameters"],
                         _point([[1, "1/8"], "3/4"]))
        self.assertEqual(graph["endpoints"][0]["other"], (ZERO, ZERO))

    def test_round_trip_in_all_quadrants(self):
        for s in [ZERO, C*_number("99/100"), C]:
            for u, v in product(map(_number, range(-2, 3)), repeat=2):
                q, z = _maps((u, v), s)
                self.assertEqual(q[0]-z[0], u-v)
                for inv, target in enumerate([q, z]):
                    ends = _fiber(target, s, bool(inv))
                    if s == C and u >= ZERO and v <= ZERO and u != v:
                        self.assertEqual(len(ends), 2)
                        self.assertLessEqual(ends[0][0], u)
                        self.assertGreaterEqual(ends[1][0], u)
                    else:
                        self.assertEqual(ends, [(u, v)])

    def test_steps_from_each_quadrant(self):
        steps = [dict(base=[u, v], d=Fraction(1, 2), e=e)
                 for u, v in product(range(-1, 2), repeat=2)
                 for e in [[-1, 1], 0, [1, -1]]]
        for row in check(dict(steps=steps, n=[2, 19]))["steps"]:
            last = row["endpoints"][-1]
            self.assertTrue(last["passes"])
            self.assertGreaterEqual(last["delta"][0], (ONE/ROOT-C)/_number(2))

    def test_invalid(self):
        for data in [None, {}, dict(forward=[["1/0", 1]]), dict(inverse=["bad"]),
                     dict(steps=[None]), dict(steps=[dict(base=[1, 0], d=0, e=0)]),
                     dict(steps=[dict(base=[1, 0], d=1, e="0.415")]),
                     dict(EXAMPLE, n=[0]), dict(EXAMPLE, vertex=[True, 1])]:
            with self.assertRaises(ValueError):
                check(data)


if __name__ == "__main__":
    unittest.main()
