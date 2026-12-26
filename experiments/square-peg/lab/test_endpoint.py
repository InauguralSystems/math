"""Controls for the exact polygonal checks of A15, equation (2)."""
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from endpoint import check


HERE = Path(__file__).resolve().parent
EXAMPLE = HERE / "examples" / "endpoint.json"
BOX = [[0, 0], [0, 2], [2, 2], [2, 0]]


class EndpointTests(unittest.TestCase):
    def compare(self, arc, z, expected):
        result = check({"arc": arc, "z": z})
        self.assertTrue(result["matches"])
        self.assertEqual(result["endpoint_winding"], expected)
        self.assertEqual(result["direct_winding"], expected)
        if result["first_hit"]:
            self.assertEqual(sum(result["turn_corrections"].values()), expected)
        return result

    def test_spiral_cli_and_first_of_many_hits(self):
        output = subprocess.check_output(
            [sys.executable, "-B", str(HERE / "endpoint.py"), str(EXAMPLE)], text=True)
        report = json.loads(output)
        self.assertEqual(report["test"], "A15")
        self.assertEqual(report["first_hit"], {
            "point": ["1", "-2/3"], "edge": 17, "parameter": "1/6", "vertex": False})
        self.assertEqual(report["sigma"], 1)
        self.assertEqual(report["endpoint_winding"], 5)
        self.assertTrue(report["matches"])
        arc = json.loads(EXAMPLE.read_text())["arc"]
        self.compare(arc[::-1], [0, 0], -5)

    def test_rotations_reversal_and_reflection(self):
        for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1), (3, 4), (-4, 3)):
            for sign in (-1, 1):
                def transform(x, y):
                    return [7+a*x-sign*b*y, -5+b*x+sign*a*y]
                arc = [transform(*v) for v in BOX]
                for path, n in ((arc, -sign), (arc[::-1], sign)):
                    result = self.compare(path, transform(1, 1), n)
                    self.assertEqual(result["sigma"], n)
                    self.assertEqual(result["first_hit"]["point"],
                                     list(map(str, transform(1, 2))))

    def test_vertex_and_tangent(self):
        hit = self.compare([[0, 0], [1, 2], [2, 0]], [1, 1], -1)["first_hit"]
        self.assertTrue(hit["vertex"])
        self.assertEqual(hit["parameter"], "1")
        tangent = [[-1, 0], [-1, 4], [1, 3], [0, 2], [2, 1], [3, 0]]
        for arc in (tangent, tangent[::-1]):
            hit = self.compare(arc, [1, 2], 0)["first_hit"]
            self.assertEqual(hit["point"], ["1", "3"])

    def test_collinear_forward_ray(self):
        arc = [[0, 0], [0, 3], [1, 3], [1, 2], [3, 2], [3, 0]]
        for path, expected in ((arc, -1), (arc[::-1], 1)):
            report = self.compare(path, [1, 1], expected)
            self.assertEqual(report["first_hit"]["point"], ["1", "2"])
            self.assertTrue(report["first_hit"]["vertex"])

    def test_missed_ray(self):
        for z in ([1, -1], [1, 3], [3, 1]):
            report = self.compare(BOX, z, 0)
            self.assertIsNone(report["first_hit"])
            self.assertIsNone(report["turn_corrections"])
            self.assertIsNone(report["sigma"])
        self.compare([[0, 0], [1, 0], [2, 0]], [1, 1], 0)

    def test_crossing_chord_and_rational_input(self):
        arc = [[0, 0], [1, 2], [3, -2], [4, 0]]
        self.compare(arc, ["1/2", 0.25], -1)
        self.compare(arc, ["7/2", "-1/4"], 1)

    def test_decimal_stdin_preserves_exact_value(self):
        cmd = [sys.executable, "-B", str(HERE / "endpoint.py"), "-"]
        num = "1.99999999999999999999999999"
        result = subprocess.run(cmd, text=True, capture_output=True, check=True,
                                input='{"arc": [[0,0],[0,2],[2,2],[2,0]], "z": [1,' + num + ']}')
        self.assertEqual(json.loads(result.stdout)["endpoint_winding"], -1)

    def test_invalid_input(self):
        for arc, z in [
            (BOX, [3, 0]), (BOX, [1, 2]), (BOX, [0, 2]), (BOX, [False, 0]),
            (BOX, ["1/0", 1]), (BOX, [1]), ([], [1, 1]),
            (BOX + [BOX[0]], [1, 1]), ([BOX[0]] + BOX, [1, 1]),
            ([[0, 0], [1, 2], [2, 0], [1, 2], [3, 0]], [0, 1]),
            ([[0, 0], [3, 3], [0, 3], [3, 0]], [2, 2.5]),
            ([[0, 0], [0, 2], [1, 2], [0, 1], [2, 0]], [3, 1]),
        ]:
            with self.subTest(arc=arc, z=z), self.assertRaises(ValueError):
                check(dict(arc=arc, z=z))

    def test_wrong_sign_is_detected(self):
        with patch("endpoint.half_turn", return_value=1):
            report = check(dict(arc=BOX, z=[1, 1]))
        self.assertEqual(report["direct_winding"], -1)
        self.assertEqual(report["endpoint_winding"], 0)
        self.assertFalse(report["matches"])


if __name__ == "__main__":
    unittest.main()
