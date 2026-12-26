#!/usr/bin/env python3
"""Proof draft A87 / L110. Nonprincipal triangle angles on prescribed arcs."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, permutations
import json
from math import isqrt
import sys

from bridge import _arc
from components import _polygon, _turn
from endpoint import cross, direct_winding, dot, intersects, sub
from orders import _order
from route import _bad
from search import _number
from supportarc import _hull


def _norm2(v):
    return dot(v, v)


def _length_certificate(path, initial, terminal):
    """Prove length(path) > 2*|initial| + |terminal| by dyadic bounds.

    Called only after strict interiority in the terminal hull. Convexity
    then guarantees the strict comparison, even at collinear subdivisions.
    """
    squares = [_norm2(sub(v, u)) for u, v in pairwise(path)]
    rhs = [_norm2(initial)]*2 + [_norm2(terminal)]
    bits = 8
    while True:
        unit = 1 << bits

        def low(x):
            return isqrt((x.numerator*unit*unit)//x.denominator)

        lower = sum(map(low, squares))
        upper = sum(low(v)+1 for v in rhs)
        if lower > upper:
            return dict(length_lower=F(lower, unit), required_upper=F(upper, unit))
        bits *= 2


def _projection_check(path, initial, terminal):
    """Check every real linear projection at once by testing sector walls."""
    steps = [sub(v, u) for u, v in pairwise(path)]
    for w in steps+[initial, terminal]:
        actual = sum(abs(cross(w, v)) for v in steps)
        required = 2*abs(cross(w, initial))+abs(cross(w, terminal))
        if actual < required:
            raise ArithmeticError("projection inequality failed")
    return True


def _profile(poly, times, vertices):
    x, b, v = (times[key] for key in "XBV")
    tail = _arc(poly, b, v)
    z = vertices["X"]
    winding = direct_winding(tail, z)
    if not winding:
        return None
    hull = _hull(tail)
    if len(hull) < 3 or not all(_turn(u, w, z)>0 for u,w in pairwise(hull+hull[:1])):
        raise ArithmeticError("nonzero winding outside strict terminal hull")
    path = _arc(poly, x, b)[:-1]+tail
    w = sub(vertices["V"], vertices["B"])
    initial = sub(vertices["B"], z)
    terminal = sub(vertices["V"], z)
    h = (dot(w,terminal)/_norm2(w), cross(w,terminal)/_norm2(w))
    diam2 = max(_norm2(sub(u,t)) for u in hull for t in hull)
    if diam2 <= max(_norm2(initial), _norm2(terminal)):
        raise ArithmeticError("strict diameter bound failed")
    return dict(winding=winding, h=h,
                terminal_diameter_squared=diam2,
                terminal_chord_squared=_norm2(w),
                every_projection=_projection_check(path, initial, terminal),
                **_length_certificate(path, initial, terminal))


def _gaps(poly):
    hull = _hull(poly[:-1])
    marks = [i for i,v in enumerate(poly[:-1]) if any(
        _turn(a,b,v)==0 for a,b in pairwise(hull+hull[:1]))]
    n = len(poly)-1
    for a,b in zip(marks, marks[1:]+[marks[0]+n]):
        if b==a+1 and any(_turn(u,v,poly[a])==_turn(u,v,poly[a+1])==0
                          for u,v in pairwise(hull+hull[:1])):
            continue
        yield (a,b % n)


def _on(t, arc, n):
    return 0 < (t-arc[0]) % n < (arc[1]-arc[0]) % n


def _chord_meets(poly, start, end, b, v):
    side = _arc(poly, start, end)
    return any(intersects(r,s,b,v) for r,s in pairwise(side))


def _local(poly, gaps, times, vertices):
    n = len(poly)-1
    x,b,v = (times[key] for key in "XBV")
    r = vertices["R"]
    xa,ba = [next((a for a in gaps if _on(t,a,n)), None) for t in (x,b)]
    if xa is None:
        raise ArithmeticError("nonprincipal angle on a support")
    out = dict(X_arc=xa, B_arc=ba, bad_B=_bad(poly,b,x,v,r),
               bad_V=_bad(poly,v,b,x,r))
    # A single polygon example may exhibit the incidence in §2 without
    # carrying either of the nonzero degrees assumed there.
    if ba and xa[1]==ba[0]:
        s = F(ba[0])
        endpoints = vertices["B"], vertices["V"]
        if _on(v,ba,n) and _on(b,(s,v),n):
            if not (_chord_meets(poly,x,s,*endpoints) and
                    _chord_meets(poly,F(xa[0]),x,*endpoints)):
                raise ArithmeticError("missing two chord crossings")
            out["incidence"] = "alpha"
        elif _on(v,xa,n) and _on(x,(v,s),n):
            if not _chord_meets(poly,x,s,*endpoints):
                raise ArithmeticError("missing chord crossing")
            out["incidence"] = "beta"
    return out


def _test(poly, gaps, gap, order, mode):
    n = len(poly)-1
    full = mode=="XV"
    arc = order if full else order[2]+order[:2]
    chord = order[0 if full else 1]+order[2]
    ring = poly[:-1]*4+poly[:1]
    source = _order(ring,n,chord,gap,mode,arc)
    blocked = source["status"]=="square_at_gap"
    terms = []
    for hit in source["contacts"]:
        if not hit["c_inside"]:
            continue
        times = {k: (n*hit["sample_times"][j]) % n for k,j in zip("XBV",order)}
        vertices = {k: hit["vertices"][j] for k,j in zip("XBVR",order+"C")}
        x,b,v = [times[k] for k in "XBV"]
        if not 0 < (b-x) % n < (v-x) % n or (v-(x if full else b)) % n != gap*n:
            raise ArithmeticError("wrong chronological order or arc span")
        profile = _profile(poly,times,vertices)
        if profile:
            terms.append(dict(sample_times=times, vertices=vertices,
                              signed_degree=hit["signed_degree"], **profile,
                              **_local(poly,gaps,times,vertices)))
    return dict(order=order, mode=mode,
                right_vertex="XBV"[order.index("A")],
                degree=None if blocked else sum(t["signed_degree"] for t in terms),
                contacts=terms,
                boundary_squares=[h["boundary_square"] for h in source["contacts"]
                                  if h["boundary_square"]])


def check(data):
    raw, scale, orientation = _polygon(data,None)
    gap = _number(data.get("gap"))
    if not 0 < gap < 1:
        raise ValueError("gap must be strictly between zero and one lap")
    poly = [tuple(F(x,scale) for x in z) for z in raw]
    gaps = list(_gaps(poly))
    tests = [_test(poly,gaps,gap,"".join(order),mode)
             for mode in ("XV","BV") for order in permutations("ABD")]
    return dict(status="Proof draft", test="A87", lemma="L110",
                orientation=orientation, period=len(poly)-1, gap=gap,
                nonsupport_arcs=gaps, tests=tests)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input=="-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input,encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))


if __name__=="__main__":
    main()
