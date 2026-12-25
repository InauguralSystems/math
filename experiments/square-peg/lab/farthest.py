#!/usr/bin/env python3
"""Proof draft A88 / L111. Signed switches of a farthest vertex and the transposed loop."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from components import _polygon
from endpoint import dot, intersects, sub
from faces import _witness
from itinerary import _at
from sectors import _separation
from split import _cuts, _mix, _plus, _rot, _side


def _squared(p, q):
    v = sub(p, q)
    return dot(v, v)


def _schedule(poly):
    """Upper envelope on each edge. Pairwise squared-distance differences are affine."""
    legs = []
    for i, (a, b) in enumerate(pairwise(poly)):
        values = [(_squared(a, z), _squared(b, z)) for z in poly[:-1]]
        cells = []
        for j, (left, right) in enumerate(values):
            # Equal affine data give a persistent tie. Use the smallest index.
            if values.index((left, right)) != j:
                continue
            lo, hi = F(0), F(1)
            for u, v in values:
                first, last = left-u, right-v
                if first < 0 and last < 0:
                    hi = lo
                    break
                if first < 0:
                    lo = max(lo, first/(first-last))
                if last < 0:
                    hi = min(hi, first/(first-last))
                if hi <= lo:
                    break
            if lo < hi:
                ties = [k for k, value in enumerate(values) if value == (left, right)]
                cells.append(dict(interval=[i+lo, i+hi], vertex=j, ties=ties))
        cells.sort(key=lambda cell: cell["interval"])
        if not cells or cells[0]["interval"][0] != i or cells[-1]["interval"][1] != i+1 or \
                any(x["interval"][1] != y["interval"][0] for x, y in pairwise(cells)):
            raise ArithmeticError("incomplete farthest-vertex envelope")
        legs.extend(cells)
    return legs


def _minimum(poly, p, old, step, length):
    """Nearest distance to the switch arc, allowing interior points of its edges."""
    n = len(poly)-1
    best = None
    for k in range(length):
        j = old+step*k
        a, b = poly[j % n], poly[(j+step) % n]
        edge = sub(b, a)
        t = min(F(1), max(F(0), dot(sub(p, a), edge)/dot(edge, edge)))
        sample = _squared(p, _mix(a, b, t)), j+step*t
        if best is None or sample < best:
            best = sample
    return best


def _switches(poly, legs):
    """Use the two one-sided choices at each cut, including the time seam."""
    n = len(poly)-1
    for before, after in zip(legs[-1:]+legs[:-1], legs):
        old, new = before["vertex"], after["vertex"]
        if old == new:
            continue
        time = after["interval"][0]
        p = _at(poly, time)
        distances = [_squared(p, v) for v in poly[:-1]]
        maximum = max(distances)
        ties = [j for j, d in enumerate(distances) if d == maximum]
        if old not in ties or new not in ties or time in (old, new):
            raise ArithmeticError("invalid switch")
        step = -1 if (time-old) % n < (new-old) % n else 1
        length = ((new-old)*step) % n
        nearest, q_time = _minimum(poly, p, old, step, length)
        yield dict(pivot_time=time, pivot=p, ties=ties, old=old, new=new,
                   direction=step, length=length, radius_squared=maximum,
                   minimum_squared=nearest, minimizing_time=q_time,
                   enters_inner_disk=2*nearest < maximum)


def _corners(p, q, sign):
    a, b = (p, q) if sign == 1 else (q, p)
    w = _rot(sub(b, a))
    return _plus(a, w), _plus(b, w)  # D, C for directed side A to B


def _time(poly, z):
    for k, (a, b) in enumerate(pairwise(poly)):
        if intersects(a, b, z, z):
            edge = sub(b, a)
            return (k+dot(sub(z, a), edge)/dot(edge, edge)) % (len(poly)-1)
    raise ArithmeticError("missing boundary time")


def _square(poly, pivot_time, q_time, sign):
    p, q = _at(poly, pivot_time), _at(poly, q_time)
    d, c = _corners(p, q, sign)
    t = [pivot_time, q_time % (len(poly)-1)]
    times = (t if sign == 1 else t[::-1]) + [_time(poly, c), _time(poly, d)]
    if len(set(times)) != 4:
        raise ArithmeticError("degenerate square")
    return dict(times=times, vertices=[_at(poly, s) for s in times], side_squared=_squared(p, q))


def _part(poly, event, sign):
    """Traverse in the actual switch direction. Keep tangencies and boundary overlaps."""
    old, step = event["old"], event["direction"]
    p = event["pivot"]
    n = len(poly)-1
    runs, zeros = [], []
    pending = None

    def clock(u):
        return old+step*u

    def zero(a, b):
        if zeros and a <= zeros[-1][1]:
            zeros[-1][1] = max(zeros[-1][1], b)
        else:
            zeros.append([a, b])

    for k in range(event["length"]):
        d, c = _corners(p, poly[clock(k) % n], sign)
        e, g = _corners(p, poly[clock(k+1) % n], sign)
        cuts = sorted({F(0), F(1), *_cuts(d, e, poly), *_cuts(c, g, poly)})

        def status(t):
            return _side(poly, _mix(d, e, t)), _side(poly, _mix(c, g, t))

        at = {t: status(t) for t in cuts}
        for s, t in pairwise(cuts):
            if at[s] == (0, 0):
                zero(k+s, k+s)
            middle = status((s+t)/2)
            if middle == (0, 0):
                zero(k+s, k+t)
            if at[t] == (0, 0):
                zero(k+t, k+t)
            if middle != (1, 1) or zeros:
                continue
            if pending is None:
                pending = clock(k+s), "DC"[at[s].index(0)]
            if 0 in at[t]:
                first, initial = pending
                final = "DC"[at[t].index(0)]
                weight = int(initial == "C") - int(final == "C")
                runs.append(dict(interval=[first, clock(k+t)], contacts=initial+final,
                                 weight=weight))
                pending = None

    if zeros:
        hits = [dict(interval=[clock(a), clock(b)],
                     square=_square(poly, event["pivot_time"], clock(a), sign))
                for a, b in zeros]
        return dict(weight=None, hits=hits)
    if pending is not None:
        raise ArithmeticError("strict interval at a farthest chord")
    return dict(weight=sum(r["weight"] for r in runs), runs=runs)


def check(data, *, witness=False):
    path, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [(F(x, scale), F(y, scale)) for x, y in path]
    n = len(poly)-1
    legs = _schedule(poly)
    events = list(_switches(poly, legs))
    for event in events:
        event["plus"] = _part(poly, event, 1)
        event["minus"] = _part(poly, event, -1)
        if not event["enters_inner_disk"] and any(
                event[key].get("runs") for key in ("plus", "minus")):
            raise ArithmeticError("strict interval outside the inner disk")
    if sum(e["direction"]*e["length"] for e in events) != n:
        raise ArithmeticError("the farthest clock failed to wind once")

    totals = {}
    for key in ("plus", "minus"):
        weights = [e[key]["weight"] for e in events]
        totals[key] = None if None in weights else sum(weights)
    reason = ("square_on_switch" if None in totals.values() else
              "unequal_windings" if totals["plus"] != totals["minus"] else
              "even_winding" if totals["plus"] % 2 == 0 else "inconclusive")
    # Each step holds one clock fixed, so its least circular gap is at an endpoint.
    gap = min([F(n, 4)] + [min(abs(t-leg["vertex"]), n-abs(t-leg["vertex"]))
                           for leg in legs for t in leg["interval"]] +
              [min(abs(e["pivot_time"]-v), n-abs(e["pivot_time"]-v))
               for e in events for v in (e["old"], e["new"])])
    result = dict(status="Proof draft", test="A88", lemma="L111", reason=reason,
                  windings=totals, eta_laps=F(gap, n), legs=legs, events=events)
    if reason != "inconclusive":
        distance2, times = _separation(path, scale, gap)
        result.update(minimizing_times=times, side_lower_bound_squared=distance2/2)
        if witness and reason != "square_on_switch":
            result["witness"] = _witness(path, scale, distance2/2)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true",
                        help="also find a square meeting a successful winding bound")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data, witness=args.witness)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
