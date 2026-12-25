"""Proof draft A16. Maximize circle visits over every center on a polygon."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import dot, sub
from search import _number


def sign(x):
    return (x > 0) - (x < 0)


def radical_sign(a, b, d):
    """Sign of a + b sqrt(d) over the rationals, d >= 0."""
    if not b or not d:
        return sign(a)
    if not a or sign(a) == sign(b):
        return sign(b)
    return sign(a)*sign(a*a-b*b*d)


def roots(poly):
    """Real roots of a nonzero polynomial, represented as a + b sqrt(d)."""
    c, b, a = poly
    if a:
        d = b*b-4*a*c
        if d >= 0:
            for s in ((-1, 1) if d else (0,)):
                yield F(-b, 2*a), F(s, 2*a), d
    elif b:
        yield F(-c, b), 0, 0


def at(poly, t, side=0):
    """Sign at t, or immediately to its left or right."""
    c, b, a = poly
    x, y, d = t
    value = radical_sign(c+x*(b+a*x)+a*y*y*d, y*(b+2*a*x), d)
    if value or not side:
        return value
    slope = radical_sign(b+2*a*x, 2*a*y, d)
    return side*slope if slope else sign(a)


def fields(path, origin, end, radius2):
    # p(t) = origin + t*velocity. Each row describes one target edge.
    velocity = sub(end, origin)
    for a, b in pairwise(path):
        edge, delta = sub(b, a), sub(origin, a)
        length2 = dot(edge, edge)
        vertex = (dot(delta, delta)-radius2, 2*dot(delta, velocity), dot(velocity, velocity))
        f, g = dot(delta, edge), dot(velocity, edge)
        minimum = tuple(length2*x-y for x, y in zip(vertex, (f*f, 2*f*g, g*g)))
        yield vertex, (f, g, 0), (f-length2, g, 0), minimum


def visits(rows, t, side):
    signs = [tuple(at(poly, t, side) for poly in row) for row in rows]
    total = sum(row[0] == 0 for row in signs)
    for (start, left, right, minimum), following in pairwise(signs + signs[:1]):
        end = following[0]
        if left > 0 and right < 0:
            if minimum == 0:
                total += 1
            elif minimum < 0:
                total += (start > 0) + (end > 0)
        else:
            total += start*end < 0
    return total


def samples(rows):
    # Every open cell is represented just to the right of its left endpoint.
    yield (0, 0, 0), 0
    yield (0, 0, 0), 1
    yield (1, 0, 0), 0
    for row in rows:
        for poly in row:
            for x, y, d in roots(poly):
                if radical_sign(x, y, d) > 0 and radical_sign(x-1, y, d) < 0:
                    yield (x, y, d), 0
                    yield (x, y, d), 1


def check(data):
    path, scale, _ = _polygon(data, None)
    if ("radius_squared" in data) == ("dyadic" in data):
        raise ValueError("Supply either radius_squared or a positive dyadic index")
    if "dyadic" in data:
        k = data["dyadic"]
        if type(k) is not int or k < 1:
            raise ValueError("dyadic must be a positive integer")
        diam2 = max(dot(sub(a, b), sub(a, b)) for a, b in combinations(path[:-1], 2))
        radius2 = F(diam2, 4**k)
    else:
        radius2 = _number(data["radius_squared"])*scale**2
        if radius2 <= 0:
            raise ValueError("radius_squared must be positive")
    best = -1
    for i, (a, b) in enumerate(pairwise(path)):
        rows = list(fields(path, a, b, radius2))
        for t, side in samples(rows):
            n = visits(rows, t, side)
            if n > best:
                best = n
                where = {"edge": i, "parameter": [str(x) for x in t],
                         "side": "right" if side else "at"}
    return {"test": "A16", "radius_squared": str(radius2/scale**2),
            "max_visits": best, "witness": where}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
