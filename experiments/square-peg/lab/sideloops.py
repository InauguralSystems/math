#!/usr/bin/env python3
"""Proof draft A128 / L151. Trace boundary-side circuits at a fixed length."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import count, pairwise
import json
from pathlib import Path
import sys

from bridge import _arc, _defect
from components import _polygon
from endpoint import cross, direct_winding, dot, point, sub
from itinerary import Irregular
from quartercut import _audit, _sector
from sight import _loc, _Root, _roots, _rot, _step
from smallturn import _clearance_squared, _triangles


def _sign(a):
    return int(a > 0)-int(a < 0)


def _cmp(a, b):
    """Compare two quadratic numbers in possibly different fields."""
    if isinstance(a, _Root) and isinstance(b, _Root) and a.d != b.d:
        x = a-b.a
        if _sign(x) != _sign(b.b):
            return _sign(x)
        return _sign(x)*_sign(x*x-b.b*b.b*b.d)
    return _sign(a-b)


def _between(a, b):
    """Dyadic rational strictly between, for 0 <= a < b <= 8."""
    lo, hi = F(0), F(8)
    if _cmp(a, b) >= 0:
        raise Irregular("coincident events")
    while True:
        x = (lo+hi)/2
        if x <= a:
            lo = x
        elif x >= b:
            hi = x
        else:
            return x


def _angle(v, length):
    """A strictly increasing coordinate on the circle, period four."""
    x, y = v
    for j in range(4):
        if x > 0 and y >= 0:
            return j+y/(length+x)
        x, y = y, -x
    raise ArithmeticError("zero side")


def _vector(a, length):
    a %= 4
    t = a-int(a)
    z = length*(1-t*t)/(1+t*t), length*2*t/(1+t*t)
    for _ in range(int(a)):
        z = _rot(z)
    return z


def _pair(poly, edges, i, j, z, first):
    p, q, a, b = poly[i], poly[j], edges[i], edges[j]
    if first is None:
        rhs = sub(sub(q, p), z)
        first = cross(rhs, b)/cross(a, b)
        last = cross(rhs, a)/cross(a, b)
        if not 0 < first < 1 or not 0 < last < 1:
            return None
    u = _step(p, a, first)
    v = _step(u, z, 1)
    if cross(b, sub(v, q)) or not 0 < dot(b, sub(v, q)) < dot(b, b):
        raise ArithmeticError("bad edge sample")
    return u, v


def _sample(poly, edges, i, j, z, first=None):
    """Return the common side of the two extra vertices, or zero if mixed."""
    pair = _pair(poly, edges, i, j, z, first)
    if pair is None:
        return 0
    u, v = pair
    w = _rot(z)
    x = _loc(poly, _step(u, w, 1))
    y = _loc(poly, _step(v, w, 1))
    if not x or not y:
        raise ArithmeticError("unsplit triangle event")
    return x if x == y else 0


def _edge_events(poly, length):
    """Split an ordered chord at polygon vertices before adding third contacts."""
    edges = [sub(v, u) for u, v in pairwise(poly)]
    n = len(edges)
    cells, points = defaultdict(list), []

    def event(i, j, u, v, node):
        z = sub(v, u)
        a = edges[i]
        if cross(a, edges[j]):
            branch, param = 0, _angle(z, length)
        else:
            branch = _sign(dot(a, z))
            if not branch:
                raise Irregular("parallel edges at perpendicular displacement")
            param = dot(a, sub(u, poly[i]))/dot(a, a)
        cells[i, j, branch].append((param, node, z))

    for i, p in enumerate(poly[:-1]):
        for j, (q, b) in enumerate(zip(poly, edges)):
            d = sub(q, p)
            for t in _roots(dot(b, b), 2*dot(d, b), dot(d, d)-length**2):
                if not 0 <= t <= 1:
                    continue
                w = _step(q, b, t)
                if t in (0, 1) or not dot(b, sub(w, p)):
                    raise Irregular("vertex pair or tangent at an edge seam")
                node = len(points)
                points.extend((p, w))
                for k in ((i-1) % n, i):
                    event(k, j, p, w, node)
                    event(j, k, w, p, node+1)

    return cells, edges, points, event


def _events(poly, length, triangles):
    cells, edges, points, event = _edge_events(poly, length)
    connectors = []
    for h, (times, (a, b, c, _), side, _) in enumerate(triangles):
        i, j, k = map(int, times)
        node = len(points)
        points.extend((a, b))
        event(i, j, a, b, node)
        event(j, k, b, c, node+1)
        wrap = int(_angle(sub(b, a), length) >= 3)
        connectors.append((side, node, node+1, wrap, h))
    return cells, edges, points, connectors


def _arcs(poly, length, edges, cells, sample=_sample):
    for (i, j, branch), events in cells.items():
        events.sort(key=cmp_to_key(lambda a, b: _cmp(a[0], b[0])))
        if not branch:
            a, node, z = events[0]
            events.append((a+4, node, z))
        for (lo, start, z), (hi, end, _) in pairwise(events):
            t = _between(lo, hi)
            if branch:
                side = sample(poly, edges, i, j, z, t)
            else:
                side = sample(poly, edges, i, j, _vector(t, length))
            if side:
                yield side, start, end, int(not branch and hi >= 4), None


def _ray_cross(x, y, ray):
    a, b = cross(ray, x), cross(ray, y)
    if _sign(a) == _sign(b):
        return 0
    # At a line crossing the projected coordinate is positive iff the
    # following sum is positive. Compare without mixing fields.
    t = _cmp(dot(ray, x)/(_sign(a)*a), -dot(ray, y)/(_sign(b)*b))
    if not t:
        raise ArithmeticError("position path hits the reference")
    return _sign(b) if t > 0 else 0


def _switch(poly, o, hit):
    (a, b, c), (_, _, _, d), side, _ = hit
    angle = _defect(poly, b, c, a, None)
    first = direct_winding(_arc(poly, a, b), o)
    second = direct_winding(_arc(poly, b, c), o)
    diagonal = direct_winding(_arc(poly, a, c), o)
    reverse = int((a > b)+(b > c)+(c > a) == 2)
    if first+second-diagonal != reverse:
        raise ArithmeticError("order bit failed")
    row = dict(angle=angle, first=first, second=second, diagonal=diagonal, reverse=reverse)
    if side > 0:
        good_a = not (_defect(poly, a, b, c, None) or _defect(poly, a, b, None, d))
        good_b = not (angle or _defect(poly, b, c, None, d))
        good_c = not (_defect(poly, c, a, b, None) or _defect(poly, c, b, None, d))
        row.update(good=(good_a, good_b, good_c))
    return row


def _travel(visits, labels):
    """Long-leg contributions at an interior switch, then between switches."""
    counts = [0, 0, 0]
    changed = diagonal = 0
    for m, n in zip(visits, visits[1:]+visits[:1]):
        u, v = labels[abs(m)-1], labels[abs(n)-1]
        first = (u["second"], u["good"][1:]) if m > 0 else (u["first"], u["good"][:2])
        last = (v["first"], v["good"][:2]) if n > 0 else (v["second"], v["good"][1:])
        if first != last:
            raise ArithmeticError("edge labels failed to continue")
        if _sign(m) == _sign(n):
            counts[first[1].count(False)] += first[0]
        if not u["good"][1]:
            changed += u["first"]+u["second"]
            diagonal += u["diagonal"]
    if (changed-counts[1]) % 2:
        raise ArithmeticError("mixed arcs and bad switches disagree")
    for k in range(3):
        total = sum(labels[abs(m)-1]["first"] for m in visits
                    if labels[abs(m)-1]["good"][:2].count(False) == k)
        if (counts[k]-total) % 2:
            raise ArithmeticError("first side and paired arcs disagree")
    return dict(by_bad_ends=counts, mixed=changed % 2, bad_diagonal=diagonal % 2)


def _circuits(arcs, points, side, o, labels, details):
    graph = defaultdict(list)
    for j, (kind, a, b, _, _) in enumerate(arcs):
        if kind == side:
            graph[a].append(j)
            graph[b].append(j)
    if any(len(v) != 2 for v in graph.values()):
        raise ArithmeticError("side diagram has an unmatched end")
    pos = {v: sub(points[v], o) for v in graph}
    ray = next((F(1), F(k)) for k in count() if all(cross((1, k), x) for x in pos.values()))
    unseen, loops = set(graph), []
    while unseen:
        start = node = min(unseen)
        prev = None
        wind = turn = switches = 0
        visits, steps = [], []
        while True:
            unseen.remove(node)
            j = next(x for x in graph[node] if x != prev)
            _, a, b, wrap, tri = arcs[j]
            sign = 1 if node == a else -1
            other = b if sign == 1 else a
            wind += _ray_cross(pos[node], pos[other], ray)
            turn += sign*wrap
            steps.append(sign*(j+1))
            if tri is not None:
                visits.append(sign*(tri+1))
                switches += sign
            prev, node = j, other
            if node == start:
                break
        if wind < 0 or (wind == 0 and turn < 0):
            wind, turn, switches = -wind, -turn, -switches
            visits = [-v for v in reversed(visits)]
            steps = [-v for v in reversed(steps)]
        if len(visits) % 2:
            raise ArithmeticError("odd number of switches")

        def total(key):
            return sum(_sign(i)*labels[abs(i)-1][key] for i in visits)
        angle, first, second = map(total, ("angle", "first", "second"))
        if first != second or angle+first != turn-wind:
            raise ArithmeticError("switch identity failed")
        row = dict(position=wind, heading=turn, difference=turn-wind, angle=angle, lap=first,
                   changes=len(visits), net_changes=switches)
        if side > 0:
            row.update(_travel(visits, labels))
            if (sum(row["by_bad_ends"])-first) % 2:
                raise ArithmeticError("lap sum failed")
        if details:
            row.update(steps=steps, triangles=visits)
        loops.append(row)
    if sum(v["position"] for v in loops) % 2 != 1:
        raise ArithmeticError("position parity failed")
    return dict(loops=loops, position_parity=1,
                heading_parity=sum(v["heading"] for v in loops) % 2)


def check(data, compare=False, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive traversal")
    poly = [tuple(F(z, scale) for z in p) for p in raw]
    o = point(data.get("observer"))
    length = point([data.get("length"), 0])[0]
    if _loc(poly, o) != 1:
        raise ValueError("the reference must be interior")
    if length <= 0 or length**2 >= 2*_clearance_squared(poly, o):
        raise ValueError("require 0 < length < sqrt(2) times the clearance")
    out = dict(status="Proof draft", lemma="L151", test="A128", length=length)
    try:
        triangles = list(_triangles(poly, length, include_interior=True))
        cells, edges, points, connectors = _events(poly, length, triangles)
        arcs = connectors+list(_arcs(poly, length, edges, cells))
    except Irregular as ex:
        return dict(out, regular=False, reason=str(ex))
    labels = [_switch(poly, o, h) for h in triangles]
    inner, outer = [_circuits(arcs, points, sign, o, labels, details) for sign in (1, -1)]
    g = inner["heading_parity"]
    if g != outer["heading_parity"]:
        raise ArithmeticError("two heading parities differ")
    out.update(regular=True, interior=inner, exterior=outer, larger_parity=g)
    if details:
        out.update(points=points, arcs=arcs, labels=labels, triangles=[t for t, _, _, _ in triangles])
    if compare:
        try:
            direct = _audit(poly, length, g)
        except Irregular as ex:
            return dict(out, comparison=None, reason=str(ex))
        out.update(comparison=True, catalog=direct)
        try:
            sector = _sector(poly, length, (F(1), F(0)), triangles, False)
        except Irregular as ex:
            return dict(out, sector=None, sector_reason=str(ex))
        if sector["interior"]["total_parity"] != g:
            raise ArithmeticError("quarter-cut disagreement")
        out.update(sector=sector)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--length", help="override the side length by a positive rational")
    parser.add_argument("--details", action="store_true", help="show contact clocks")
    parser.add_argument("--compare", action="store_true", help="enumerate larger squares")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.length is not None:
            if not isinstance(data, dict):
                raise ValueError("expected a JSON object")
            data["length"] = args.length
        report = check(data, args.compare, args.details)
    except (ValueError, OSError) as ex:
        parser.error(str(ex))
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
