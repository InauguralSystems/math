"""A43 / L66. Proof draft. Exact tests of restricted transitions and area differences."""
from fractions import Fraction as F
from itertools import permutations
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from anchored import check
from crosscuts import shoelace
from endpoint import direct_winding
from variation import restrict


BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "anchored.json"
BOX = {"polygon": [[0, 0], [4, 0], [4, 4], [0, 4]],
       "anchors": ["1/4", 1, 2, "11/4"], "roots": [[3, "13/4"], ["7/2", "15/4"]],
       "axis": [1, 0]}


def sample():
    return json.loads(SAMPLE.read_text(encoding="utf8"), parse_float=F)


class AnchoredTests(unittest.TestCase):
    def test_spiral_and_selection(self):
        out = check(sample())
        self.assertTrue(out["verified"])
        self.assertTrue(all(out["checks"].values()))
        self.assertEqual(out["status"], "Proof draft")
        self.assertEqual(out["hull_area"], 154448)
        self.assertEqual(out["removed_area"], 12)
        self.assertEqual(out["area"], 154436)
        self.assertEqual(out["separation"], 312680)
        self.assertEqual(out["scores"], [0, 431346, 406370, 93690])
        self.assertEqual([item["time"] for item in out["selected"]], [18, 34])
        self.assertEqual(out["signed_lower_bound"], 97498)
        self.assertEqual(out["area_difference_ranges"], [[507276, 507284], [504064, 510456]])
        self.assertEqual(out["area_magnitude_bound"], 252032)
        for anchor in out["selected"]:
            for r in anchor["roots"]:
                forced = min(r["interior_cost"], r["exterior_cost"])
                self.assertGreaterEqual(forced, r["signed_lower_bound"])
                self.assertGreaterEqual(r["signed_lower_bound"], out["signed_lower_bound"])
                self.assertEqual(forced**2, out["span_squared"]*r["distance_lower_bound_squared"])

    def test_all_ordered_triples(self):
        out = check(sample())
        p = out["interior_sums"]
        for i, j, k in permutations(range(8), 3):
            self.assertEqual(p[i][j]+p[j][k], p[i][k])
        for i in range(4):
            self.assertEqual(p[i][4], p[i][5])
            self.assertEqual(p[i][6], p[i][7])

    def test_root_continuum_by_shoelace(self):
        data = sample()
        out = check(data)
        poly = data["polygon"]
        ring = [tuple(map(F, z)) for z in poly+poly+poly[:1]]
        first, second = [s["time"] for s in out["selected"]]
        for i, r in enumerate(out["selected"][0]["roots"]):
            lo, hi = r["interval"]
            probes = {t for t, _ in restrict(ring, [lo, hi])}
            probes.update(lo+(hi-lo)*F(j, 17) for j in range(1, 17))
            values = []
            for t in probes:
                a = shoelace([z for _, z in restrict(ring, [first, t])])
                b = shoelace([z for _, z in restrict(ring, [second, t])])
                self.assertGreaterEqual(max(abs(a), abs(b)), out["area_magnitude_bound"])
                values.append(a-b)
            self.assertEqual(out["area_difference_ranges"][i], [min(values), max(values)])

    def test_clipping_removes_entire_gap(self):
        # H = [1,4] x [0,4]. Its only gap contributes the upper two units.
        plain = check(BOX)
        self.assertEqual(plain["area"], 12)
        self.assertEqual(plain["interior_sums"][0][1], 6)
        self.assertFalse(plain["verified"])
        for hole in ([[2, 1], [3, 1], [3, 3], [2, 3]],
                     [[0, 1], [2, 1], [2, 3], [0, 3]]):
            out = check(dict(BOX, hole=hole), details=True)
            self.assertEqual(out["area"], 10)
            self.assertEqual(out["removed_area"], 2)
            self.assertEqual(out["interior_sums"][0][1], 4)
            split = [c for c in out["cells"] if len(c["sections"]) == 2]
            self.assertTrue(split)
            self.assertTrue(all(not c["gates"] for c in split))

    def test_gap_sides_by_independent_winding(self):
        data = sample()
        out = check(data, details=True)
        middle = next(cell for cell in out["cells"] if cell["interval"][0] < 1 < cell["interval"][1])
        sides = set()
        for g in middle["gates"]:
            q = sum(middle["interval"])/2, sum(g["heights"])/2
            sides.add(g["side"])
            self.assertEqual(bool(direct_winding(data["polygon"], q)), g["side"] == "interior")
        self.assertEqual(sides, {"interior", "exterior"})

    def test_wrapped_anchors_and_reversal(self):
        data = sample()
        p = data["polygon"]
        n = len(p)
        out = check(data)
        k = 24
        shifted = dict(data, polygon=p[k:]+p[:k], anchors=[u-k+n for u in data["anchors"]],
                       roots=[[(a-k) % n, (a-k) % n+b-a] for a, b in data["roots"]])
        rotated = check(shifted)
        self.assertTrue(rotated["verified"])
        self.assertEqual(rotated["interior_sums"], out["interior_sums"])
        reverse = dict(data, polygon=p[:1]+p[:0:-1]+p[:1],
                       anchors=[n-u for u in reversed(data["anchors"])],
                       roots=[[n-b, n-a] for a, b in data["roots"]])
        rev = check(reverse)
        self.assertTrue(rev["verified"])
        self.assertEqual(rev["scores"], out["scores"][::-1])
        self.assertEqual(rev["signed_lower_bound"], out["signed_lower_bound"])
        self.assertEqual(rev["area_magnitude_bound"], out["area_magnitude_bound"])

    def test_oblique_axis_and_automatic_width(self):
        data = sample()
        a = check(dict(data, axis=[3, 4]))
        b = check(dict(data, axis=["3/5", "4/5"]))
        self.assertTrue(a["verified"] and b["verified"])
        for key in ("area", "span_squared", "removed_area", "interior_sums", "selected"):
            self.assertEqual(a[key], b[key])
        del data["axis"]
        c = check(data)
        self.assertTrue(c["verified"])
        self.assertLessEqual(c["span_squared"], a["span_squared"])
        self.assertEqual(c["area"], a["area"])

    def test_inputs(self):
        for data in (None, {}, dict(BOX, anchors=[0, 1, 2]),
                     dict(BOX, anchors=[0, 1, 2, 4]), dict(BOX, anchors=[0, 1, 1, 2]),
                     dict(BOX, anchors=[0, "1/4", "1/2", "3/4"]),
                     dict(BOX, roots=[[3, 3.2]]), dict(BOX, roots=[[3, 3.2], [3.1, 3.3]]),
                     dict(BOX, roots=[[2.6, 3.2], [3.4, 3.7]]),
                     dict(BOX, axis=[0, 0]), dict(BOX, axis=[1, True]),
                     dict(BOX, hole=[[2, 1], [3, 1], [2, -1]]),
                     dict(BOX, hole=[[0, 0], [0, 2], [0, 1]]),
                     dict(BOX, polygon=[[0, 0], [1, 1], [0, 1], [1, 0]])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_root_inside_hull_requires_hole(self):
        data = sample()
        del data["hole"]
        with self.assertRaisesRegex(ValueError, "root meets"):
            check(data)

    def test_tampered_overlap_fails(self):
        with patch("anchored._overlap_area", return_value=F(0)):
            out = check(sample())
        self.assertFalse(out["verified"])
        self.assertFalse(out["checks"]["area"])

    def test_cli(self):
        def run(source, raw=None):
            return subprocess.run([sys.executable, "-B", str(BASE/"anchored.py"), source, "--details"],
                                  input=raw, text=True, capture_output=True)
        good = run(str(SAMPLE))
        self.assertEqual(good.returncode, 0)
        self.assertIn("cells", json.loads(good.stdout))
        self.assertEqual(run("-", json.dumps(BOX)).returncode, 1)
        self.assertEqual(run("-", "{").returncode, 2)
        self.assertEqual(run("-", "null").returncode, 2)


if __name__ == "__main__":
    unittest.main()
