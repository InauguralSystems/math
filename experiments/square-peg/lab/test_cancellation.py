"""Proof draft A27. Compare the envelope and block sums to exhaustive scans."""
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import random
import subprocess
import sys
import unittest

import slices
from cancellation import check, envelope


SAMPLE = Path(__file__).resolve().parent/"examples"/"cancellation.json"


def data():
    return json.loads(SAMPLE.read_text())


def exhaustive(lines, w):
    cuts = {F(0), w}
    for (m, b), (a, c) in combinations(lines, 2):
        if m != a and 0 < (x := F(c-b, m-a)) < w:
            cuts.add(x)
    return sum((r-l)*max(m*(l+r)/2+b for m, b in lines) for l, r in pairwise(sorted(cuts)))


def brute(hits, width):
    # Enumerate runs of gaps on each side separately.
    lines = [(0, 0)]
    for sign in (-1, 1):
        gaps = []
        for a, b in pairwise(hits):
            if a[1] == sign:
                slope = b[3]-a[3]
                gaps.append((slope, b[2]-a[2]-slope*width/2))
        for i, j in combinations(range(len(gaps)+1), 2):
            m, b = map(sum, zip(*gaps[i:j]))
            lines.extend([(m, b), (-m, -b)])
    return exhaustive(lines, width)


class CancellationTests(unittest.TestCase):
    def test_control(self):
        r = check(data())
        self.assertTrue(r["verified"])
        self.assertEqual(r["integrated_discrepancy"], F(35, 16))
        self.assertEqual(r["integrated_variation"], F(867, 128))
        self.assertEqual(r["path_integral"], F(-49, 64))

    def test_affine_envelope(self):
        self.assertEqual(envelope([(-1,1),(1,0),(1,-2),(0,0)], F(1)), (F(3,4),2))
        rng = random.Random(50)
        for _ in range(100):
            lines = [(rng.randrange(-9,10), rng.randrange(-10,10)) for _ in range(8)]
            w = F(rng.randint(1,20), 7)
            self.assertEqual(envelope(lines, w)[0], exhaustive(lines, w))

    def test_direct_gap_enumeration(self):
        rng = random.Random(27)
        split = False
        for _ in range(25):
            d = {"arc": [[rng.randrange(6), j*j] for j in range(1,9)]}
            r = check(d)
            self.assertTrue(r["verified"])
            self.assertEqual(r["integrated_variation"], slices.check(d)["integrated_variation"])
            for row, (l, h, visits) in zip(r["cells"], slices.cells(slices.read_arc(d)), strict=True):
                self.assertEqual(brute(visits, h-l), row["signed_bound"])
                split |= row["pieces"] > 1
        self.assertTrue(split)

    def test_symmetries(self):
        d = data()
        d["arc"] = [[-2*F(x), 3*F(y)-5] for x, y in reversed(d["arc"])]
        self.assertEqual(check(d)["integrated_discrepancy"], 6*F(35,16))

    def test_single_edge_and_partial_return(self):
        self.assertEqual(check({"arc": [[1,0],[1,5]]})["bound"], 0)
        self.assertEqual(check({"arc": [[3,0],[1,4]]})["integrated_discrepancy"], 0)
        d = {"arc": [[0,0],[3,3],[0,6]], "interval": ["1/3","5/3"]}
        self.assertEqual(check(d)["integrated_discrepancy"], 4)

    def test_cli(self):
        for raw, code in [(SAMPLE.read_text(), 0), ('{"arc":[[0,0],[1,1],[0,0]]}', 2)]:
            p = subprocess.run([sys.executable, "-B", str(SAMPLE.parent.parent/"cancellation.py"),
                                "-"], text=True, input=raw, capture_output=True)
            self.assertEqual(p.returncode, code, p.stderr)
            if code == 0:
                self.assertEqual(json.loads(p.stdout)["status"], "Proof draft")


if __name__ == "__main__":
    unittest.main()
