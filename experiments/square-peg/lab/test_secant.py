"""Proof draft A75 / L98. Exact widths, strict excess and ordered probes."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import secant
import stagger
import tandem


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE/"examples"/"secant.json").read_text(encoding="utf-8"))


def peak(depth):
    return dict(DATA, polygon=DATA["polygon"][:3]+[
        ["302/5",-depth],[55,-3],[45,-3],["198/5",-depth]])


class SecantTests(unittest.TestCase):
    def test_local_height_checks_miss_both(self):
        r = secant.check(DATA,witness=True)
        self.assertTrue(r["both_excluded"])
        self.assertEqual(F(r["square"]["side_squared"]), F(210600,3481))
        band = ["1/2","1/2"]
        a = tandem.tandem(dict(DATA,cuts=[{"range":band}]))
        b = stagger.stagger(dict(DATA,ranges=[band]))
        for i,t in enumerate(r["tips"]):
            self.assertEqual(t["probes"][0]["earlier_failures"], [])
            self.assertIsNone(t["probes"][0]["match"])
            self.assertFalse(a["tips"][i]["excluded"])
            self.assertFalse(b["tips"][i]["excluded"])

    def test_strict_threshold(self):
        self.assertTrue(secant.check(peak(F(28,5)))["both_excluded"])
        r = secant.check(peak(F(561,100)))
        for tip in r["tips"]:
            pair = tip["probes"][0]["match"]
            self.assertEqual(pair["width"], F(13,100))
            self.assertEqual(pair["k"], F(13,500))
            self.assertEqual(pair["excess"], F(1,10000))
            self.assertEqual(pair["B"]["r"], F(263,500))
            self.assertEqual(pair["Z"]["r"], F(99,250))

    def test_negative_drop_and_partial_edge(self):
        d = dict(DATA, polygon=[[0,0],[2,1],[5,2],[8,1],[10,0],[8,-1],[5,-2],[2,-1]],
                 tips=[0,4], probes=["1/2","15/2"])
        a,b = secant.check(d)["tips"]
        self.assertTrue(a["excluded"])
        self.assertFalse(b["excluded"])
        for hit in b["probes"]:
            self.assertEqual(hit["match"]["k"], F(-3,50))
            self.assertEqual(hit["match"]["width"], F(13,100))

    def test_reversal_and_scaling(self):
        d = peak(F(7))
        p = d["polygon"]
        q = [[-F(y)*2+1,F(x)*2-3] for x,y in [p[0]]+p[:0:-1]]
        r = secant.check(dict(xy=q+[q[0]], tips=[5,0], probes=[6]))
        self.assertFalse(r["both_excluded"])
        for tip in r["tips"]:
            self.assertEqual(tip["probes"][0]["match"]["excess"], F(7,500))

    def test_singular_cube(self):
        r = secant._solve(lambda a,b,c,d:(a+b-1,b+a-1,c-d,c-d))
        self.assertEqual(r, (F(1,2),)*4)
        self.assertIsNone(secant._solve(lambda a,b,c,d:(a-1,a,b,c)))

    def test_time_on_reverse_edge_at_seam(self):
        arm = [(0,0,0),(7,1,2),(6,0,1)]
        self.assertEqual(secant._point_at(arm,F(15,2),8)[-1],(F(15,2),F(1,2),1))
        with self.assertRaises(ValueError):
            secant._point_at(arm,F(1),8)

    def test_invalid_inputs(self):
        for d in [None, {}, dict(DATA,tips=[1,1]), dict(DATA,tips=[0,3]),
                  *(dict(DATA,probes=p) for p in ([],[0],[2],[False],["1/0"],[-1]))]:
            with self.subTest(data=d), self.assertRaises(ValueError):
                secant.check(d)

    def test_cli(self):
        for raw, code in ((json.dumps(DATA), 0), ("{}", 2), ("{", 2)):
            r = subprocess.run([sys.executable, "-B", str(HERE/"secant.py"), "-"],
                               input=raw, text=True, capture_output=True)
            self.assertEqual(r.returncode, code, r.stderr)
            if code == 0:
                self.assertEqual(json.loads(r.stdout)["status"], "Proof draft")


if __name__ == "__main__":
    unittest.main()
