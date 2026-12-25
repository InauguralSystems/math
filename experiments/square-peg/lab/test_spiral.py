"""Exact checks for the finite spiral tool."""

from fractions import Fraction as Q
import json
from pathlib import Path
import random
import subprocess
import sys
import unittest

import spiral


HERE = Path(__file__).resolve().parent
EXAMPLE = (HERE / "spiral-example.json").read_text(encoding="utf-8")


def example():
    return json.loads(EXAMPLE, parse_float=str)


def run(data):
    return spiral.check(spiral.load_profile(json.dumps(data)))


class SpiralTests(unittest.TestCase):
    def test_example_and_witnesses(self):
        profile = spiral.load_profile(EXAMPLE)
        result = spiral.check(profile)
        self.assertEqual(result["status"], "pass")
        self.assertTrue(result["injective"])
        self.assertEqual(result["distinct_squares_at_least"], 64)
        self.assertEqual(result["side_strictly_above"], "18/5")
        self.assertEqual(result["side_squared_strictly_above"], Q(324, 25))
        self.assertEqual(result["measurements"]["phase_swing"], 1)
        self.assertEqual(result["measurements"]["radius_squared_error"], Q(1, 90000000))
        signs = result["scaled_witnesses"]
        x, p, q = (signs[key] for key in ("x", "p", "q"))
        self.assertEqual(x, Q(18000000, 89999))
        self.assertTrue(x <= p <= 3300 <= q <= 8995)
        f = profile.f
        self.assertEqual(f(x + 300), Q(9, 10) * f(x))
        eta = Q(1, 960000)
        self.assertEqual(signs["p_margin"], f(p)+f(p+605)-2*f(p+300)-eta*f(x))
        self.assertEqual(signs["q_margin"], 2*f(q+302)-f(q)-f(q+605)-eta*f(300))
        self.assertGreater(min(signs["p_margin"], signs["q_margin"]), 0)

    def test_non_knot_b_and_shifted_time(self):
        data = example()
        data["b"] = "2401/1"
        knots = data["knots"]
        knots[-2]["F"] = "8.9992"
        del knots[3]
        # Set the endpoint from the interpolated reference at b.
        p = spiral.load_profile(json.dumps(data))
        knots[-1]["F"] = str(p.f(p.B) * Q(9, 10))
        knots[-1]["t"] = 90000
        self.assertEqual(run(data)["status"], "pass")
        before = run(data)["scaled_witnesses"]
        for knot in knots:
            knot["t"] = str(Q(knot["t"]) - 1600)
        data["b"] = 801
        after = run(data)["scaled_witnesses"]
        for key in ("x", "p", "q"):
            self.assertEqual(after[key], before[key] - 200)

    def test_full_phase_window_not_only_knots(self):
        psi = spiral.Linear((Q(0), Q(700)), (Q(0), Q(2)))
        swing, u, v = spiral.window_max(psi)
        self.assertEqual(swing, Q(121, 70))
        self.assertEqual(v - u, 605)
        data = example()
        data["knots"][-1]["psi"] = 2
        self.assertEqual(run(data)["status"], "inconclusive")

    def test_phase_window_random_against_all_vertices(self):
        rng = random.Random(439)
        for _ in range(80):
            times = tuple(map(Q, sorted(rng.sample(range(3000), 13))))
            values = tuple(Q(rng.randint(-10, 10), 13) for _ in times)
            psi = spiral.Linear(times, values)
            candidates = [(u, v) for u in times for v in times if abs(u-v) <= 605]
            candidates += [(u, u+d) for u in times for d in (-605, 605)
                           if times[0] <= u+d <= times[-1]]
            expected = max(abs(psi(u)-psi(v)) for u, v in candidates)
            swing, a, b = spiral.window_max(psi)
            self.assertEqual(expected, swing)
            self.assertLessEqual(b-a, 605)
            self.assertEqual(swing, abs(psi(a)-psi(b)))

    def test_no_rounding_on_thresholds(self):
        data = example()
        data["knots"][1]["R"] = str(9 + Q(9, 9600000))
        self.assertEqual(run(data)["status"], "pass")
        data["knots"][1]["R"] = str(9 + Q(9, 9600000) + Q(1, 10**60))
        self.assertEqual(run(data)["status"], "inconclusive")
        data = example()
        data["knots"][2]["psi"] = "-1.000000000000000000000000000001"
        self.assertEqual(run(data)["status"], "inconclusive")

    def test_inconclusive_has_no_bound(self):
        for i, key, value in ((0, "F", "9.1"), (1, "F", 10), (4, "F", "8.999"),
                              (5, "F", "8.1000000000000000000001"), (5, "t", 74401)):
            data = example()
            data["knots"][i][key] = value
            if key == "t":
                data["b"] = 2401
            with self.subTest(i=i, key=key):
                report = run(data)
                self.assertEqual(report["status"], "inconclusive")
                self.assertTrue(report["failed"])
                self.assertNotIn("distinct_squares_at_least", report)

    def test_constant_radius_and_intersecting_arcs(self):
        data = example()
        data["knots"] = [{"t": 0, "F": 10}, {"t": 2400, "F": 9},
                         {"t": 74400, "F": 9}, {"t": 76800, "F": "8.1"}]
        result = run(data)
        self.assertEqual(result["status"], "pass")
        self.assertFalse(result["injective"])
        self.assertEqual(result["distinct_squares_at_least"], 1)
        self.assertEqual(result["scaled_witnesses"]["x"], 0)

    def test_injectivity_reversals_and_shared_endpoints(self):
        cases = [
            ([1, 1], ["1/4"], True), ([1, 1], [1], False),
            ([1, 1], [0], False), ([1, 1, 1], ["1/2", "3/4"], True),
            ([1, 1, 1], ["1/2", "1/4"], False),
            ([1, 2, 1], ["1/5", "1/2"], True), ([1, 2, 1], ["1/5", "3/2"], False),
            ([1, 2, 1], ["1/5", 0], False),
            ([1, 3, 2, 1], ["1/4", "1/2", 1], False),
            ([1, 3, 2, 1], ["1/4", "1/2", "3/4"], True),
        ]
        for radii, phases, expected in cases:
            rows = [{"t": i, "F": r, "psi": str(Q(h)-i)}
                    for i, (r, h) in enumerate(zip(radii, [0] + phases))]
            profile = spiral.load_profile(json.dumps({"k": 8, "b": 0, "knots": rows}))
            with self.subTest(rows=rows):
                self.assertEqual(spiral.injective(profile), expected)

    def test_bad_inputs(self):
        for bad in ('{"k":8,"k":16}', '{}', '[]', 'NaN', 'null', EXAMPLE.replace('"k": 8', '"k": 7'),
                    EXAMPLE.replace('"k": 8', '"k": true'), EXAMPLE.replace('"t": 0,', '"t": 2400,'),
                    EXAMPLE.replace('"F": 12', '"F": "3/0"'), EXAMPLE.replace('"psi":', '"pssi":'),
                    EXAMPLE.replace('"R": 9,', '"R": 0,')):
            with self.subTest(bad=bad[:40]), self.assertRaises(ValueError):
                spiral.load_profile(bad)

    def test_cli(self):
        for payload, code in ((EXAMPLE, 0), (EXAMPLE.replace('"b": 2400', '"b": 0'), 1), ("{", 2)):
            p = subprocess.run([sys.executable, "-B", str(HERE / "spiral.py"), "-"],
                               input=payload, text=True, capture_output=True)
            self.assertEqual(p.returncode, code, p.stderr)
            if code < 2:
                self.assertEqual(json.loads(p.stdout)["status"], ("pass", "inconclusive")[code])
            else:
                self.assertIn("error", p.stderr)


if __name__ == "__main__":
    unittest.main()
