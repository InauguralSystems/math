"""A30 / L53. Status: Proof draft. Interior crosscut controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from crosscuts import check


HERE = Path(__file__).resolve().parent
SAMPLE = HERE / "examples" / "crosscuts.json"
U = json.loads(SAMPLE.read_text(encoding="utf-8"))
SQUARE = [[0, 0], [4, 0], [4, 4], [0, 4]]


class CrosscutTests(unittest.TestCase):
    def test_concave_polygon(self):
        result = check(U)
        self.assertTrue(result["verified"])
        self.assertTrue(result["same_increment"])
        self.assertEqual(result["start"], (4, 4))
        self.assertEqual(result["end"], (2, 4))
        self.assertEqual(result["polygon_signed_area"], 28)
        self.assertEqual(result["direct_increment"], -4)
        rows = result["crosscuts"]
        self.assertEqual([r["crosscut_integral"] for r in rows], [4, F(1, 4), -F(3, 4)])
        self.assertEqual([r["signed_area"] for r in rows], [8, F(17, 4), F(13, 4)])
        self.assertEqual([r["increment"] for r in rows], [-4, -4, -4])

    def test_orientation_reversal(self):
        ring = U["polygon"]
        result = check(dict(U, polygon=ring[:1]+ring[:0:-1], interval=["5/2", "9/2"],
                            crosscuts=[p[::-1] for p in U["crosscuts"]]))
        self.assertTrue(result["verified"])
        self.assertEqual(result["polygon_signed_area"], -28)
        self.assertEqual(result["direct_increment"], 4)
        self.assertEqual([r["signed_area"] for r in result["crosscuts"]], [-8, -F(17, 4), -F(13, 4)])

    def test_complement_wraps(self):
        result = check(dict(U, interval=["11/2", "23/2"], crosscuts=[p[::-1] for p in U["crosscuts"]]))
        self.assertTrue(result["verified"])
        self.assertEqual(result["direct_increment"], -24)
        self.assertEqual([r["signed_area"] for r in result["crosscuts"]], [20, F(95, 4), F(99, 4)])

    def test_collinear_extension_at_reflex_vertex(self):
        beta = [[4, 2], [4, 1], [2, 1], [2, 2]]
        result = check(dict(U, interval=[4, 5], crosscuts=[beta]))
        self.assertTrue(result["verified"])
        self.assertEqual(result["crosscuts"][0]["signed_area"], 2)

    def test_alternatives_may_cross(self):
        cuts = [[[0, 0], [4, 4]], [[0, 0], [2, 1], [2, 3], [4, 4]],
                [[0, 0], [1, 3], [4, 4]]]
        result = check({"polygon": SQUARE + SQUARE[:1], "interval": [0, 2], "crosscuts": cuts})
        self.assertTrue(result["verified"])
        self.assertEqual([c["signed_area"] for c in result["crosscuts"]], [8, 8, 12])
        self.assertEqual(result["direct_increment"], 0)

    def test_same_edge_endpoints(self):
        result = check({"polygon": SQUARE, "interval": [0.25, 0.75],
                        "crosscuts": [[[1, 0], [2, 1], [3, 0]]]})
        self.assertTrue(result["verified"])
        self.assertEqual(result["crosscuts"][0]["signed_area"], 1)

    def test_exterior_chord(self):
        # The straight chord crosses the empty notch without touching either wall again.
        with self.assertRaisesRegex(ValueError, "crosscut 1:.*outside"):
            check(dict(U, crosscuts=[U["crosscuts"][0], [[4, 4], [2, 4]]]))

    def test_invalid_cuts(self):
        for name, beta in (
            ("wrong direction", U["crosscuts"][0][::-1]),
            ("crosses wall", [[4, 4], [5, 5], [1, 5], [2, 4]]),
            ("touches corner", [[4, 4], [5, 2], [4, 2], [3, 1], [1, 1], [2, 4]]),
            ("overlap", [[4, 4], [4, 2], [3, 1], [1, 1], [2, 4]]),
            ("self crossing", [[4, 4], [5, 3], [4.5, 3], [5, 4], [5, 1], [1, 1], [2, 4]]),
            ("zero length", [[4, 4], [4, 4], [2, 4]]),
            ("invalid rational", [[4, 4], [2, "1/0"]]),
        ):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "crosscut 0"):
                check(dict(U, crosscuts=[beta]))

    def test_bad_polygons_and_intervals(self):
        for d in (None, {}, dict(U, crosscuts=[]), dict(U, polygon=[]), dict(U, interval=[0, 8]),
                  dict(U, interval=[8, 9]), dict(U, interval=[4, 3]),
                  dict(U, polygon=[[0, 0], [2, 0], [0, 2], [2, 2]])):
            with self.subTest(data=d), self.assertRaises(ValueError):
                check(d)
        with self.assertRaisesRegex(ValueError, "closing edge"):
            check(dict(U, polygon=[[0, 0], [2, 0], [0, 2], [2, 2]]))

    def test_incorrect_area_detected(self):
        with patch("crosscuts.winding_area", return_value=F(1)):
            result = check(U)
        self.assertFalse(result["verified"])
        self.assertFalse(result["same_increment"])
        self.assertFalse(result["crosscuts"][0]["checks"]["shoelace"])

    def test_cli(self):
        for raw, code in ((SAMPLE.read_text(encoding="utf-8"), 0), ('{"polygon":[]}', 2), ("{", 2)):
            process = subprocess.run([sys.executable, "-B", str(HERE / "crosscuts.py"), "-"],
                                     input=raw, text=True, capture_output=True)
            self.assertEqual(process.returncode, code, process.stderr)
            if not code:
                report = json.loads(process.stdout)
                self.assertEqual(report["status"], "Proof draft")
                self.assertEqual(report["direct_increment"], "-4")


if __name__ == "__main__":
    unittest.main()
