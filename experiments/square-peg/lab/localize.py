#!/usr/bin/env python3
"""Proof draft A78 / L101. Locate observer components blocking an arc."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

import balance
import observer
from circuit import _cells
from components import _polygon, _turn
from supportarc import _hull


def _pockets(poly):
    """Maximal open runs of boundary points off the convex hull boundary."""
    hull = _hull(poly[:-1])
    sides = list(pairwise(hull+hull[:1]))
    support = [i for i, p in enumerate(poly[:-1])
               if any(_turn(a, b, p) == 0 for a, b in sides)]
    n = len(poly)-1
    return [(a, b % n) for a, b in pairwise(support+[support[0]+n])
            if b > a+1 or not any(_turn(u, v, poly[a]) == _turn(u, v, poly[b % n]) == 0
                                  for u, v in sides)]


def _open_arc(n, a, b):
    """Codes for relative-open cells of a forward arc without its endpoints."""
    if not all(type(i) is int and 0 <= i < n for i in (a, b)) or a == b:
        raise ValueError("arc needs two distinct vertex indices in range")
    edges = [(a+j) % n for j in range((b-a) % n)]
    return set(edges[1:]) | {n+i for i in edges}


def _charges(kind, sign, ids, rows, roots):
    balance._degrees(rows, roots)
    for row in rows:
        if row["degree"]:
            k = row["component"]
            pairs = [(a, b) for (a, b, _), j in ids.items() if j == k]
            yield dict(name=f"{kind}{sign:+d}/{k}", kind=kind, sign=sign,
                       degree=row["degree"], sheet=row["k"],
                       first=sorted({a for a, _ in pairs}), second=sorted({b for _, b in pairs}))


def _arc_report(n, arc, charges):
    codes = _open_arc(n, *arc)
    blocks = {key: [r["name"] for r in charges if codes.issuperset(r[key])]
              for key in ("first", "second")}
    signs = [s for s in (1, -1) if any(
        r["name"] in blocks["first"] and r["kind"] == "side" and r["sign"] == s
        for r in charges)]
    return dict(arc=arc, blocks=blocks, quarter_turn_blocked=signs)


def check(data):
    poly, _, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    n = len(poly)-1
    cells = _cells(poly)[True]
    o, h = balance._regular(poly, cells, balance._mean(next(c for c in cells if len(c) > 2)))
    rows = []
    for sign in (1, -1):
        ids, part = balance._side_components(poly, cells, sign)
        rows.extend(_charges("side", sign, ids, part,
                             list(balance._side_roots(poly, sign, o, h, ids))))
    ids, part = observer._components(observer._graph(poly, cells, 1), poly, cells, 1)
    rows.extend(_charges("diagonal", 1, ids, part, list(observer._roots(poly, 1, o, h, ids))))
    pockets = [_arc_report(n, arc, rows) for arc in _pockets(poly)]
    report = dict(status="Proof draft", test="A78", lemma="L101", vertices=n,
                  charges=rows, nonsupport=pockets,
                  forces_odd_origin_if_square_free=not any(p["quarter_turn_blocked"]
                                                           for p in pockets))
    if "arc" in data:
        arc = data["arc"]
        if not isinstance(arc, list) or len(arc) != 2:
            raise ValueError("arc must be a pair of vertex indices")
        report["requested"] = _arc_report(n, arc, rows)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
