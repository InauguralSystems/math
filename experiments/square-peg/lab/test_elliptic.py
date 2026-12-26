"""Proof draft A21 (L44). Exact face extrema and independent square witnesses."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from elliptic import check
from search import search


BASE = Path(__file__).resolve().parent
EXAMPLE = BASE / "examples" / "elliptic.json"


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf8"), parse_float=F)


def direct(data):
    a, b = data["lower"], data["upper"]
    return search({"Q": a, "T": b, "P1": b, "P2": a})["squares"]


class EllipticTests(unittest.TestCase):
    def verify_extrema(self, data, face):
        for value, record in zip(face["W_y"], face["extrema"], strict=True):
            points = []
            names = ("upper", "upper", "lower", "lower")
            for name, i, t in zip(names, record["segments"], record["parameters"], strict=True):
                self.assertTrue(0 <= t <= 1)
                p, q = data[name][i:i+2]
                points.append([(1-t)*F(a)+t*F(b) for a, b in zip(p, q)])
            a, b, c, d = (p[1] for p in points)
            self.assertEqual([2*(x-face["x"]) for x, y in points],
                             [b-c, d-a, a-d, c-b])
            self.assertEqual(4*value, a-b-c+d)

    def test_folded_example(self):
        data = sample()
        out = check(data)
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["half_gap"], [1, F(3, 2)])
        left, right = out["faces"]
        self.assertEqual(left["W_y"], [F(75, 1336), F(121, 1604)])
        self.assertEqual(right["W_y"], [F(-25, 401)]*2)
        self.assertEqual(left["counts"]["x_rejected"], 140)
        self.assertEqual(left["counts"]["linear_systems"], 4)
        self.assertEqual(left["counts"]["feasible"], 3)
        for face in out["faces"]:
            self.verify_extrema(data, face)

    def test_both_patterns_against_square_search(self):
        tilted = {"lower": [[0, -1], [20, -2]],
                  "upper": [[0, 1], [10, 4], [20, 1]], "centers": [5, 15]}
        valley = {"lower": [[0, -1], [20, -1]],
                  "upper": [[0, 3], [10, 1], [20, 3]], "centers": [5, 15]}
        for data, pattern, expected in [(sample(), "+-", F(1345, 136)),
                                        (tilted, "+-", F(14165, 1378)),
                                        (valley, "-+", 10)]:
            out = check(data)
            self.assertEqual(out["status"], "certified")
            self.assertEqual(out["pattern"], pattern)
            squares = direct(data)
            self.assertEqual(len(squares), 1)
            square = squares[0]
            self.assertEqual(square["residual"], "0")
            self.assertGreater(F(square["side_squared"]), 0)
            x = sum(F(square["vertices"][label][0]) for label in "XYZW")/4
            self.assertEqual(x, expected)
            self.assertTrue(data["centers"][0] < x < data["centers"][1])

    def test_all_solutions_must_have_the_right_sign(self):
        data = sample()
        data["upper"][3][1] = 1
        out = check(data)
        self.assertEqual(out["faces"][0]["W_y"], [F(-2, 69), F(75, 1336)])
        self.assertEqual(out["status"], "inconclusive")
        self.assertTrue(direct(data))

    def test_singular_slice_has_distinct_extrema(self):
        # At c=0 the slopes -4 and +1 produce a continuum of solutions.
        data = {"centers": [0, 10], "lower": [[-10, 0], [20, 0]],
                "upper": [[-10, 4], [-1, 4], ["-1/2", 2], [1, 1], [2, 2], [20, 2]]}
        face = check(data)["faces"][0]
        self.assertEqual(face["counts"]["singular"], 1)
        self.assertEqual(face["counts"]["vertices"], face["counts"]["feasible"]+1)
        self.assertEqual(face["W_y"], [F(-1, 2), F(-1, 4)])
        self.verify_extrema(data, face)

    def test_constant_segments_and_boundary_contacts(self):
        # Endpoint-only contacts must survive pruning. Four constant edges
        # together admit every point of the parameter cube.
        xs = [0, 4, 4, 6, 6, 20]
        data = {"lower": [[x, -1] for x in xs],
                "upper": [[x, 1] for x in xs], "centers": [5, 15]}
        out = check(data)
        self.assertEqual(out["status"], "inconclusive")
        face = out["faces"][0]
        self.assertEqual(face["counts"]["feasible"], 3**4)
        self.assertEqual(face["counts"]["vertices"], 4**4)
        self.assertEqual(face["W_y"], [0, 0])

    def test_vertical_segments_and_reversals(self):
        data = {"lower": [[0, -1], [20, -1]], "centers": [5, 15],
                "upper": [[0, 1], [6, 2], [6, 3], [10, 4], [20, 1]]}
        expected = check(data)
        self.assertEqual(expected["status"], "certified")
        for key in ("upper", "lower"):
            data[key].reverse()
            for i, face in enumerate(check(data)["faces"]):
                self.assertEqual(face["W_y"], expected["faces"][i]["W_y"])
                self.verify_extrema(data, face)

    def test_translation_and_scaling(self):
        data = sample()
        scale = F(17, 31)
        for name in ("lower", "upper"):
            data[name] = [[scale*F(x)+7, scale*F(y)-300] for x, y in data[name]]
        data["centers"] = [scale*x+7 for x in data["centers"]]
        out = check(data)
        self.assertEqual(out["status"], "certified")
        for old, face in zip(check(sample())["faces"], out["faces"]):
            self.assertEqual(face["W_y"], [scale*w for w in old["W_y"]])
            self.verify_extrema(data, face)

    def test_clearance_and_separation_strict(self):
        data = sample()
        for centers in (["3/2", 15], [5, "37/2"]):
            out = check(dict(data, centers=centers))
            self.assertEqual(out["status"], "inconclusive")
            self.assertFalse(out["faces"])
        self.assertEqual(check(dict(data, lower=[[0, 1], [20, 0]]))["status"], "inconclusive")

    def test_no_square_between_nonparallel_lines(self):
        data = {"upper": [[0, 1], [20, 3]], "lower": [[0, 0], [20, 0]], "centers": [5, 15]}
        self.assertEqual(check(data)["status"], "inconclusive")
        self.assertEqual(direct(data), [])

    def test_invalid(self):
        for data in (None, [], {}, dict(sample(), lower=[[0, 1]]),
                     dict(sample(), upper=[[0, 2], [5, "1/0"]]),
                     dict(sample(), centers=[3, 3]), dict(sample(), centers=[True, 7]),
                     dict(sample(), centers=[15, 5]), dict(sample(), centers=[5, 10, 15])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli_file_stdin_and_statuses(self):
        def run(source, content=None):
            return subprocess.run([sys.executable, "-B", str(BASE/"elliptic.py"), source],
                                  input=content, capture_output=True, text=True)

        self.assertEqual(run(str(EXAMPLE)).returncode, 0)
        raw = EXAMPLE.read_text(encoding="utf8")
        result = run("-", raw.replace("[0,-1]", "[3.499999999999999999999,-1]"))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["status"], "certified")
        self.assertEqual(run("-", raw.replace("[0,-1]", "[3.5,-1]")).returncode, 1)
        self.assertEqual(run("-", "{").returncode, 2)
        self.assertEqual(run("-", "null").returncode, 2)


if __name__ == "__main__":
    unittest.main()
