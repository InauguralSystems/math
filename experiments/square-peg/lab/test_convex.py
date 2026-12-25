"""Proof draft A32 (L55). Exact clamp and face checks on polygonal crossings."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import elliptic
from convex import check
from search import search


BASE = Path(__file__).resolve().parent
EXAMPLE = BASE / "examples" / "convex.json"


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf8"), parse_float=F)


def direct(data):
    a, b = data["lower"], data["upper"]
    return search({"Q": a, "T": b, "P1": b, "P2": a})["squares"]


def artificial_square():
    return {"upper": [[0, 3], [1, 1], [6, 7]], "lower": [[0, -1], [6, -1]],
            "centers": ["1/2", "11/2"]}


class ConvexTests(unittest.TestCase):
    def verify(self, data, result):
        # Reconstruct all reported witnesses independently of the row solver.
        def verify_record(c, w, record):
            points, clamps = [], []
            paths = ("upper", "upper", "lower", "lower")
            D = result["extension"]
            for i, name in enumerate(paths):
                path = [(F(x), F(y)) for x, y in data[name]]
                if path[0][0] > path[-1][0]:
                    path.reverse()
                j, t = record["segments"][i], record["parameters"][i]
                self.assertTrue(0 <= t <= 1)
                if j in (0, len(path)):
                    clamps.append(i)
                x, y = path[0]
                u, v = path[-1]
                extended = [(x-D, y), *path, (u+D, v)]
                p, q = extended[j:j+2]
                points.append([(1-t)*a+t*b for a, b in zip(p, q)])
            a, b, d, e = [y for x, y in points]
            self.assertEqual([2*(x-c) for x, y in points], [b-d, e-a, a-e, d-b])
            self.assertEqual(a-b-d+e, 4*w)
            if "clamped_slots" in record:
                self.assertTrue(clamps)
                self.assertEqual(clamps, record["clamped_slots"])

        for face in result["faces"]:
            for w, record in zip(face["W_y"], face["extrema"], strict=True):
                verify_record(face["x"], w, record)
        violation = result["clamps"]["violation"]
        if violation is not None:
            lo, hi = result["centers"]
            self.assertTrue(lo <= violation["x"] <= hi)
            verify_record(violation["x"], 0, violation)

    def test_rectangle(self):
        data = sample()
        self.assertEqual(elliptic.check(data)["status"], "inconclusive")
        out = check(data)
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["pattern"], "+-")
        self.assertEqual(out["extension"], 1)
        left, right = out["faces"]
        self.assertEqual(left["W_y"], [F(1, 4), F(1, 2)])
        self.assertEqual(right["W_y"], [F(-1, 2), F(-1, 4)])
        self.assertGreater(left["counts"]["singular"], 0)
        self.assertGreater(out["clamps"]["systems"], 0)
        self.assertIsNone(out["clamps"]["violation"])
        self.verify(data, out)
        square = direct(data)[0]
        self.assertEqual(square["residual"], "0")
        self.assertEqual(F(square["side_squared"]), 4)
        c = sum(F(square["vertices"][i][0]) for i in "XYZW")/4
        self.assertTrue(F(1, 2) < c < F(4095, 2))

    def test_reverse_signs_no_clamps_possible(self):
        data = {"lower": [[0, -1], [20, -1]], "upper": [[0, 3], [10, 1], [20, 3]],
                "centers": [5, 15]}
        out = check(data)
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["pattern"], "-+")
        self.assertEqual(out["clamps"]["systems"], 0)
        self.assertEqual([f["W_y"] for f in out["faces"]],
                         [[F(-15, 101)]*2, [F(15, 101)]*2])
        self.verify(data, out)
        square = direct(data)[0]
        self.assertEqual(square["residual"], "0")
        self.assertEqual(sum(F(square["vertices"][i][0]) for i in "XYZW")/4, 10)

    def test_opposite_signs_alone_are_insufficient(self):
        data = artificial_square()
        out = check(data)
        self.assertEqual(out["status"], "inconclusive")
        self.assertEqual(out["pattern"], "-+")
        self.assertEqual([f["W_y"] for f in out["faces"]],
                         [[F(-1, 20)]*2, [F(27, 20)]*2])
        violation = out["clamps"]["violation"]
        self.assertEqual(violation["x"], F(2, 3))
        self.assertEqual(violation["clamped_slots"], [1, 3])
        self.verify(data, out)
        self.assertEqual(direct(data), [])

    def test_singular_center_interpolation(self):
        # The artificial left edges give squares with center from 0 to 1.
        # Neither extreme center belongs to the test interval.
        data = {"upper": [[0, 1], [20, 1]], "lower": [[0, -1], [20, -1]],
                "centers": ["1/4", "3/4"]}
        out = check(data)
        self.assertEqual(out["status"], "inconclusive")
        self.assertGreater(out["clamps"]["singular"], 0)
        v = out["clamps"]["violation"]
        self.assertEqual(v["x"], F(1, 4))
        self.assertTrue(all(0 < t < 1 for t in v["parameters"]))
        self.verify(data, out)

    def test_endpoint_contact_included(self):
        data = {"upper": [[0, 1], [20, 1]], "lower": [[0, -1], [20, -1]],
                "centers": [1, 10]}
        out = check(data)
        self.assertEqual(out["clamps"]["violation"]["x"], 1)
        self.verify(data, out)

    def test_translations_rescaling_and_reversal(self):
        for data in (sample(), artificial_square()):
            old = check(data)
            scale = F(17, 23)
            for name in ("lower", "upper"):
                data[name] = [[scale*F(x)+7, scale*F(y)+10] for x, y in data[name]]
            data["centers"] = [scale*F(x)+7 for x in data["centers"]]
            data["axis"] = 10
            out = check(data)
            self.assertEqual(out["status"], old["status"])
            self.assertEqual(out["extension"], scale*old["extension"])
            for base, face in zip(old["faces"], out["faces"], strict=True):
                self.assertEqual(face["W_y"], [scale*w for w in base["W_y"]])
            for name in ("upper", "lower"):
                data[name].reverse()
                self.assertEqual(check(data), out)
                self.verify(data, out)

    def test_wedge_is_inconclusive(self):
        data = {"upper": [[0, 1], [20, 3]], "lower": [[0, -1], [20, -1]], "centers": [5, 15]}
        out = check(data)
        self.assertEqual(out["status"], "inconclusive")
        self.assertIsNone(out["pattern"])
        self.assertIsNone(out["clamps"]["violation"])
        self.assertEqual(direct(data), [])

    def test_separation_and_straddling(self):
        for change in ({"upper": [[0, 0], [2048, 0]]},
                       {"upper": [[0, 1], [2, 0], [2048, 1]]},
                       {"lower": [[0, -1], [2048, 1]]},
                       {"centers": [0, 1]}, {"centers": [1, 2048]}):
            out = check(dict(sample(), **change))
            self.assertEqual(out["status"], "inconclusive")
            self.assertEqual(out["faces"], [])
            self.assertIsNone(out["clamps"])

    def test_invalid_input(self):
        for data in (None, [], {}, dict(sample(), upper=[[1, 1]]),
                     dict(sample(), lower=[[0, 0], [2, "1/0"]]),
                     dict(sample(), centers=[1, 1]), dict(sample(), centers=[2, 1]),
                     dict(sample(), centers=[False, 2]), dict(sample(), axis=True)):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli_file_and_stdin(self):
        def run(source, raw=None):
            return subprocess.run([sys.executable, "-B", str(BASE/"convex.py"), source],
                                  input=raw, capture_output=True, text=True)

        self.assertEqual(run(str(EXAMPLE)).returncode, 0)
        raw = EXAMPLE.read_text(encoding="utf8").replace('"1/2"', '0.50000000000000000001')
        out = run("-", raw)
        self.assertEqual(out.returncode, 0)
        self.assertEqual(json.loads(out.stdout)["centers"][0],
                         "50000000000000000001/100000000000000000000")
        self.assertEqual(run("-", json.dumps(artificial_square())).returncode, 1)
        self.assertEqual(run("-", "{").returncode, 2)
        self.assertEqual(run("-", "null").returncode, 2)


if __name__ == "__main__":
    unittest.main()
