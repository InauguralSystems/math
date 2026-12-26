"""Narrow slab checks, Proof draft A73 / L96."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from stagger import stagger
from tandem import tandem


HERE = Path(__file__).resolve().parent


def example():
    return json.loads((HERE/"examples"/"stagger.json").read_text(encoding="utf-8"))


def contains(spans, t):
    return any((F(s["left"]) < t or (F(s["left"]) == t and s["left_closed"]))
               and (F(s["right"]) > t or (F(s["right"]) == t and s["right_closed"]))
               for s in spans)


def prefix(arm, r):
    points = [(F(0), F(0))]
    for x, y in arm[1:]:
        if x >= r:
            a, b = points[-1]
            points.append((r, b+(r-a)*(y-b)/(x-a)))
            return points
        points.append((F(x), F(y)))
    raise AssertionError("no first hit")


def direct(response, record, r):
    """Independent test at one level via all critical edge fractions."""
    upper, lower = prefix(response, r), prefix(record, r)
    u, v = upper[-1][1], lower[-1][1]
    if max(y for x, y in lower) > v:
        return False
    lo, hi = r-u-v, r-u
    for (a, b), (x, y) in zip(upper, upper[1:]):
        ts = {F(0), F(1)}
        if x != a:
            ts.update((t-a)/(x-a) for t in (lo, hi))
        if b != y:
            ts.add((u-b)/(y-b))
        times = sorted(t for t in ts if 0 <= t <= 1)
        mid = [(t+s)/2 for t, s in zip(times, times[1:])]
        if any(lo <= a+t*(x-a) < hi and b+t*(y-b) >= u for t in times+mid):
            return False
    return True


class StaggerTests(unittest.TestCase):
    def test_example(self):
        data = example()
        report = stagger(data, witness=True)
        self.assertTrue(report["both_excluded"])
        self.assertGreater(F(report["square"]["side_squared"]), 0)
        for tip in report["tips"]:
            row, = tip["ranges"]
            self.assertFalse(row["upper_record"])
            self.assertEqual(row["lower_record"], [dict(left="6/25", right="13/50",
                                                         left_closed=True, right_closed=True)])
            self.assertEqual(row["sample"]["level"], "1/4")
            self.assertEqual(row["sample"]["slab_left"], "81/400")
            self.assertEqual(row["sample"]["slab_right_excluded"], "6/25")
        data["cuts"] = [{"range": data["ranges"][0], "lambda": k, "mu": k}
                        for k in (0, 1)]
        self.assertFalse(any(row["excluded"] for row in tandem(data)["tips"]))

    def test_whole_band(self):
        data = example()
        data["ranges"] = [[".01", ".99"]]
        row = stagger(data)["tips"][0]["ranges"][0]
        self.assertEqual(row["lower_record"][-1],
                         dict(left="69/311", right="13/40", left_closed=False, right_closed=True))
        poly = data["polygon"]
        upper = poly[:10]
        lower = [(x, -y) for x, y in [poly[0]]+poly[:8:-1]]
        for key, response, record in (("upper_record", lower, upper),
                                      ("lower_record", upper, lower)):
            spans = row[key]
            ts = {F(i, 400) for i in range(4, 397)}
            for interval in spans:
                ts.update((F(interval["left"]), F(interval["right"])))
            ts = sorted(ts)
            for t in ts+[(a+b)/2 for a, b in zip(ts, ts[1:])]:
                self.assertEqual(contains(spans, t), direct(response, record, 400*t), (key, t))

    def test_vertical_edges_and_endpoint_conventions(self):
        for x, low, high, failure in ((40, 6, 3, False), ("39.999999", 6, 3, True),
                                      (45, 3, 6, True), ("44.999999", 3, 6, False)):
            data = dict(tips=[0, 4], ranges=[["1/2", "1/2"]],
                        polygon=[[0, 0], [x, low], [x, high], [50, 5], [100, 0], [50, -5]])
            out = stagger(data)["tips"][0]["ranges"][0]
            self.assertEqual(bool(out["lower_record"]), failure, x)

    def test_weak_record_at_a_single_level(self):
        data = dict(tips=[0, 2], ranges=[["0.49", "0.51"]],
                    polygon=[[0, 0], [70, 7], [100, 0], [60, -2], [50, -5],
                             [40, -2], [25, -5]])
        row = stagger(data)["tips"][0]["ranges"][0]
        self.assertEqual(row["lower_record"], [dict(left="1/2", right="1/2",
                                                        left_closed=True, right_closed=True)])

    def test_inconclusive(self):
        data = example()
        data["ranges"] = [["1/2", "1/2"]]
        report = stagger(data, witness=True)
        self.assertFalse(report["both_excluded"])
        self.assertNotIn("square", report)

    def test_rotated_and_reversed(self):
        d = example()
        points = [[str(F(3*x-4*y, 7)), str(F(4*x+3*y, 7))] for x, y in d["polygon"]]
        d["xy"] = [points[0]]+points[:0:-1]+[points[0]]
        del d["polygon"]
        first = stagger(d)
        self.assertTrue(first["both_excluded"])
        self.assertEqual(first["polygon_orientation"], "ccw")
        d["tips"].reverse()
        second = stagger(d)
        self.assertTrue(second["both_excluded"])
        self.assertEqual(first["tips"][0]["ranges"][0]["lower_record"],
                         second["tips"][1]["ranges"][0]["upper_record"])

    def test_validation(self):
        for change in ({"ranges": []}, {"ranges": [[0, 1]]}, {"ranges": [["1/2"]]},
                       {"ranges": [[True, "1/2"]]}, {"ranges": [["1/2", "1/3"]]},
                       {"tips": [0, 0]}, {"tips": [-1, 1]}, {"tips": [0, 1]}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                stagger({**example(), **change})

    def test_stdin(self):
        run = subprocess.run([sys.executable, str(HERE/"stagger.py"), "-"],
                             input=json.dumps(example()), text=True,
                             capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), stagger(example()))


if __name__ == "__main__":
    unittest.main()
