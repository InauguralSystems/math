"""Check the four-ray square condition for a polygon and a coordinate error tube."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from search import _number, expand_polygon


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def hull(points):
    def chain(ps):
        out = []
        for p in ps:
            while len(out) >= 2 and det(sub(out[-1], out[-2]), sub(p, out[-1])) <= 0:
                out.pop()
            out.append(p)
        return out
    ps = sorted(set(points))
    if len(ps) == 1:
        return ps*2
    return chain(ps)[:-1]+chain(reversed(ps))


def distance2(poly):
    if len(poly) >= 4 and all(det(a, b) >= 0 for a, b in pairwise(poly)):
        return 0
    result = min(x*x+y*y for x, y in poly)
    for a, b in pairwise(poly):
        x, y = sub(b, a)
        length = x*x+y*y
        if 0 < -x*a[0]-y*a[1] < length:
            result = min(result, det(a, b)**2/length)
    return result


def rotate(p, j):
    """Divide by i^(j//2) and also by 1+i for odd j."""
    x, y = p
    for _ in range((j//2) % 4):
        x, y = y, -x
    return ((x+y)/2, (y-x)/2) if j % 2 else (x, y)


def bounds(edges, lo, hi):
    """Range of positive x over intersections with lo*x <= y <= hi*x."""
    hits = []
    for (x, y), (u, v) in edges:
        if max(x, u) <= 0:
            continue
        if x > 0 and lo*x <= y <= hi*x:
            hits.append(x)
        for slope in (lo, hi):
            a, b = y-slope*x, v-slope*u
            if a*b < 0:
                w = (a*u-b*x)/(a-b)
                if w > 0:
                    hits.append(w)
    if not hits:
        raise ArithmeticError("A ray sector was missed despite nonzero winding")
    return min(hits), max(hits)


def check(data, depth=10, include_sectors=False):
    if not isinstance(data, dict) or not ("polygon" in data or "xy" in data):
        raise ValueError("Supply polygon or xy")
    if not isinstance(depth, int) or depth < 0:
        raise ValueError("Depth must be a nonnegative integer")
    raw = expand_polygon(data)["P"]
    origin = data.get("origin", [0, 0])
    if any(not isinstance(p, (list, tuple)) or len(p) != 2 for p in [origin]+raw):
        raise ValueError("Expected coordinate pairs")
    center = tuple(map(_number, origin))
    path = [sub(tuple(map(_number, p)), center) for p in raw]
    error = _number(data.get("error", 0))
    if error < 0:
        raise ValueError("Error must be nonnegative")
    pieces = [hull((x+dx, y+dy) for (x, y) in (a, b)
                   for dx, dy in product((-error, error), repeat=2))
              for a, b in pairwise(path)]
    minimum = min(map(distance2, pieces))
    result = {"status": "inconclusive", "error_per_coordinate": str(error),
              "min_squared_distance": str(minimum)}
    if not minimum:
        return dict(result, reason="tube meets observer")
    winding = sum(int(a[1] <= 0 < b[1] and det(a, b) > 0)
                  - int(b[1] <= 0 < a[1] and det(a, b) < 0) for a, b in pairwise(path))
    result["winding"] = winding
    if winding == 0:
        return dict(result, reason="zero winding")
    rotated = [list(edge for piece in pieces for edge in pairwise(rotate(p, j) for p in piece))
               for j in range(8)]
    stack = [(q, F(-1), F(1), 0) for q in range(4)]
    leaves = []
    while stack:
        q, lo, hi, level = stack.pop()
        a, b, c, d = [bounds(rotated[(2*q+j) % 8], lo, hi) for j in range(4)]
        row = {"quarter_turns": q, "slopes": [str(lo), str(hi)],
               "lower_a": str(a[0]), "upper_b": str(b[1]),
               "upper_c": str(c[1]), "lower_d": str(d[0])}
        if b[1] <= a[0]+d[0] or c[1] <= a[0]+2*d[0]:
            leaves.append(row)
        elif level == depth:
            return dict(result, reason="unresolved sector", sector=row)
        else:
            mid = (lo+hi)/2
            stack.extend([(q, mid, hi, level+1), (q, lo, mid, level+1)])
    if include_sectors:
        result["sectors"] = leaves
    return dict(result, status="certified", sector_count=len(leaves),
                side_squared_at_least=str(2*minimum))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon file or - for stdin")
    parser.add_argument("--depth", type=int, default=10)
    parser.add_argument("--sectors", action="store_true")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F), args.depth, args.sectors)
    except (ValueError, KeyError, OSError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return int(result["status"] == "inconclusive")


if __name__ == "__main__":
    sys.exit(main())
