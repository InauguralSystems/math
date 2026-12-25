"""Proof draft A42 (L65). Offset annulus checks and independent square controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from offsets import check, within

BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "offsets.json"


def sample():
    return json.loads(SAMPLE.read_text(encoding="utf8"), parse_float=F)


class OffsetTests(unittest.TestCase):
    def test_offsets_and_exact_witness(self):
        out = check(sample(), witness=True)
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["proof"], "Proof draft")
        self.assertEqual(out["offset_squared"], F(81, 100))
        self.assertEqual(out["tolerance_squared"], F(81, 40000))
        self.assertEqual(out["side_squared_lower_bound"], F(4, 9))
        self.assertEqual([r["floor_twelfths"] for r in out["levels"]], [18, 18])
        sq = out["witness"]
        self.assertEqual(sq["residual"], "0")
        self.assertTrue(sq["meets_bound"])
        a, b, c, d = (tuple(map(F, sq["vertices"][j])) for j in "ABCD")
        u, v = b[0]-a[0], b[1]-a[1]
        self.assertEqual((d[0]-a[0], d[1]-a[1]), (-v, u))
        self.assertEqual(c, (d[0]+u, d[1]+v))

    def test_reverse_and_angular_retracing(self):
        data = sample()
        for level in data["levels"]:
            path = level["path"]
            level["path"] = path+path[::-1]
        data["levels"].reverse()
        self.assertEqual(check(data), check(sample()))

    def test_oblique_irrational_offset(self):
        data = sample()
        q = data["levels"][1]
        q["center"] = [F(1, 4), F(9, 10)]
        q["path"] = [(x+F(1, 4), y) for x, y in q["path"]]
        out = check(data, witness=True)
        self.assertEqual(out["offset_squared"], F(349, 400))
        self.assertEqual(out["status"], "certified")
        self.assertTrue(out["witness"]["meets_bound"])

    def test_threshold_and_insufficient_angle(self):
        data = sample()
        data["levels"][0]["path"] = data["levels"][0]["path"][:24]
        out = check(data, witness=True)
        self.assertEqual(out["levels"][0]["floor_twelfths"], 17)
        self.assertEqual(out["status"], "certified")
        data["levels"][0]["path"].pop()
        out = check(data)
        self.assertEqual(out["levels"][0]["floor_twelfths"], 16)
        self.assertEqual(out["status"], "inconclusive")

    def test_sagitta_and_center_contact(self):
        data = sample()
        data["levels"][0]["path"] = [[1, 0], [0, 1]]
        first = check(data)["levels"][0]
        self.assertEqual(first["squared_range"], [F(1, 2), 1])
        self.assertFalse(first["annulus_ok"])
        data["levels"][0]["path"] = [[1, 0], [-1, 0]]
        self.assertIsNone(check(data)["levels"][0]["floor_twelfths"])

    def test_radial_tolerance_exact_equality(self):
        eps = F(1, 10**40)
        for sign in (-1, 1):
            radius = 1+sign*F(1, 20)
            self.assertTrue(within(radius**2, F(1), F(1)))
            self.assertFalse(within((radius+sign*eps)**2, F(1), F(1)))

    def test_geometric_limits(self):
        data = sample()
        q = data["levels"][1]
        q["radius"] = 2+F(1, 10**30)
        self.assertFalse(check(data)["ratio_ok"])
        q["radius"] = 2
        for h, ok in [(0, False), (1, True), (1+F(1, 10**30), False)]:
            q["center"] = [0, h]
            self.assertEqual(check(data)["offset_ok"], ok)

    def test_bad_inputs(self):
        for bad in (None, [], {}, {"levels": []}, {"levels": [{}, {}]}):
            with self.assertRaises(ValueError):
                check(bad)
        for key, value in [("radius", False), ("radius", 0), ("path", [[0, 1]]),
                           ("center", ["1/0", 1]), ("path", [[0, 0], [0, True]])]:
            data = sample()
            data["levels"][0][key] = value
            with self.assertRaises(ValueError):
                check(data)

    def test_cli(self):
        cmd = [sys.executable, "-B", str(BASE / "offsets.py")]
        out = subprocess.run(cmd+["--witness", str(SAMPLE)], text=True, capture_output=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertTrue(json.loads(out.stdout)["witness"]["meets_bound"])
        raw = sample()
        raw["levels"][0]["path"] = [[1, 0], [0, 1]]
        fail = subprocess.run(cmd+["-"], input=json.dumps(raw, default=str), text=True, capture_output=True)
        self.assertEqual(fail.returncode, 1)
        error = subprocess.run(cmd+["-"], input="{}", text=True, capture_output=True)
        self.assertEqual(error.returncode, 2)


if __name__ == "__main__":
    unittest.main()
