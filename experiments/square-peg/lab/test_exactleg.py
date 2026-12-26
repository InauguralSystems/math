"""Proof draft A125 / L148. Test the signed slices and exact extraction."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from exactleg import count, extract, _exit
from sharparc import _sq


EXAMPLES = json.loads((Path(__file__).parent/"examples"/"exactleg.json").read_text())
CUT, POLE, SWEEP = (EXAMPLES[k] for k in ("cut", "pole", "sweep"))


class ExactLegTests(unittest.TestCase):
    def test_cut(self):
        r = count(CUT, compare=True, details=True)
        self.assertTrue(r["comparison"])
        self.assertEqual((r["contacts"], r["catalog"]["larger"]), (16, 14))
        self.assertEqual(r["signed"], [dict(value=-1, degrees=[-1, 1, -1]),
                                       dict(value=0, degrees=[1, -1, 1])])
        self.assertEqual(r["predicted_parity"], 0)
        self.assertEqual(len(r["hits"]), 16)
        for s in r["catalog"]["squares"]:
            self.assertEqual(s["selected"], (sum(s["diagonal"])+s["laps"]) % 2)

    def test_size_and_reference(self):
        for length in ("1/5", "1", "8/5", "21/10"):
            r = count(dict(CUT, length=length), compare=True)
            self.assertTrue(r["comparison"] and r["larger_square_forced"])
        self.assertEqual(count(dict(CUT, observer=[7, 10]))["predicted_parity"], 0)
        self.assertFalse(count(dict(CUT, length="3/2"))["regular"])
        for data in [dict(CUT, observer=[2, 3]), dict(CUT, length="13/6")]:
            with self.assertRaises(ValueError):
                count(data)

    def test_alignment(self):
        for data, pole, u, p, x in [(POLE, True, (0, 80), (100, 100), (30, 86)),
                                    (SWEEP, False, (0, 60), (155, 155), (25, 85))]:
            r = extract(data)
            self.assertEqual((r["T"], r["pole_between"], r["U"], r["P"]), (-1, pole, u, p))
            self.assertEqual(r["endpoint"], x)
            a, q = r["corners"][0], r["middle"]["point"]
            self.assertEqual(max(_sq(a, q), _sq(x, q)), 20000)
            self.assertEqual(_sq(x, a), data["base_squared"])
            self.assertGreater(r["ratio_squared"], 2)
            t = extract(dict(data, base_squared=_sq(a, u)))
            self.assertEqual(t["endpoint"], u)

    def test_quadratic_endpoint(self):
        for b2 in (F(8100), F(99999999, 10000)):
            r = extract(dict(SWEEP, base_squared=b2))
            self.assertEqual(_sq(r["endpoint"], (0, 0)), b2)
            self.assertEqual(r["longer_leg_squared"], 20000)
            for a, b, c in r["middle"]["positive_roots"]:
                self.assertTrue(a > 0 and c < 0 and a+b+c >= 0)
        exit_data = _exit([(F(1), F(0)), (F(-5), F(0))], (F(0), F(0)), F(4))
        self.assertEqual(len(exit_data["positive_roots"]), 2)
        self.assertEqual(exit_data["point"], (-1, 0))

    def test_seam(self):
        p = SWEEP["polygon"]
        for k in (1, 2, 6, 7):
            data = dict(SWEEP, polygon=p[k:]+p[:k], start=-k, abc=[t-k for t in SWEEP["abc"]])
            self.assertEqual(extract(data), extract(SWEEP))

    def test_local_hypotheses(self):
        for change in (dict(axis=[-1, 0]), dict(abc=[1, 2, 3]), dict(base_squared=3599),
                       dict(base_squared=10000), dict(polygon=SWEEP["polygon"][::-1])):
            with self.assertRaises(ValueError):
                extract(dict(SWEEP, **change))


if __name__ == "__main__":
    unittest.main()
