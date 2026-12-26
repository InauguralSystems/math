"""Proof draft A71 / L94. Exact side-degree and diagonal controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import balance
import observer


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE/"examples"/"balance.json").read_text(encoding="utf-8"))
TRI = [[0,0],[3,0],[0,3]]
WELL = [[0,0],[5,0],[5,8],[4,8],[4,1],[1,1],[1,8],[0,8]]
PAIR = [[4,7],[3,4],[1,2],[3,3],[7,4]]


def signature(result):
    return [sorted((a["degree"],a["k"]) for a in part["components"])
            for part in (result["diagonal"], *result["sides"])]


class BalanceTests(unittest.TestCase):
    def test_dual_disagreement(self):
        r = balance.check(DATA)
        self.assertTrue(r["adjusted"])
        self.assertTrue(r["certified"])
        self.assertFalse(r["dual_agreement"])
        self.assertEqual([x["cycle"] for x in r["sides"]], [[0,1], []])
        self.assertIn("opposite side tests disagree",r["reasons"])
        self.assertEqual(r["sector_vertices"], [0,1,2,4])
        self.assertEqual(r["matrix"], [0])

    def test_conditional_obstruction(self):
        r = balance.check(dict(xy=TRI))
        self.assertFalse(r["certified"])
        self.assertFalse(r["compatible"])
        self.assertFalse(r["matrix_required"])
        self.assertIsNone(r["matrix"])
        self.assertEqual([len(s["cycle"]) for s in r["sides"]], [4,4])
        self.assertEqual([(e["row"],e["column"]) for e in r["edges"]], [(0,2),(2,0)])

    def test_nonzero_integer_assignment(self):
        r = balance.check(dict(polygon=PAIR))
        self.assertFalse(r["certified"])
        self.assertTrue(r["compatible"])
        self.assertEqual(r["matrix"], [-1,1])
        self.assertEqual([(e["row"],e["column"]) for e in r["edges"]], [(0,1),(1,0)])

    def test_asymmetric_edges(self):
        r = balance.check(dict(polygon=WELL))
        self.assertTrue(r["matrix_required"])
        self.assertTrue(r["compatible"])
        edges = {(a["row"],a["column"]):a["b_Q"] for a in r["edges"]}
        self.assertEqual(edges[1,4],-1)
        self.assertNotIn((4,1), edges)
        self.assertEqual(edges[0,1],edges[1,0])
        self.assertTrue(all(a["b_U"] == 0 for a in r["edges"]))

    def test_projected_edge_pair_on_vertical_seam(self):
        p = [[0,0],[1,1],[1,-3],[2,-3],[3,-3],[3,1],[4,0],[5,0],[5,5],[-1,5],[-1,0]]
        poly,_,_ = balance._polygon(dict(polygon=p),None)
        cells = balance._cells(poly)[True]
        samples = [(c,t) for c in cells for d in cells
                   if (t := balance._strict_sample(poly,0,5,c,d)) is not None]
        self.assertEqual(len(samples),2)
        self.assertTrue(all(len(c)==2 and c[0][0]==2 for c,t in samples))
        self.assertIn((F(1,4),F(11,2)),[t for _,t in samples])

    def test_same_degrees_new_observer_and_reversed_clock(self):
        data = dict(polygon=WELL)
        r = balance.check(data)
        s = balance.check(dict(xy=[WELL[0]]+WELL[::-1],observer=["9/2","1/3"]))
        self.assertEqual(s["orientation"],"cw")
        self.assertFalse(s["adjusted"])
        self.assertNotEqual(r["observer"],s["observer"])
        self.assertEqual(signature(r),signature(s))
        self.assertEqual(r["edges"],s["edges"])
        self.assertEqual(r["diagonal"]["cycle"],observer.check(data)["cycle"])

    def test_affine_lattice(self):
        self.assertIsNone(balance._integer_solution(2,[([1,1],1),([1,-1],0)]))
        self.assertEqual(balance._integer_solution(2,[([-6,9],3),([1,1],2)]), [1,1])
        self.assertEqual(balance._integer_solution(0,[([],0)]),[])
        self.assertIsNone(balance._integer_solution(0,[([],1)]))

    def test_angular_levels_matter(self):
        rows = [dict(degree=d,k=i//2) for i,d in enumerate((1,-1,1,-1))]
        edges = [dict(row=i,column=(i+1)%4) for i in range(4)]
        self.assertIsNone(balance._matrix(rows,edges))
        self.assertEqual(balance._matrix([dict(r,k=0) for r in rows],edges), [1,-1,1,-1])

    def test_input(self):
        for data in ({},dict(xy=TRI,polygon=TRI),dict(polygon=[[0,0],[2,2],[2,0],[0,2]]),
                     dict(DATA,observer=[5,3]),dict(DATA,observer=[5,4]),
                     dict(DATA,observer=[True,1]),dict(DATA,observer=["1/0",0])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                balance.check(data)

    def test_cli(self):
        for raw,code in ((json.dumps(DATA),0),("{",2),("{}",2)):
            p = subprocess.run([sys.executable,"-B",str(HERE/"balance.py"),"-"],
                               input=raw,text=True,capture_output=True)
            self.assertEqual(p.returncode,code,p.stderr)
            if not code:
                self.assertEqual(json.loads(p.stdout)["status"],"Proof draft")


if __name__ == "__main__":
    unittest.main()
