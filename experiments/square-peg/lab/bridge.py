#!/usr/bin/env python3
"""Proof draft A74 / L97. Read side angle cuts from strict diagonal components."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

import prism
from components import _polygon
from endpoint import cross, direct_winding, dot, intersects, sub
from itinerary import _at

ZERO = (0, 0, 0, 0)


def _arc(poly, start, end):
    n = len(poly)-1
    last = start + (end-start) % n
    return ([_at(poly, start)] +
            [poly[i % n] for i in range(int(start)+1, int(last)+1) if i < last] +
            [_at(poly, end)])


def _avoid(poly, base, start, end):
    """Boundary path avoiding base, in either traversal direction."""
    n = len(poly)-1
    if base in (start, end):
        raise ArithmeticError("observer at an endpoint")
    if (base-start) % n < (end-start) % n:
        return _arc(poly, end, start)[::-1]
    return _arc(poly, start, end)


def _first(poly, z, target):
    """First boundary time seen on the segment from interior z to target."""
    direction = sub(target, z)
    hits = []
    for i, (a, b) in enumerate(pairwise(poly)):
        if not intersects(z, target, a, b):
            continue
        side = sub(b, a)
        det = cross(direction, side)
        if det:
            t = cross(sub(a, z), side)/det
            u = cross(sub(a, z), direction)/det
            hits.append((t, (i+u) % (len(poly)-1)))
        else:
            for j, v in enumerate((a, b)):
                t = dot(sub(v, z), direction)/dot(direction, direction)
                if 0 < t <= 1:
                    hits.append((t, F((i+j) % (len(poly)-1))))
    return min(hits)[1]


def _defect(poly, base, start, end, interior):
    """Real angle excess of start to end about base, in whole turns."""
    if end is None:
        first = _first(poly, interior, _at(poly, start))
        path = _avoid(poly, base, start, first)+[interior]
    else:
        path = _avoid(poly, base, start, end)
    return direct_winding(path, _at(poly, base))


def _inward(poly, when, extra):
    """A one-sided interior sample, short of every other edge and the return."""
    j = int(when)
    p = _at(poly, when)
    dx, dy = sub(poly[j+1], poly[j])
    step = F(1)
    while True:
        z = (p[0]-step*dy, p[1]+step*dx)
        if not intersects(p, z, *extra) and not any(
                k != j and intersects(p, z, a, b)
                for k, (a, b) in enumerate(pairwise(poly))):
            return z
        step /= 2


def _labels(poly, hit):
    u, p, q = hit["times"]
    other = prism._right(poly, (u, q), -1)
    a = _defect(poly, u, q, p, other)
    b = _defect(poly, u, q, None, other)
    c = _defect(poly, q, u, p, other)
    d = _defect(poly, q, u, None, other)
    n = a + _defect(poly, p, u, None, other)
    g = int(hit["order"] == "UQP")
    diag = _arc(poly, u, q)
    inward = _inward(poly, p, (diag[0], diag[-1]))
    X = direct_winding(diag, other)
    Y = direct_winding(diag, inward)
    if (X, Y) != (d-b, 1+c-a):
        raise ArithmeticError("diagonal winding disagreement")
    x = (b-a, -a, c-a+g, n-a)
    z = (a-c-g, n-c-g, d-c, -c)
    for side, (A, B, D, C) in ((x, (u, p, None, q)), (z, (p, q, u, None))):
        actual = tuple(_defect(poly, pivot, start, end, other)
                       for pivot, start, end in ((A, B, D), (A, B, C),
                                                 (B, A, C), (B, A, D)))
        if side != actual:
            raise ArithmeticError("side defect disagreement")
    labels = (a, b, c, d, n, g)
    row = dict(hit, labels=labels, X=X, Y=Y, G=n == a == c+g,
               diagonal_level=g-2*n, x_defects=x, z_defects=z)
    if hit["gap"] != "y":
        reading_x = hit["gap"] == "x"
        r, u0, p0, v = x if reading_x else z
        L = 2*(a-d)-g if reading_x else 2*(c-b)-1+g
        chosen = (X >= Y) if reading_x else (X < Y)
        if chosen != (L <= -1-2*(r+p0)):
            raise ArithmeticError("side cut disagreement")
        row.update(side_defects=(r, u0, p0, v), indices=(v-r, p0-u0),
                   L=L, cut_at=r+p0, selected=chosen,
                   common=(r == u0 and p0 == v))
    return row


def _tests(hits, winding):
    """Evaluate the conditional bridge identities. Polygons may violate them."""
    groups = defaultdict(lambda: dict(x=0, y=0, z=0))
    by_side = defaultdict(int)
    totals = dict(x_zero=0, z_zero=0, x_common=0, z_common=0, y_G=0,
                  selected_common=0, complementary_common=0)
    for h in hits:
        key, value = h["gap"], h["entry"]
        groups[h["component"], h["labels"]][key] += value
        if key == "y":
            if h["G"]:
                totals["y_G"] += value
        else:
            w = h["side_defects"]
            by_side[w] += value
            if w == ZERO:
                totals[key+"_zero"] += value
            if h["common"]:
                totals[key+"_common"] += value
                name = "selected_common" if h["selected"] else "complementary_common"
                totals[name] += value
    unbalanced, unsupported = [], []
    for (component, labels), counts in sorted(groups.items()):
        a, b, c, d, n, g = labels
        U, Q, G = a == b == 0, c == d == 0, n == a == c+g
        item = dict(component=component, labels=labels, **counts)
        if sum(counts.values()):
            unbalanced.append(item)
        for key, allowed in (("x", U or G), ("z", Q or G), ("y", U or Q)):
            if counts[key] and not allowed:
                unsupported.append(dict(item, failed=key))
    if any(by_side.values()):
        raise ArithmeticError("side class entry and exit totals disagree")
    parities = {key: value % 2 for key, value in totals.items()}
    failed = []
    if not winding % 2:
        failed.append("even side winding")
    if unbalanced:
        failed.append("refined three-gap balance")
    if unsupported:
        failed.append("angular support")
    if not parities["selected_common"] or not parities["complementary_common"]:
        failed.append("common-index cuts")
    if parities["x_zero"] == parities["y_G"]:
        failed.append("zero-defect or diagonal parity")
    return dict(parities=parities, unbalanced=unbalanced, unsupported=unsupported,
                violations=failed)


def check(data):
    report = prism.check(data)
    out = dict(status="Proof draft", test="A74", lemma="L97",
               gap=report["gap"], regular=report["regular"])
    if not report["regular"]:
        return dict(out, reason=report["reason"])
    path, _, _ = _polygon(data, None)
    poly = [(F(x), F(y)) for x, y in path]
    hits = [_labels(poly, h) for h in report["hits"]]
    defects = {}
    for row in hits:
        key = row["component"]
        w = row["labels"][:4]
        if defects.setdefault(key, w) != w:
            raise ArithmeticError("diagonal component has inconsistent angle defects")
    for key, w in defects.items():
        other = report["components"][key]["swap"]
        if other in defects and defects[other] != w[::-1]:
            raise ArithmeticError("transposed angle defects disagree")
    return dict(out, winding=report["winding"], hits=hits,
                **_tests(hits, report["winding"]))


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
