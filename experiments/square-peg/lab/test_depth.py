"""A28 / L51. Status: Proof draft. Controls for actual excursion depth."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from depth import check
from endpoint import direct_winding


HERE = Path(__file__).resolve().parent
EXAMPLE = json.loads((HERE / "examples/depth.json").read_text(encoding="utf-8"))


def alternating():
    """Forty nested rectangles on the right, joined by segments on the line."""
    arc = []
    for i in range(40):
        a = 1000 - i
        y = a if i % 2 else -a
        arc.extend([[0, y], [a, y], [a, -y], [0, -y]])
    return arc


class DepthTest(unittest.TestCase):
    def test_same_sign_chain(self):
        report = check(EXAMPLE)
        self.assertTrue(report["verified"])
        self.assertEqual(report["diameter_squared"], 7992002)
        self.assertEqual(report["m"], 2)
        self.assertEqual(report["signed_area"], 76881860)
        self.assertEqual(report["signed_area"], report["absolute_area_sum"])
        self.assertEqual(report["chosen_side"], "left")
        self.assertEqual(report["selected_ids"], list(range(4, 40, 2)))
        self.assertEqual(report["selected_area"], 34490130)
        self.assertEqual(report["tail_integral"], 34490130)
        self.assertEqual(report["lower_bound"], 20015996)
        for i, e in enumerate(report["excursions"]):
            self.assertEqual(e["parent"], i-2 if i >= 2 else None)
            self.assertEqual(e["height"], i//2 + 1)
            self.assertEqual(e["signed_depth"], e["height"])
            # Sample an interior point of this layer near its vertical edge.
            x = (1 if i % 2 else -1) * (1000-i-F(1, 2))
            self.assertEqual(direct_winding(EXAMPLE["arc"], (x, 0)), e["signed_depth"])

    def test_reversal(self):
        report = check(dict(EXAMPLE, arc=EXAMPLE["arc"][::-1]))
        self.assertTrue(report["verified"])
        self.assertEqual(report["normalizing_sign"], -1)
        self.assertEqual(report["signed_area"], -76881860)
        self.assertEqual(report["selected_area"], 34490130)
        self.assertEqual(report["excursions"][0]["parent"], 2)
        self.assertEqual(report["excursions"][0]["signed_depth"], -20)

    def test_deep_cancellation(self):
        arc = alternating()
        report = check({"arc": arc, "epsilon": 72000000})
        self.assertFalse(report["hypothesis"])
        self.assertFalse(report["verified"])
        self.assertIsNone(report["checks"]["lower_bound"])
        self.assertGreater(report["absolute_area_sum"], report["epsilon"])
        self.assertEqual(report["signed_area"], 78440)
        self.assertEqual(report["tail_integral"], 0)
        self.assertEqual(report["selected_ids"], [])
        self.assertEqual(report["excursions"][-1]["height"], 40)
        for i, e in enumerate(report["excursions"]):
            self.assertEqual(e["signed_depth"], 1-i%2)
            self.assertEqual(direct_winding(arc, (1000-i-F(1, 2), 0)), e["signed_depth"])
        low = check({"arc": arc, "epsilon": 70000})
        self.assertTrue(low["verified"])
        self.assertEqual(low["tail_integral"], 78440)
        self.assertGreater(low["selected_area"], low["tail_integral"])

    def test_interior_hit(self):
        arc = [[3, 0], [4, 1], [1, 2], [3, 3]]
        report = check({"arc": arc, "epsilon": "1/2"})
        self.assertTrue(report["verified"])
        self.assertEqual(report["side_integrals"], {"left": -F(5, 3), "right": F(2, 3)})
        self.assertEqual(report["excursions"][0]["interval"], [0, F(4, 3)])
        self.assertEqual(report["signed_area"], -1)

    def test_tangent_contact(self):
        nested = [[0, 0], [3, 0], [3, 3], [0, 3], [1, 2], [0, 1]]
        report = check({"arc": nested, "epsilon": 1})
        self.assertTrue(report["verified"])
        outer, inner = report["excursions"]
        self.assertEqual(outer["layer_area"], 8)
        self.assertEqual(inner["parent"], 0)
        self.assertEqual(inner["signed_depth"], 0)
        touching = [[0, 0], [1, "1/2"], [0, 1], [1, "3/2"], [0, 2]]
        result = check({"arc": touching, "epsilon": "0.9"})
        self.assertTrue(result["verified"])
        self.assertEqual([e["height"] for e in result["excursions"]], [1, 1])

    def test_branching(self):
        arc = [[0, 0], [5, 0], [5, 6], [0, 6], [0, 5], [2, 5],
               [2, 4], [0, 4], [0, 3], [2, 3], [2, 2], [0, 2]]
        report = check({"arc": arc, "epsilon": 25})
        self.assertTrue(report["verified"])
        self.assertEqual([e["parent"] for e in report["excursions"]], [None, 0, 0])
        self.assertEqual([e["layer_area"] for e in report["excursions"]], [26, 2, 2])
        self.assertEqual(report["tail_integral"], 26)
        self.assertEqual(report["selected_area"], 30)

    def test_line_only(self):
        report = check({"arc": [[0, 0], [0, 2]], "epsilon": 1})
        self.assertEqual(report["excursions"], [])
        self.assertEqual(report["signed_area"], 0)
        self.assertFalse(report["verified"])

    def test_corrupt_area(self):
        with patch("depth.integral", return_value=F(-1)):
            report = check({"arc": [[0, 0], [1, 0], [1, 1], [0, 1]], "epsilon": "1/2"})
        self.assertTrue(report["hypothesis"])
        self.assertFalse(report["checks"]["signed_identity"])
        self.assertFalse(report["verified"])

    def test_invalid(self):
        for arc in ([], [[0, 0], [2, 1]], [[0, 0], [1, 0], [0, 0]],
                    [[0, 0], [2, 2], [2, 0], [0, 2]], [[0, 0], [0, 3], [0, 2]]):
            with self.subTest(arc=arc), self.assertRaises(ValueError):
                check({"arc": arc, "epsilon": 1})
        for eps in (0, -1, True, "1/0", None):
            with self.subTest(eps=eps), self.assertRaisesRegex(ValueError, "epsilon"):
                check({"arc": [[0, 0], [0, 1]], "epsilon": eps})

    def test_stdin_and_strict_threshold(self):
        for eps, code in (("0.999", 0), ("1.0", 1), ("0", 2)):
            data = '{"arc":[[0,0],[1,0],[1,1],[0,1]],"epsilon":' + eps + '}'
            proc = subprocess.run([sys.executable, "-B", str(HERE / "depth.py"), "-"],
                                  input=data, text=True, capture_output=True)
            self.assertEqual(proc.returncode, code, proc.stderr)
            if code != 2:
                report = json.loads(proc.stdout)
                self.assertEqual(report["verified"], code == 0)
                self.assertEqual(report["epsilon"], str(F(eps)))


if __name__ == "__main__":
    unittest.main()
