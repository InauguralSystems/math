"""Proof draft A17. Bound an entire winding tail at one polygonal center."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import dot, sub
from search import _number


def along(a, b, t):
    return tuple(x+t*(y-x) for x, y in zip(a, b))


def quadrant(x, y):
    """Zero-based counterclockwise quadrant with the starting ray included."""
    if not x and not y:
        raise ValueError("A direction cannot be zero")
    if x > 0 and y >= 0:
        return 0
    if x <= 0 and y > 0:
        return 1
    if x < 0 and y <= 0:
        return 2
    return 3


def pieces(vertices):
    """Split relative edges at axis hits, retaining one continuous lift."""
    previous = None
    for a, b in pairwise(vertices):
        cuts = {0, 1}
        for x, y in zip(a, b):
            if x*y < 0:
                cuts.add(F(x, x-y))
        for lo, hi in pairwise(sorted(cuts)):
            u, v = along(a, b, lo), along(a, b, hi)
            sector = quadrant(*along(u, v, F(1, 2)))
            if previous is not None:
                step = (sector-previous+2) % 4-2
                if abs(step) > 1:
                    raise ArithmeticError("Unexpected antipodal directions")
                sector = previous+step
            previous = sector
            delta = sub(v, u)
            t = min(1, max(0, F(-dot(u, delta), dot(delta, delta))))
            foot = along(u, v, t)
            axis = any(x == y == 0 for x, y in zip(u, v))
            yield dot(foot, foot), max(dot(u, u), dot(v, v)), (sector, sector if axis else sector+1)


def bounds(sectors):
    # Each active sector contains a reading, including contacts at its ends.
    lows, highs = zip(*sectors)
    return F(max(0, max(lows)-min(highs)), 4), F(max(highs)-min(lows), 4)


def check(data):
    path, scale, _ = _polygon(data, None)
    i = data.get("edge", 0)
    start = data.get("from_level", 1)
    t = _number(data.get("parameter", 0))
    if type(i) is not int or not 0 <= i < len(path)-1 or not 0 <= t <= 1:
        raise ValueError("Use an existing edge and a parameter in [0,1]")
    if type(start) is not int or start <= 0:
        raise ValueError("from_level must be a positive integer")
    p = along(path[i], path[i+1], t)
    rest = [q for q in path[i+1:]+path[1:i+1] if q != p]
    parts = list(pieces([sub(q, p) for q in [p]+rest+[p]]))
    diameter2 = max(dot(sub(a, b), sub(a, b)) for a, b in combinations(path[:-1], 2))
    radius2 = F(diameter2, 4**start)
    level = start
    rows = []
    sums = [F(0), F(0)]
    while True:
        active = [k for lo, hi, k in parts if hi >= radius2 and lo <= 4*radius2]
        lower, upper = bounds(active)
        last = all(lo > 4*radius2 if lo else hi >= radius2 for lo, hi, _ in parts)
        weight = radius2 * (F(4, 3) if last else 1) / scale**2
        for j, value in enumerate((lower, upper)):
            sums[j] += weight*value
        rows.append({"level": level, "turns": [lower, upper], "all_later": last})
        if last:
            break
        radius2 /= 4
        level += 1
    return {"test": "A17", "center": [x/scale for x in p], "from_level": start,
            "weighted_tail": sums, "shells": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
