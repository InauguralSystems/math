"""Cross-check the archived observer and hull results using only the lab solver."""
import csv
from fractions import Fraction as F
import json
from pathlib import Path

from search import search


def coverage(square, point):
    # Edge half-planes in cyclic order, independent of the hull diagonal test.
    vertices = [tuple(map(F, square["vertices"][k])) for k in "XZYW"]
    x, y = point
    sides = [(b[0]-a[0])*(y-a[1]) - (b[1]-a[1])*(x-a[0])
             for a, b in zip(vertices, vertices[1:]+vertices[:1])]
    if not (min(sides) < 0 < max(sides)) and 0 in sides:
        raise ValueError("Probe on a square edge")
    inside = min(sides) > 0 or max(sides) < 0
    # Thales' theorem applied to diagonal XY.
    a, b = vertices[0], vertices[2]
    dot = (x-a[0])*(x-b[0]) + (y-a[1])*(y-b[1])
    if dot == 0:
        raise ValueError("Probe on a circumcircle")
    return inside, dot < 0


def table(path):
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    keyed = {(row["shape"], row["probe"]): row for row in rows}
    if len(rows) != len(keyed) or len(rows) != 500:
        raise ValueError(f"Expected 500 distinct rows in {path}")
    return keyed


def audit(root):
    curves = json.loads((root/"observer/curves.json").read_text())
    probes = table(root/"observer/observers.csv")
    hull = table(root/"hull/hull_audit.csv")
    if probes.keys() != hull.keys() or len(curves) != 20 or set(probes) != {
            (curve["id"], str(i)) for curve in curves for i in range(25)}:
        raise ValueError("Archive identifiers differ")
    total = cells = rejected = 0
    for curve in curves:
        name = curve["id"]
        found = search(curve)
        if not found["finite_list_complete"]:
            raise ValueError(f"Unexpected continuous family in {name}")
        squares = found["squares"]
        total += len(squares)
        cells += found["counts"]["combinations"]
        rejected += found["counts"]["interval_rejected"]
        for i in range(25):
            key = name, str(i)
            obs, record = probes[key], hull[key]
            xy = F(obs["x"]), F(obs["y"])
            signs = [coverage(s, xy) for s in squares]
            actual = (len(squares), sum(s[0] for s in signs), sum(s[1] for s in signs))
            expected = (int(obs["squares"]), int(record["filled"]), int(record["disk"]))
            if actual != expected or actual[2] != int(obs["cover"]):
                raise ValueError(f"{key} found {actual}, expected {expected}")
    return dict(polygons=len(curves), probes=len(probes), squares=total,
                combinations=cells, interval_rejected=rejected, linear_systems=cells-rejected)


if __name__ == "__main__":
    print(json.dumps(audit(Path(__file__).resolve().parent.parent), indent=2))
