"""Proof draft A83 / L106. Two-arc confinement and support probes."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import confined as c


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE/"examples/confined.json").read_text(encoding="utf-8"))
NOTCH = [[0,0],[8,1],[8,7],[5,3],[0,6]]
SLITS = [[0,0],[1,-1],[6,-1],[6,6],[-1,6],[-1,3.5],[4,4],[-1,2.5],[4,0],[-1,1]]


def case(report, name, i, j):
    return next(row for row in report["cases"] if row["observer"]==name and row["arcs"]==[i,j])


class ConfinedTests(unittest.TestCase):
    def test_adjacent_pockets(self):
        r = c.check(DATA)
        self.assertEqual([(a["start"],a["end"]) for a in r["arcs"]], [(0,2),(2,4)])
        t = case(r,"B-",0,1)
        self.assertEqual((t["first"],t["second"],t["common"]), ([0,1],[0],[0]))
        self.assertEqual(case(r,"B+",1,0)["common"],[1])
        self.assertEqual(case(r,"B-",1,0)["common"],[])
        self.assertTrue(t["size_possible"])
        self.assertEqual([a["allowed"] for a in t["probes"]],[False,True,False])
        self.assertTrue(t["probes"][1]["collapse"])
        self.assertTrue(r["two_bad_excluded"])

    def test_single_pocket(self):
        r = c.check(dict(xy=NOTCH))
        t = case(r,"B+",0,0)
        self.assertEqual(t["first"],[1,2])
        self.assertEqual(t["common"],[2])
        self.assertFalse(case(r,"B-",0,0)["common"])

    def test_support_solution(self):
        p = [tuple(map(F,v)) for v in SLITS+[SLITS[0]]]
        a,b = [dict(full=False,start=i,end=j) for i,j in c._pockets(p)]
        cells = c._cells(p)[True]
        t = c._probe(p,cells,b,a,(F(0),F(1)),0)
        self.assertEqual(t,dict(vertex=0,allowed=True,collapse=False,times=[8,6],R=(0,4)))
        self.assertFalse(c._probe(p,cells,a,b,(F(0),F(1)),0)["allowed"])
        self.assertFalse(c._bad(cells,p[0],p[8],p[6],(F(0),F(4))))

    def test_rank_one_hits(self):
        p = [(0,0),(1,0),(2,0),(2,2),(1,1),(0,1),(0,0)]
        factor = F(0),F(1)
        samples = list(c._hits(p,1,3,p[0],factor))
        self.assertGreaterEqual(len(samples),3)
        self.assertEqual([samples[0],samples[-1]],[(1,4),(2,3)])
        for s,t in samples:
            self.assertEqual(c._image(c._at(p,s),c._at(p,t),factor),p[0])
        self.assertFalse(list(c._hits(p,1,3,p[1],factor)))

    def test_sizes(self):
        self.assertFalse(c._large(F(171572875,10**9),1))
        self.assertTrue(c._large(F(171572876,10**9),1))
        self.assertTrue(c._size(1,1,2,True))
        self.assertFalse(c._size(1,1,3,True))
        self.assertFalse(c._size(1,1,6,False))
        self.assertTrue(c._size(1,1,5,False))

    def test_clock_scale_and_wrap(self):
        p = DATA["polygon"]
        a = c.check(DATA)
        b = c.check(dict(xy=[[F(x,3),F(y,3)] for x,y in [p[0]]+p[::-1]]))
        self.assertEqual(b["orientation"],"cw")
        self.assertEqual(a["cases"],b["cases"])
        self.assertEqual(a["diameter_squared"],9*b["diameter_squared"])
        t = c.check(dict(xy=p[1:]+p[:1]))
        self.assertTrue(any(v["end"]<v["start"] for v in t["arcs"]))
        self.assertEqual(sum(bool(r["common"]) for r in t["cases"]),4)

    def test_convex_and_invalid(self):
        self.assertEqual(c.check(dict(xy=[[0,0],[3,0],[0,3]]))["arcs"],[])
        for d in ({},dict(DATA,multiplier=[0,1]),dict(xy=[[0,0],[1,1],[1,0],[0,1]])):
            with self.subTest(data=d),self.assertRaises(ValueError):
                c.check(d)

    def test_cli(self):
        for data,code in ((json.dumps(DATA),0),("{}",2),("{",2)):
            p = subprocess.run([sys.executable,"-B",str(HERE/"confined.py"),"-"],
                               text=True,input=data,capture_output=True)
            self.assertEqual(p.returncode,code,p.stderr)
            if not code:
                self.assertEqual(json.loads(p.stdout)["status"],"Proof draft")


if __name__ == "__main__":
    unittest.main()
