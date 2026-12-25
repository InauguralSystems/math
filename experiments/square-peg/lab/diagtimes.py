#!/usr/bin/env python3
"""Proof draft A99 / L122. Simultaneous diagonal limits in six observer cycles."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, pairwise
import json
from math import lcm
import sys

from balance import _mean
from charged import _images, _regular, _roots, _sample
from circuit import _cells
from components import _polygon
from itinerary import _closure
from observer import _cycle


MULTIPLIERS = [(F(1, 2), F(-1, 2)), (0, -1), (0, 1)]


def _vertices(poly, cells, group):
    """A feasible open product approaches (v,v) iff its three factors allow v."""
    n = len(poly)-1

    def ends(i):
        if i < n:
            return {i}
        return {i-n, (i+1) % n}

    return sorted({v for i, j, k in group for v in ends(i) & ends(j)
                   if _closure(cells[k], poly[v])})


def _charges(poly, cells, multiplier):
    a, b = multiplier
    den = lcm(a.denominator, b.denominator)
    ar, bi = int(a*den), int(b*den)
    poly = [(x*den, y*den) for x, y in poly]
    cells = [tuple((x*den, y*den) for x, y in c) for c in cells]

    def image(u, v):
        x, y = v[0]-u[0], v[1]-u[1]
        return u[0]+(ar*x-bi*y)//den, u[1]+(bi*x+ar*y)//den

    def exact(u, v):
        x, y = v[0]-u[0], v[1]-u[1]
        return u[0]+a*x-b*y, u[1]+b*x+a*y

    ids, groups = _images(poly, cells, image)
    z, h = _regular(poly, cells, _mean(next(c for c in cells if len(c) > 2)), image)
    roots = list(_roots(poly, exact, ids, z, h))
    totals = Counter()
    for r in roots:
        totals[r["component"]] += r["sign"]
    labels = {}
    for j, d in totals.items():
        if d:
            row = _sample(poly, cells, groups[j], exact)
            labels[j] = dict(component=j, degree=d, k=row["k"], a=row["a"], c=row["c"],
                             vertices=_vertices(poly, cells, groups[j]))
    cycle = _cycle(roots)
    if sorted(cycle) != sorted(labels):
        raise ArithmeticError("cycle and charged roots disagree")
    yield dict(multiplier=[a, b], cycle=[labels[j] for j in cycle])
    swapped = [dict(r, times=r["times"][::-1]) for r in roots]
    order = _cycle(swapped)
    if sorted(order) != sorted(labels):
        raise ArithmeticError("transposed cycle mismatch")
    yield dict(multiplier=[1-a, -b], cycle=[
        dict(labels[j], degree=-labels[j]["degree"], k=1-labels[j]["k"],
             a=labels[j]["c"], c=labels[j]["a"]) for j in order])


def _balance(cycle):
    totals = Counter()
    for cur, nxt in pairwise(cycle+cycle[:1]):
        if abs(cur["degree"]) != 1 or cur["degree"] != -nxt["degree"]:
            return False
        key = "a" if cur["degree"] == 1 else "c"
        if cur[key] != nxt[key]:
            return False
        totals[cur["a"], cur["c"]] += cur["degree"]
    return not any(totals.values())


def _blocks(cycle, u, v):
    """After a cyclic rotation, give the first block to u, the rest to v."""
    size = len(cycle)
    if not size:
        return [0, 0]
    for j in range(size):
        rows = cycle[j:]+cycle[:j]
        m = next((k for k, r in enumerate(rows) if u not in r["vertices"]), size)
        if all(v in r["vertices"] for r in rows[m:]):
            return [j, m]
    return None


def check(data):
    poly, _, orientation = _polygon(data, None)
    n = len(poly)-1
    if orientation == "cw":
        poly.reverse()
    cells = _cells(poly)[True]
    scale = lcm(*(x.denominator for c in cells for p in c for x in p))
    poly = [(x*scale, y*scale) for x, y in poly]
    cells = [tuple((int(x*scale), int(y*scale)) for x, y in c) for c in cells]
    lists = [row for m in MULTIPLIERS for row in _charges(poly, cells, m)]
    for row in lists:
        if not _balance(row["cycle"]):
            raise ArithmeticError("angular labels violate the two endpoint balances")
        if orientation == "cw":
            for charge in row["cycle"]:
                charge["vertices"] = sorted((-i) % n for i in charge["vertices"])
    covers, ordered = [], []
    for u, v in combinations_with_replacement(range(n), 2):
        if not all(u in r["vertices"] or v in r["vertices"] for row in lists for r in row["cycle"]):
            continue
        covers.append([u, v])
        choices = [_blocks(row["cycle"], u, v) for row in lists]
        if None not in choices:
            ordered.append(dict(vertices=[u, v], blocks=choices))
    return dict(status="Proof draft", test="A99", lemma="L122", orientation=orientation,
                lists=lists, covers=covers, ordered=ordered, passes=bool(ordered))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as src:
                data = json.load(src, parse_float=F)
        print(json.dumps(check(data), default=str, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
