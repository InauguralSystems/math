"""A29 / L52. Status: Proof draft. Controls for winding and signed sections."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import random
import subprocess
import sys
import unittest
from unittest.mock import patch

import cancellation
from sections import check


HERE = Path(__file__).resolve().parent
SAMPLE = HERE / "examples" / "sections.json"
EXAMPLE = json.loads(SAMPLE.read_text(encoding="utf-8"))


class SectionTests(unittest.TestCase):
    def test_two_sides_and_interior_zero(self):
        result = check(EXAMPLE)
        self.assertTrue(result["verified"])
        self.assertEqual(result["return_line"], 0)
        self.assertEqual(result["path_integral"], F(5, 2))
        self.assertEqual(result["winding_integral"], -F(5, 2))
        self.assertEqual(result["jump_integral"], -F(5, 2))
        self.assertEqual(result["absolute_section"], F(31, 6))
        self.assertEqual(result["absolute_winding"], F(21, 2))
        self.assertEqual(result["integrated_discrepancy"], 12)
        self.assertEqual(result["integrated_variation"], 19)
        left, middle, right = result["cells"]
        self.assertEqual(left["side"], "left")
        self.assertEqual(left["signed_jumps_at_midpoint"], [-F(5, 2)])
        self.assertEqual(middle["side"], "right")
        self.assertEqual(middle["signed_jumps_at_midpoint"], [F(3, 2), -2])
        self.assertEqual(middle["density_limits"], [-2, 1])
        self.assertEqual(middle["interior_zero"], F(4, 3))
        self.assertEqual(middle["absolute_section"], F(5, 3))
        self.assertEqual([b["winding"] for b in middle["bands_at_midpoint"]], [1, 0, -1])
        self.assertIsNone(right["interior_zero"])

    def test_reversal_and_reflection(self):
        for reverse in (False, True):
            arc = [[5-2*x, 3*y-7] for x, y in EXAMPLE["arc"]]
            if reverse:
                arc.reverse()
            result = check({"arc": arc})
            self.assertTrue(result["verified"])
            self.assertEqual(result["return_line"], 5)
            self.assertEqual(result["winding_integral"], -15 if reverse else 15)
            self.assertEqual(result["absolute_section"], 31)
            self.assertEqual(result["absolute_winding"], 63)
            self.assertEqual(result["integrated_discrepancy"], 72)
            middle = result["cells"][1]
            self.assertEqual(middle["side"], "left")
            self.assertEqual(middle["interior_zero"], F(7, 3))

    def test_zero_section_with_nonzero_winding(self):
        # Two right rectangles have equal areas and opposite orientations.
        arc = [[0, 0], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, "21/10"],
               [0, "21/10"], [1, "21/10"], [1, "11/10"], [0, "11/10"]]
        result = check({"arc": arc})
        self.assertTrue(result["verified"])
        right = result["cells"][1]
        self.assertEqual(right["density_limits"], [0, 0])
        self.assertIsNone(right["interior_zero"])
        self.assertEqual(right["absolute_section"], 0)
        self.assertEqual(right["absolute_winding"], 2)
        self.assertEqual(result["integrated_discrepancy"], F(11, 5))
        self.assertEqual(result["absolute_winding"], F(31, 10))

    def test_nested_counts(self):
        arc = [[0, 0], [4, 0], [4, 4], [0, 4], [-2, 4],
               [-2, 1], [0, 1], [2, 1], [2, 3], [0, 3]]
        result = check({"arc": arc})
        self.assertTrue(result["verified"])
        self.assertEqual(result["absolute_winding"], 26)
        self.assertEqual(result["absolute_section"], 26)
        bands = result["cells"][1]["bands_at_midpoint"]
        self.assertEqual([b["winding"] for b in bands], [1, 2, 1])

    def test_vertical_runs_and_opposite_nested_signs(self):
        arc = [[0, 0], [3, 0], [3, 3], [0, 3], [0, 2], [2, 2], [2, 1], [0, 1]]
        result = check({"arc": arc})
        self.assertTrue(result["verified"])
        self.assertEqual(result["absolute_winding"], 7)
        self.assertEqual(result["integrated_discrepancy"], 9)
        bands = result["cells"][0]["bands_at_midpoint"]
        self.assertEqual([b["winding"] for b in bands], [1, 0, 1])
        line = check({"arc": [[1, 0], [1, 2]]})
        self.assertTrue(line["verified"])
        self.assertEqual(line["cells"], [])
        self.assertEqual(line["absolute_section"], 0)

    def test_selected_subarc(self):
        result = check({"arc": [[0, 0], [3, 3], [0, 6], [-1, 7]],
                        "interval": ["1/3", "5/3"]})
        self.assertTrue(result["verified"])
        self.assertEqual(result["return_line"], 1)
        self.assertEqual(result["winding_integral"], 4)

    def test_horizontal_slices_of_y_monotone_arcs(self):
        # For strictly increasing y, a horizontal slice has unsigned length |x|.
        rng = random.Random(52)
        for _ in range(25):
            arc = [[0, 0]] + [[rng.randrange(-4, 5), j*j] for j in range(1, 10)] + [[0, 100]]
            result = check({"arc": arc})
            self.assertTrue(result["verified"])
            area = F(0)
            for (x, y), (u, v) in pairwise(arc):
                if x*u < 0:
                    area += F((v-y)*(x*x+u*u), 2*abs(u-x))
                else:
                    area += F((v-y)*(abs(x)+abs(u)), 2)
            self.assertEqual(result["absolute_section"], area)
            self.assertEqual(result["absolute_winding"], area)
            other = cancellation.check({"arc": arc})
            self.assertEqual(result["integrated_discrepancy"], other["integrated_discrepancy"])

    def test_invalid_data(self):
        for data in (None, {}, {"arc": []}, {"arc": [[0, 0], [1, 1]]},
                     {"arc": [[0, 0], [1, 1], [0, 0]]},
                     {"arc": [[0, 0], [2, 2], [2, 0], [0, 2]]},
                     {"arc": [[0, 0], [0, "1/0"]]},
                     dict(EXAMPLE, interval=[0, 1]), dict(EXAMPLE, interval=[1, 9])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_corrupted_count(self):
        with patch("sections.direct_winding", return_value=0):
            result = check(EXAMPLE)
        self.assertFalse(result["verified"])
        self.assertFalse(result["cells"][0]["checks"]["counts"])

    def test_cli(self):
        raw = '{"arc":[[0,0],[1.1,0],[1.1,1],[0,1]]}'
        for text, code in ((raw, 0), ('{"arc":[[0,0],[1,0]]}', 2), ("{", 2)):
            proc = subprocess.run([sys.executable, "-B", str(HERE / "sections.py"), "-"],
                                  input=text, text=True, capture_output=True)
            self.assertEqual(proc.returncode, code, proc.stderr)
            if code == 0:
                result = json.loads(proc.stdout)
                self.assertEqual(result["status"], "Proof draft")
                self.assertEqual(result["winding_integral"], "11/10")


if __name__ == "__main__":
    unittest.main()
