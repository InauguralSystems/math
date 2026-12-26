"""Proof draft A86 / L109. Exact assignment degree and closure checks."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import three


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE/"examples/three.json").read_text(encoding="utf-8"))
TRIANGLE = [[0,0],[6,0],[2,4]]


class ThreeTests(unittest.TestCase):
    def test_concave_polygon_and_vertex_hit(self):
        t, = three.check(DATA)["triples"]
        self.assertTrue(t["strict"])
        self.assertEqual(t["distinct_witnesses"],3)
        self.assertEqual(t["side_squared_bound"],1)
        self.assertEqual([r["doubled"] for r in t["assignments"]],[[0,3],[3,6],[6,0]])
        self.assertEqual([r["degree"] for r in t["assignments"]],[-1]*3)
        middle = t["assignments"][1]
        self.assertEqual((middle["positive"],middle["negative"]),(2,3))
        self.assertEqual(middle["times"][0],4)
        self.assertEqual(middle["side_squared"],F(85,4))

    def test_analytic_triangle(self):
        t, = three.check(dict(xy=TRIANGLE))["triples"]
        for row,base2 in zip(t["assignments"],(36,32,20)):
            self.assertEqual(row["degree"],-1)
            self.assertEqual(row["side_squared"],F(base2*24**2,(base2+24)**2))
            self.assertGreaterEqual(row["side_squared"],t["side_squared_bound"])
        self.assertEqual(t["side_squared_bound"],F(72,29))

    def test_right_triangle_two_assignments_coincide(self):
        t, = three.check(dict(xy=[[0,0],[1,0],[0,1]]))["triples"]
        self.assertFalse(t["strict"])
        self.assertEqual(t["distinct_witnesses"],2)
        rows = t["assignments"]
        self.assertEqual([r["degree"] for r in rows],[None,-1,None])
        self.assertEqual([r["open_witness"] for r in rows],[False,True,False])
        self.assertEqual(set(rows[0]["points"]),set(rows[2]["points"]))

    def test_right_sectors_without_boundary_zeros(self):
        p = [[0,0],[6,-1],[12,0],[9,6],[5,10],[1,6]]
        t, = three.check(dict(xy=p))["triples"]
        self.assertFalse(t["strict"])
        self.assertEqual([r["degree"] for r in t["assignments"]],[-1]*3)
        self.assertEqual(t["distinct_witnesses"],3)

    def test_many_eligible_triples_and_families(self):
        r = three.check(dict(polygon=[[0,0],[2,0],[2,2],[0,2]]))
        self.assertEqual(len(r["triples"]),4)
        for t in r["triples"]:
            self.assertFalse(t["strict"])
            self.assertTrue(any(a["varying_cells"] for a in t["assignments"]))

    def test_scale_and_clock(self):
        p = DATA["polygon"]
        reverse = [[F(x,7),F(y,7)] for x,y in [p[0]]+p[::-1]]
        t, = three.check(DATA)["triples"]
        r = three.check(dict(xy=reverse,marks=[0,3,6]))
        self.assertEqual(r["orientation"],"cw")
        a, = r["triples"]
        self.assertEqual(a["marks"],t["marks"])
        self.assertEqual(49*a["side_squared_bound"],t["side_squared_bound"])
        for x,y in zip(a["assignments"],t["assignments"]):
            self.assertEqual(x["degree"],y["degree"])
            self.assertEqual(49*x["side_squared"],y["side_squared"])
            self.assertEqual(x["times"],y["times"])

    def test_failed_aperture(self):
        self.assertFalse(three.check(dict(DATA,marks=[0,1,2]))["applicable"])
        self.assertFalse(three.check(dict(xy=[[0,0],[6,0],[1,1]]))["applicable"])

    def test_invalid(self):
        for d in ({},dict(DATA,marks=[0,1]),dict(DATA,marks=[1,1,3]),
                  dict(DATA,marks=[True,2,4]),dict(DATA,marks=[0,2,9]),
                  dict(xy=[[0,0],[2,2],[2,0],[0,2]])):
            with self.subTest(data=d), self.assertRaises(ValueError):
                three.check(d)

    def test_cli(self):
        for raw,code in ((json.dumps(DATA),0),("{}",2),("{",2)):
            p = subprocess.run([sys.executable,"-B",str(HERE/"three.py"),"-"],
                               input=raw,text=True,capture_output=True)
            self.assertEqual(p.returncode,code,p.stderr)
            if not code:
                self.assertEqual(json.loads(p.stdout)["status"],"Proof draft")


if __name__ == "__main__":
    unittest.main()
