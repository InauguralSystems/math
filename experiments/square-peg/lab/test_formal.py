"""Exact tests for the A80 / L103 formal control, Proof draft."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

import formal


ROOT = Path(__file__).resolve().parent
EXAMPLE = ROOT / "examples" / "formal.json"


class FormalTests(unittest.TestCase):
    def test_rooted_signs(self):
        result = formal.check({"twist": -1})
        self.assertEqual(result["A60"], [["UPQ", 0, -1, 1], ["UQP", -2, 1, 1]])
        # Direct substitution in A62 (1), independent of deletion slots.
        self.assertEqual(result["A62"], [[[1,-1,0], [-1,0,0], [0,1,0]],
                                         [[-1,0,-1], [0,0,1], [1,0,0]]])
        self.assertEqual((result["W"], result["y_G"]), (-1, -1))
        rows = result["rows"]
        self.assertEqual({r: tuple(row["counts"][i] for i in "xzy")
                          for r, row in rows.items()},
                         dict(K=(1,-1,0), M=(-1,1,0), L=(-1,0,1),
                              J=(0,0,0), T=(0,1,-1)))
        for r, slots in [("M", [1,0]), ("L", [2,1]), ("J", [0,3]), ("T", [3,2])]:
            terms = rows[r]["insertions"]
            self.assertEqual([t["rooted"] for t in terms], ["BDAC", "DACB"])
            self.assertEqual([t["slot"] for t in terms], slots)
            self.assertEqual([t["charge"] for t in terms], [(-1)**(3-i) for i in slots])
        self.assertEqual([t["arc"] for t in rows["K"]["insertions"]], ["y"]*4)
        self.assertEqual([t["triple"] for t in rows["J"]["insertions"]], ["DAC"]*2)

    def test_lap_shifts_and_defects(self):
        for k in [-10**100, -1, 0, 4, 10**100]:
            rows = formal.check({"twist": k})["rows"]
            self.assertEqual(rows["K"]["labels"], (0,)*6)
            self.assertEqual(rows["M"]["labels"], (0,0,-1,k,0,1))
            self.assertEqual(rows["L"]["labels"], (0,0,k,0,1,1))
            self.assertEqual(rows["T"]["labels"], (0,k,0,0,0,0))
            self.assertEqual(rows["J"]["labels"], (k,-1,0,0,0,0))
            self.assertEqual(rows["M"]["z"], (0,0,k+1,1))
            self.assertEqual(rows["L"]["x"], rows["M"]["z"])
            self.assertEqual(rows["L"]["z"], (-k-1,-k,-k,-k))
            self.assertEqual(rows["T"]["x"], (k,0,0,0))

    def test_every_cut_by_jumps(self):
        for k in [-10**100, -4, -1, 0, 2, 10**100]:
            d = formal.check({"twist": k})
            self.assertEqual(d["cut_jumps"], [
                {"defects": (0,)*4, "maximum": -1, "value": 1},
                {"defects": (0,)*4, "maximum": 0, "value": -1}])
            self.assertEqual({s["defects"]: (s["x"],s["z"]) for s in d["sides"]},
                             {(0,)*4: (0,0), (0,0,k+1,1): (-1,1)})
            self.assertEqual(d["common_degrees_vanish"], k != 0)

    def test_quadrants_and_windings(self):
        d = formal.check({"twist": -1})
        self.assertTrue(d["formal_control"])
        self.assertEqual(d["broken_links"], [])
        states = [letter["after"] for letter in d["letters"]]
        self.assertEqual([s[0] for s in states], "++ +- -- -+ ++ +- -- -+ ++ -+ -- +-".split())
        self.assertEqual([s[1] for s in states], [(0,0), (0,-1), (0,-1), (0,0),
                                                  (1,0), (1,-1), (0,-1)] + [(0,0)]*5)
        ccw = ["++","-+","--","+-"].index
        steps = [(ccw(after[0])-ccw(before[0])) % 4
                 for before, after in zip(states, states[1:]+states[:1])]
        self.assertTrue(set(steps) <= {1,3})
        self.assertEqual(sum(1 if s == 1 else -1 for s in steps), 4*d["W"])

    def test_observer_sheets(self):
        cycles = formal.check({"twist": -1})["projections"]
        for name, label, entry, expected in [
                ("diagonal+", "K", 1, (1,0,0)),
                ("diagonal-", "K", -1, (0,0,0)),
                ("side-", "L", -1, (1,0,1)),
                ("side+", "T", 1, (1,0,0))]:
            cycle = cycles[name]
            self.assertTrue(cycle["valid"])
            self.assertEqual({x["label"]: x["sign"] for x in cycle["reduced"]},
                             {label: entry, "bar_"+label: -entry})
            for x in cycle["reduced"]:
                self.assertEqual((x["sheet"],)+x["endpoint_defects"], expected)
            for h, e, f in cycle["sheets"].values():
                self.assertIn(h, (0,1))
                self.assertEqual(h, int(name.endswith("+"))+f-e)

    def test_seams_and_bad_orders(self):
        for i in range(len(formal.WORD)):
            word = formal.WORD[i:] + formal.WORD[:i]
            d = formal.check({"twist": -1, "word": word})
            self.assertTrue(d["formal_control"])
            self.assertEqual(d["matching_order_count"], 8)
        word = formal.WORD.copy()
        word[0], word[1] = word[1], word[0]
        d = formal.check({"twist": -1, "word": word})
        self.assertFalse(d["formal_control"])
        self.assertIn(["-Kz", "Mx"], d["broken_links"])
        self.assertEqual(d["matching_order_count"], 8)

    def test_matching_order_enumeration(self):
        for k in [-10, -2, -1, 0, 1, 10]:
            d = formal.check({"twist": k})
            self.assertEqual(d["matching_order_count"], {-1:8, 0:2}.get(k, 0))
            self.assertEqual(d["formal_control"], k == -1)
            for order in formal._matching_orders(d["letters"]):
                w = [letter["token"] for letter in order]
                result = formal.check({"twist": k, "word": w})
                self.assertFalse(result["broken_links"])
                self.assertEqual(result["formal_control"], k == -1)

    def test_validation(self):
        for bad in [None, [], {}, {"twist": True}, {"twist": 1.0}, {"twist": "-1"},
                    {"twist": 1, "word": ["Kx"]*12}, {"twist": 0, "word": [1]},
                    {"twist": 0, "word": None}, {"twist": -1, "extra": 0},
                    {"twist": -1, "status": "Proved"}, {"twist": -1, "lemma": "L0"}]:
            with self.assertRaises(ValueError):
                formal.check(bad)

    def test_cli(self):
        def run(source, text=""):
            return subprocess.run([sys.executable, "-B", str(ROOT / "formal.py"), source],
                                  text=True, input=text, capture_output=True, check=False)
        ok = run(str(EXAMPLE))
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertEqual(json.loads(ok.stdout), json.loads(run("-", '{"twist": -1}').stdout))
        no = run("-", '{"twist": 0}')
        self.assertEqual(no.returncode, 1, no.stderr)
        self.assertFalse(json.loads(no.stdout)["formal_control"])
        self.assertEqual(run("-", '{"twist": true}').returncode, 2)
        self.assertEqual(run("-", '{').returncode, 2)


if __name__ == "__main__":
    unittest.main()
