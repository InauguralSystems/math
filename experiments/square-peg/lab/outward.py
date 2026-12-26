#!/usr/bin/env python3
"""Proof draft A100 / L123. Ordered outward hits of a strict directed side."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from math import floor
import sys

from balance import _route
from circuit import _cells
from components import _polygon
from endpoint import cross, dot, direct_winding, sub
from itinerary import _at, _closure, _corners
from observer import _inside
from supportarc import _hull, _lines


def _reduce(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == letter.swapcase():
            stack.pop()
        else:
            stack.append(letter)
    return "".join(stack)


def _ordered(word, pattern):
    """Signed subsequence count. Consecutive letters of pattern are different."""
    counts = [1]+[0]*len(pattern)
    for letter in word:
        for j in reversed(range(len(pattern))):
            if pattern[j] == letter.upper():
                counts[j+1] += counts[j]*(1 if letter.isupper() else -1)
    return counts[-1]


def _blocks(word):
    return "".join(x.upper() for i, x in enumerate(word)
                   if i == 0 or word[i-1].upper() != x.upper())


def _hits(path):
    """A path consists of rows (clock, normalized x, normalized y)."""
    prev = 0
    for j, (t, x, y) in enumerate(path[1:], 1):
        if y == 1:
            continue
        start, xx, yy = path[prev]
        if (yy-1)*(y-1) < 0:
            if prev+1 == j:
                r = F(1-yy, y-yy)
                at, abscissa = start+r*(t-start), xx+r*(x-xx)
            else:
                at, abscissa, _ = path[prev+1]
            if abscissa < 0 or abscissa > 1:
                right = abscissa > 1
                letter = "R" if right else "L"
                if (y > yy) != right:
                    letter = letter.lower()
                yield dict(letter=letter, at=at, x=abscissa)
        prev = j


def _arc(path):
    events = list(_hits(path))
    letters = "".join(e["letter"] for e in events)
    word = _reduce(letters)
    pattern = _blocks(word)
    turns = [word.count(a)-word.count(a.lower()) for a in "RL"]
    coords = [(x, y) for _, x, y in path]
    if turns != [direct_winding(coords, z) for z in ((1, 1), (0, 1))]:
        raise ArithmeticError("exponents and polygon winding disagree")
    degrees = {}
    witnesses = {}
    for p in sorted({"RL", "LR", pattern} - {""}):
        degree = _ordered(letters, p)
        if degree != _ordered(word, p):
            raise ArithmeticError("ordered count changed on reduction")
        degrees[p] = degree
        if degree:
            hits = iter(events)
            chosen = [next(e for e in hits if e["letter"].upper() == a) for a in p]
            xs = [path[0][1]]+[e["x"] for e in chosen]+[path[-1][1]]
            lengths = [(x-y)**2+int(i in (0, len(xs)-2))
                       for i, (x, y) in enumerate(pairwise(xs))]
            if min(lengths) <= 1:
                raise ArithmeticError("a subchord did not grow")
            witnesses[p] = dict(clocks=[e["at"] for e in chosen],
                                x=xs[1:-1], squared_ratios=lengths)
    return dict(events=events, word=word, turns=turns, degrees=degrees,
                witnesses=witnesses)


def _lifted(poly, s, btime, beta, c, d):
    """Test the nine direction lifts on beta at right-then-left crossings."""
    n = len(poly)-1
    a, b = _at(poly, s), _at(poly, btime)
    cells = _cells(poly)[True]

    def arc(i, j):
        return [_at(poly, i)]+[poly[k % n] for k in range(floor(i)+1, floor(j)+1) if k < j]+[_at(poly, j)]

    def connector(p, q):
        def index(z):
            return next(i for i, cell in enumerate(cells) if len(cell) > 2 and _closure(cell, z))
        return [p]+_route(cells, index(p), index(q))+[q]

    pairs = []
    for r, l in combinations(beta["events"], 2):
        if r["letter"].upper() != "R" or l["letter"].upper() != "L":
            continue
        t, u = r["at"], l["at"]
        y, z = _at(poly, t), _at(poly, u)
        ay, az = (direct_winding(arc(btime, k), a) for k in (t, u))
        by, bz = (-direct_winding(arc(k, s+n), b) for k in (t, u))
        yz = ay-direct_winding(arc(u, s+n), y)
        turns = [ay, az, by, bz, yz]
        turns.extend(yz+direct_winding(connector(z, w), y) for w in (c, d))
        turns.extend(yz+direct_winding(connector(y, w), z) for w in (c, d))
        sign = 1 if r["letter"].isupper() == l["letter"].isupper() else -1
        pairs.append(dict(clocks=[t, u], turns=turns, sign=sign))
    return dict(pairs=pairs, degree=sum(p["sign"] for p in pairs if not any(p["turns"])))



def check(data):
    poly, scale, orientation = _polygon(data, None)
    n = len(poly)-1
    pair = data.get("times")
    if not isinstance(pair, list) or len(pair) != 2 or any(isinstance(t, bool) for t in pair):
        raise ValueError("give the two side times")
    try:
        s, t = map(F, pair)
    except (TypeError, ValueError, ZeroDivisionError) as err:
        raise ValueError("invalid rational time") from err
    if orientation == "cw":
        poly.reverse()
        s, t = -s, -t
    s %= n
    end = s+(t-s) % n
    if s == end:
        raise ValueError("the side has coincident endpoints")
    a, b, c, d = _corners(poly, s, end-s)
    if not all(_inside(poly, z) for z in (c, d)):
        raise ValueError("the side must have both completed corners strictly inside")
    v = sub(b, a)
    norm = dot(v, v)

    def row(time):
        u = sub(_at(poly, time), a)
        return time, dot(v, u)/norm, cross(v, u)/norm

    def read(i, j):
        return _arc([row(i)]+[row(F(k)) for k in range(floor(i)+1, floor(j)+1) if k < j]+[row(j)])

    alpha, beta = read(s, end), read(end, s+n)
    U, V = alpha["word"], beta["word"]
    if _reduce(U+V) == "" or any(x+y != 1 for x, y in zip(alpha["turns"], beta["turns"])):
        raise ArithmeticError("incorrect full boundary winding")
    lines = list(_lines(_hull(poly)))

    def supported(z):
        return any(not (x*z[0]+y*z[1]+h) for x, y, h in lines)

    marks = [supported(a), supported(b)]
    if (marks[0] and _reduce(U+V) != "RL") or (marks[1] and _reduce(V+U) != "RL"):
        raise ArithmeticError("incorrect word at a support")
    j, k = alpha["turns"]
    total = alpha["degrees"]["RL"]+beta["degrees"]["RL"]
    if j == k and any(marks) and total != 1-j*(1-j):
        raise ArithmeticError("incorrect two-arc identity")
    lifts = _lifted(poly, s, end, beta, c, d)
    if not U and any(marks) and lifts["degree"] != 1:
        raise ArithmeticError("the ordinary lifted degree at a support must be one")
    return dict(status="Proof draft", test="A100", lemma="L123", orientation=orientation,
                period=n, normalized_clocks=[s, end], side_squared=norm/scale**2,
                supports=marks, alpha=alpha, beta=beta, RL_sum=total, lifts=lifts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon and two side times in JSON, or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as src:
                data = json.load(src, parse_float=F)
        print(json.dumps(check(data), default=str, indent=2))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
