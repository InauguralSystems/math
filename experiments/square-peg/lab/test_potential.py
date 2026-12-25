"""Proof draft A98 / L121. Exact tests for the A80 potential comparison."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

import formal
import potential


HERE = Path(__file__).resolve().parent
FILE = HERE / "examples" / "potential.json"
EXAMPLE = json.loads(FILE.read_text(encoding="utf-8"))
REPAIR = {"diagonal": "M", "side-": "L", "side+": "T"}


class PotentialTests(unittest.TestCase):
    def test_original_cycles_and_missing_label(self):
        d = potential.check(EXAMPLE)
        control = formal.check({"twist": -1})
        self.assertTrue(d["A80_original_passes"])
        initial = d["initial"]
        self.assertTrue(initial["valid_lists"])
        self.assertFalse(initial["passes"])
        for name, cycle in initial["cycles"].items():
            expected = [dict(label=r["label"], sign=r["sign"],
                             angular=(r["sheet"], *r["endpoint_defects"]))
                        for r in control["projections"][name]["reduced"]]
            self.assertEqual(cycle["reduced"], expected)
        m, = initial["missing"]
        self.assertEqual((m["row"], m["BVX"], m["list"]), ("M", "QPU", "diagonal-"))
        self.assertEqual((m["degrees"], m["required"]), ((1, -1, 0), (1, -1, 0)))
        self.assertFalse(m["uses_localization"])

    def test_all_requirements(self):
        d = potential.check({"twist": -1})
        expected = {("M", "QPU"): ("diagonal-", (1, -1, 0), False),
                    ("L", "PUQ"): ("side-", (1, 0, 1), True),
                    ("L", "QUP"): ("side-", (1, 0, 1), False),
                    ("T", "UQP"): ("side+", (1, 0, 0), True)}
        self.assertEqual({(r["row"], r["BVX"]):
                          (r["list"], r["required"], r["uses_localization"])
                          for r in d["requirements"]}, expected)
        for r in d["requirements"]:
            h, a, c = r["required"]
            self.assertEqual(h, int(r["list"].endswith("+"))+c-a)
            self.assertEqual(r["defects"], (c, a) if r["transpose"] else (a, c))

    def test_nearest_and_transposition(self):
        old = potential.check(EXAMPLE)["search"]
        self.assertEqual((old["tried"], old["valid_lists"]), (147, 84))
        self.assertEqual(old["passes"]["by_diagonal"], {"K": 0, "M": 36, "KM": 0})
        self.assertEqual(old["passes"]["nearest"], REPAIR)
        self.assertEqual(old["passes"]["changes"], 2)
        fresh = potential.check(dict(EXAMPLE, split=REPAIR))
        self.assertTrue(fresh["initial"]["passes"])
        self.assertEqual(fresh["search"]["passes"]["changes"], 0)
        cycles = fresh["initial"]["cycles"]
        for sign, label, entry in [("+", (0, 0, -1), -1), ("-", (1, -1, 0), 1)]:
            self.assertEqual({r["label"]: (r["angular"], r["sign"])
                              for r in cycles["diagonal"+sign]["reduced"]},
                             {"M": (label, entry), "bar_M": (label, -entry)})

    def test_extra_split_leaves_repeated_edge(self):
        d = potential.check(dict(EXAMPLE, split=dict(REPAIR, diagonal="KM")))
        self.assertFalse(d["initial"]["valid_lists"])
        self.assertFalse(d["initial"]["passes"])
        self.assertFalse(d["initial"]["missing"])
        events = d["initial"]["cycles"]["diagonal-"]["reduced"]
        self.assertEqual([e["label"] for e in events].count("T"), 2)

    def test_all_matching_orders_and_seams(self):
        letters = formal.check({"twist": -1})["letters"]
        counts = []
        for order in formal._matching_orders(letters):
            word = [e["token"] for e in order]
            d = potential.check(dict(twist=-1, word=word))
            self.assertTrue(d["A80_original_passes"])
            self.assertFalse(d["initial"]["passes"])
            self.assertEqual(d["search"]["passes"]["by_diagonal"]["K"], 0)
            counts.append(d["search"]["passes"]["count"])
        self.assertEqual(sorted(counts), [30, 35, 36, 60, 70, 72, 84, 84])
        summary = potential.check(EXAMPLE)["search"]
        for i in range(12):
            word = formal.WORD[i:]+formal.WORD[:i]
            self.assertEqual(potential.check(dict(twist=-1, word=word))["search"], summary)

    def test_broken_links_and_twists(self):
        word = formal.WORD.copy()
        word[0], word[1] = word[1], word[0]
        d = potential.check(dict(twist=-1, word=word))
        self.assertTrue(d["broken_links"])
        self.assertIsNone(d["search"]["passes"]["nearest"])
        for k in [-10**80, -3, 0, 5, 10**80]:
            d = potential.check(dict(twist=k))
            self.assertEqual(d["search"]["valid_lists"], 0)
            for r in d["requirements"]:
                if r["row"] == "L":
                    self.assertEqual(r["required"], (1, -1-k, -k))

    def test_input_validation(self):
        for value in [None, [], {}, dict(twist=True), dict(twist=1.0), dict(twist="1"),
                      dict(EXAMPLE, word=["Kx"]*12), dict(EXAMPLE, extra=5),
                      dict(EXAMPLE, lemma="L103"), dict(EXAMPLE, status="proved"),
                      dict(EXAMPLE, split={}), dict(EXAMPLE, split=None),
                      dict(EXAMPLE, split=dict(REPAIR, diagonal="L")),
                      dict(EXAMPLE, split=dict(REPAIR, diagonal="MM")),
                      dict(EXAMPLE, split=dict(REPAIR, **{"side-": "T"}))]:
            with self.subTest(data=value), self.assertRaises(ValueError):
                potential.check(value)

    def test_cli(self):
        def run(path, raw=""):
            return subprocess.run([sys.executable, "-B", str(HERE / "potential.py"), path],
                                  input=raw, text=True, capture_output=True)

        demo = run(str(FILE))
        self.assertEqual(demo.returncode, 0, demo.stderr)
        self.assertEqual(json.loads(demo.stdout), json.loads(run("-", '{"twist":-1}').stdout))
        self.assertEqual(run("-", '{"twist":0}').returncode, 1)
        self.assertEqual(run("-", '{"twist":false}').returncode, 2)
        self.assertEqual(run("-", "{").returncode, 2)


if __name__ == "__main__":
    unittest.main()
