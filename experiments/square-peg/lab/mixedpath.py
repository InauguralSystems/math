#!/usr/bin/env python3
"""Proof draft. Follow opposing diagonal contacts through the two side tests."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from components import _polygon
from bridge import _arc
from endpoint import direct_winding, point
from itinerary import Irregular
from sideloops import _arcs, _edge_events, _pair, _sign, check as trace_sides
from sight import _loc, _rot, _step
from smallturn import _triangles
from typetable import _angles


def _halve_turn(z):
    """Divide by 1+i, so a square diagonal has the required rational length."""
    a, b = z
    return (a+b)/2, (b-a)/2


def _mixed(poly, edges, i, j, z, first=None):
    pair = _pair(poly, edges, i, j, z, first)
    if pair is None:
        return 0
    p, _ = pair
    u = _halve_turn(z)
    s = _loc(poly, _step(p, u, 1))
    r = _loc(poly, _step(p, _rot(u), 1))
    # A third contact with the other sign already wrong is harmless.
    if (not r and s >= 0) or (not s and r <= 0):
        raise ArithmeticError("unsplit mixed contact")
    return int(s == 1 and r == -1)


def _label(poly, o, hit, row):
    times, (_, _, _, d), side, _ = hit
    _, (_, q, r), (u, v, w) = _angles(poly, None if side > 0 else o, tuple(times), d)
    k, l, m = row["first"], row["second"], row["diagonal"]
    if side > 0:
        left, right, gap = k+q+u-v, l+r+v-w, 1-m
        a, b, e = q-v, u+k-m, w
        c = a+b-e
        h = v
    else:
        left, right, gap = 1-k+q+u-v, 1-l+r+v-w, m
        b, c, e = w, q-v, u-k+m
        a = c+e-b
        h = direct_winding(_arc(poly, times[0], times[1]), d)
    mark = 1+a+b
    if (left, right) != (mark-gap, 1-mark):
        raise ArithmeticError("diagonal identity at a switch")
    weight = (left*(left+1)//2+right*(right-1)//2) % 2
    return dict(side=side, active=(left, right), gap=gap, mark=mark,
                defects=(a, b, c, e), pole=(h, a), weight=weight)


def _circuit(loop, labels):
    visits = loop["triangles"]
    diagonal = weight = paired = 0
    for i, j in zip(visits, visits[1:]+visits[:1]):
        a, b = labels[abs(i)-1], labels[abs(j)-1]
        out = a["active"][int(i > 0)]
        if out != b["active"][int(j < 0)]:
            raise ArithmeticError("active label changed")
        if _sign(i) == _sign(j):
            paired += _sign(i)*out
        diagonal += _sign(i)*(1-a["gap"])
        weight += a["weight"]
    if (diagonal != 2*loop["difference"] or paired != loop["difference"]
            or weight % 2 != paired % 2):
        raise ArithmeticError("side circuit identity failed")
    return dict(position=loop["position"], heading=loop["heading"],
                diagonal=diagonal, equal_sign_sum=paired, selected=weight, visits=visits)


def _paths(poly, length, hits, labels, details):
    scaled = list(map(_halve_turn, poly))
    cells, edges, points, event = _edge_events(scaled, length)
    terminals = {}
    for h, (times, (a, _, c, _), side, _) in enumerate(hits):
        i, _, j = map(int, times)
        if side > 0:
            a, c, i, j = c, a, j, i
        node = len(points)
        points.append(_halve_turn(a))
        terminals[node] = h
        event(i, j, points[-1], _halve_turn(c), node)

    graph = defaultdict(list)
    arcs = []
    for _, a, b, _, _ in _arcs(scaled, length, edges, cells, _mixed):
        arcs.append((a, b))
        graph[a].append((b, len(arcs)))
        graph[b].append((a, -len(arcs)))
    if any(len(graph[i]) != (1 if i in terminals else 2) for i in set(graph) | terminals.keys()):
        raise Irregular("singular diagonal contact graph")
    seen, intervals = set(), []
    for start, h in terminals.items():
        if start in seen:
            continue
        node, route = start, []
        while True:
            seen.add(node)
            nxt = [(k, i) for k, i in graph[node] if k not in seen]
            if len(nxt) != 1:
                raise ArithmeticError("broken interval")
            node, step = nxt[0]
            route.append(step)
            if node in terminals:
                break
        seen.add(node)
        j = terminals[node]
        x, y = labels[h], labels[j]
        if any(x[k] != y[k] for k in ("gap", "mark", "active", "defects", "pole", "weight")):
            raise ArithmeticError("mixed labels changed")
        item = dict(ends=(h+1, j+1), sides=(x["side"], y["side"]),
                    gap=x["gap"], mark=x["mark"], weight=x["weight"],
                    defects=x["defects"], pole=x["pole"], pieces=len(route))
        if details:
            item["steps"] = route
        intervals.append(item)
    cycles = 0
    for node in graph:
        if node not in seen:
            cycles += 1
            stack = [node]
            while stack:
                i = stack.pop()
                if i not in seen:
                    seen.add(i)
                    stack.extend(k for k, _ in graph[i])
    out = dict(intervals=intervals, closed_components=cycles)
    if details:
        out.update(arcs=arcs, terminals={k: i+1 for k, i in terminals.items()})
    return out


def check(data, compare=False, details=False):
    trace = trace_sides(data, compare=compare, details=True)
    length = trace["length"]
    out = dict(status="Proof draft", lemma="L154", test="A131", length=length)
    if not trace["regular"]:
        return dict(out, regular=False, reason=trace["reason"])
    raw, scale, _ = _polygon(data, None)
    poly = [tuple(F(z, scale) for z in p) for p in raw]
    o = point(data["observer"])
    try:
        hits = list(_triangles(poly, length, include_interior=True))
        labels = [_label(poly, o, hit, row)
                  for hit, row in zip(hits, trace["labels"], strict=True)]
        for side in ("interior", "exterior"):
            out[side] = [_circuit(loop, labels) for loop in trace[side]["loops"]]
        out.update(_paths(poly, length, hits, labels, details))
    except Irregular as exc:
        return dict(out, regular=False, reason=str(exc))
    count = sum(row["weight"] for row in out["intervals"] if row["sides"][0] != row["sides"][1])
    table = [[0, 0], [0, 0]]
    for row in out["intervals"]:
        if not row["gap"] and row["sides"][0] != row["sides"][1]:
            table[row["mark"] % 2][int(any(row["pole"]))] ^= 1
    out["short_table"] = table
    g = trace["larger_parity"]
    if count % 2 != 1-g:
        raise ArithmeticError("mixed parity failed")
    if details:
        out.update(labels=labels, triangles=trace["triangles"])
    if compare:
        out["catalog"] = trace.get("catalog")
        if out["catalog"] is None:
            out["comparison_reason"] = trace.get("reason")
    return dict(out, regular=True, larger_parity=g, selected_joins=count)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--length")
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.length is not None:
            if not isinstance(data, dict):
                raise ValueError("expected a JSON object")
            data["length"] = args.length
        print(json.dumps(check(data, args.compare, args.details), indent=2, default=str))
    except (ValueError, OSError) as ex:
        parser.error(str(ex))


if __name__ == "__main__":
    main()
