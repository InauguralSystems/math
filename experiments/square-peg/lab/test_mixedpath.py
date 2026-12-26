"""Proof draft. Tests of the common diagonal intervals."""
import json
from pathlib import Path
import unittest

from mixedpath import check

DATA = json.loads((Path(__file__).parent/"examples/mixedpath.json").read_text())


class MixedPathTests(unittest.TestCase):
    def test_cut(self):
        r = check(DATA, True, True)
        self.assertEqual((r["catalog"]["larger"], r["selected_joins"]), (12, 1))
        self.assertEqual([r[k][0]["diagonal"] for k in ("interior", "exterior")], [-2, 2])
        self.assertEqual(len(r["intervals"]), 12)
        chosen, = [s for s in r["intervals"] if s["weight"]]
        self.assertEqual(chosen["ends"], (7, 19))
        self.assertEqual(chosen["sides"], (1, -1))
        self.assertEqual(chosen["defects"], (0, 0, 0, 0))
        self.assertEqual(chosen["pole"], (-1, 0))
        self.assertEqual(r["short_table"], [[1, 0], [0, 1]])
        self.assertEqual((chosen["gap"], chosen["mark"]), (0, 1))

    def test_continuations(self):
        r = check(DATA, details=True)
        routes = []
        for path in r["intervals"]:
            left, right = path["ends"]
            nodes = [n for n, h in r["terminals"].items() if h == left]
            for step in path["steps"]:
                pair = r["arcs"][abs(step)-1]
                x, y = pair if step > 0 else pair[::-1]
                self.assertEqual(nodes[-1], x)
                nodes.append(y)
                routes.append(abs(step))
            self.assertEqual(r["terminals"][nodes[-1]], right)
        self.assertEqual(sorted(routes), list(range(1, len(r["arcs"])+1)))

    def test_odd_catalogs(self):
        for length, total in ((10, 13), (70, 11)):
            r = check(dict(DATA, length=length), True)
            self.assertEqual(r["catalog"]["larger"], total)
            self.assertEqual(r["selected_joins"], 0)
            self.assertTrue(all(s["diagonal"] == 0 for k in ("interior", "exterior")
                                for s in r[k]))

    def test_third_contact_with_wrong_side(self):
        poly = [[442, 550], [442, 215], [619, 870], [271, 475], [332, 13], [324, 118]]
        r = check(dict(DATA, polygon=poly, length=83), True)
        self.assertEqual(r["catalog"]["larger"], 12)
        join, = [s for s in r["intervals"] if s["weight"]]
        self.assertEqual(join["ends"], (8, 22))

    def test_seam(self):
        poly = [[0, 0], [100, 0], [100, 75], [0, 75]]
        r = check(dict(DATA, polygon=poly, observer=[9, 7], length=5))
        self.assertFalse(r["regular"])
        self.assertNotIn("selected_joins", r)

    def test_clearance(self):
        for args in (dict(length=90), dict(observer=[0, 0]), dict(length=0)):
            with self.assertRaises(ValueError):
                check(dict(DATA, **args))


if __name__ == "__main__":
    unittest.main()
