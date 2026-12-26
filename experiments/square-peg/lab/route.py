#!/usr/bin/env python3
"""Proof draft A81 / L104. The open parity comparison on three supports."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from bridge import _defect
from components import _polygon, _turn
from endpoint import cross, direct_winding, intersects, sub
from itinerary import Irregular, _at
from supportarc import _hull


def _steps(n, marks):
    a, b, c = marks
    nodes = [(a, b), (a, c), (b, c), (b, n+a), (c, n+a), (c, n+b), (n+a, n+b)]
    for j, ((s, t), (u, v)) in enumerate(pairwise(nodes)):
        ds, dt = int(s != u), int(t != v)
        for h in range(u-s+v-t):
            yield j, s+ds*h, t+dt*h, ds, dt


def _target(poly, s, t, key):
    a, b = _at(poly, s), _at(poly, t)
    x, y = sub(b, a)
    if key == "x":
        return b[0]-y, b[1]+x
    if key == "z":
        return a[0]-y, a[1]+x
    return a[0]+(x+y)/2, a[1]+(y-x)/2


def _bad(poly, base, start, end, interior):
    return bool(_defect(poly, base, start, end, interior) or
                _defect(poly, base, start, None, interior))


def _contacts(poly, marks, key, transpose=False):
    n = len(poly)-1
    for j, s, t, ds, dt in _steps(n, marks):
        if transpose:
            s, t, ds, dt = t, s, dt, ds
        m = _target(poly, s, t, key)
        v = _target(poly, s+ds, t+dt, key)
        w = sub(v, m)
        for k, (a, b) in enumerate(pairwise(poly)):
            if not intersects(m, v, a, b):
                continue
            edge = sub(b, a)
            den = cross(w, edge)
            if not den:
                raise Irregular(f"{key} has a collinear contact")

            r, h = cross(sub(a, m), edge)/den, cross(sub(a, m), w)/den
            if not (0 < r < 1 and 0 < h < 1):
                raise Irregular(f"{key} hit at a vertex or path breakpoint")
            left, right, hit = (s+r*ds) % n, (t+r*dt) % n, k+h
            u, p, q = {"x": (left, right, hit), "z": (hit, left, right),
                       "y": (left, hit, right)}[key]
            if _target(poly, u, q, "y") != _at(poly, p):
                raise ArithmeticError("triangle equation failed")
            other = tuple(x+y-z for x, y, z in zip(*(_at(poly, i) for i in (u, q, p))))
            if any(intersects(other, other, e, f) for e, f in pairwise(poly)):
                raise Irregular(f"square on {key} loop")
            yield dict(leg=j, gap=key, times=[u, p, q], entry=1 if den < 0 else -1,
                       inside=bool(direct_winding(poly[:-1], other)), other=other)


def _hits(poly, marks, key):
    for hit in _contacts(poly, marks, key):
        if hit.pop("inside"):
            u, p, q = hit["times"]
            other = hit.pop("other")
            yield dict(hit, bad_P=_bad(poly, p, u, q, other), bad_U=_bad(poly, u, p, q, other))


def _input(data):
    path, _, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("give a counterclockwise polygon")
    marks = data.get("supports")
    n = len(path)-1
    if (not isinstance(marks, list) or len(marks) != 3 or
            not all(type(i) is int and 0 <= i < n for i in marks) or
            sorted(set(marks)) != marks):
        raise ValueError("supports must be three increasing vertex indices")
    hull = _hull(path[:-1])
    if any(all(_turn(a, b, path[i]) for a, b in pairwise(hull+hull[:1])) for i in marks):
        raise ValueError("each selected vertex must lie on the hull boundary")
    return [tuple(map(F, p)) for p in path], marks


def check(data):
    poly, marks = _input(data)

    out = dict(status="Proof draft", test="A81", lemma="L104", supports=marks)
    try:
        hits = [v for key in "xzy" for v in _hits(poly, marks, key)]
    except Irregular as err:
        return dict(out, regular=False, reason=str(err))
    x = [h for h in hits if h["gap"] == "x"]
    bad = {k: sum(h["entry"] for h in hits if h["gap"] == k and h["bad_P"]) for k in "xzy"}
    if any(h["bad_U"] and h["bad_P"] for h in x):
        raise ArithmeticError("neither endpoint good on the support loop")
    if sum(h["entry"] for h in x if h["bad_U"]) != -bad["z"]:
        raise ArithmeticError("first endpoint balance failed")
    side = sum(h["entry"] for h in x if not (h["bad_U"] or h["bad_P"]))
    diagonal = bad["y"]
    return dict(out, regular=True, hits=hits, winding=sum(h["entry"] for h in x),
                bad_right=bad, S=side, D=diagonal, parity_equal=(side-diagonal) % 2 == 0)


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
