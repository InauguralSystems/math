#!/usr/bin/env python3
"""Proof draft A75 / L98. Match two arm secants of exactly equal width."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
from math import lcm
import json
import sys

import components
import search
import tips
from sectors import _square


def _mix(edge, t):
    return tuple(x+t*(y-x) for x,y in zip(edge[0][1:], edge[1][1:]))


def _point_at(arm, t, n):
    for i,(a,b) in enumerate(pairwise(arm)):
        delta = (t-a[0]) % n if (b[0]-a[0]) % n == 1 else (a[0]-t) % n
        if 0 <= delta <= 1:
            p = (t,*_mix((a,b),delta))
            return arm[:i+1]+[p]
    raise ValueError("probe is outside this arm")


def _solve(residual):
    """Affine zero in a four-cube, retaining singular solution pieces."""
    origin = residual(F(0),F(0),F(0),F(0))
    probes = [residual(*(F(i == j) for j in range(4))) for i in range(4)]
    rows = []
    for v,values in zip(origin,zip(*probes)):
        row = [x-v for x in values]+[-v]
        m = lcm(*(x.denominator for x in row))
        rows.append([int(x*m) for x in row])
    reduced, pivots = search._reduce(rows)
    if reduced is None:
        return None
    corners = list(search._cube_vertices(reduced,len(pivots)))
    if not corners:
        return None
    return tuple(sum(xs)/len(corners) for xs in zip(*corners))


def _edges(arm):
    return [(a,b) for a,b in pairwise(arm) if a[0] != b[0]]


def _sample(edge, param):
    return dict(edge=[edge[0][0],edge[1][0]], fraction=param,
                r=_mix(edge,param)[0], height=_mix(edge,param)[1])


def _match(prefix, other):
    _,r,u = prefix[-1]
    segments = _edges(other)
    limit = 2+2*max(v for _,_,v in other)
    for d_edge in _edges(prefix):
        for j,b_edge in enumerate(segments):
            for h,z_edge in enumerate(segments[:j+1]):
                if h == j and z_edge[0][1] >= z_edge[1][1]:
                    continue

                def residual(d,b,z,m):
                    left,a = _mix(d_edge,d)
                    right,v = _mix(b_edge,b)
                    earlier,w = _mix(z_edge,z)
                    return (left-r+u+v, a-u+right-r, earlier-right+u+v,
                            w-v-right+r-limit*m)

                result = _solve(residual)
                if result is None:
                    continue
                d,b,z,m = result
                D,B,Z = (_sample(e,t) for e,t in zip((d_edge,b_edge,z_edge),(d,b,z)))
                if min(D["height"],B["height"],Z["height"],m) <= 0:
                    continue
                k = B["r"]-r
                width = u+B["height"]
                if (r-D["r"] != width or B["r"]-Z["r"] != width or
                        u-D["height"] != k or Z["height"]-B["height"] <= k or
                        (h == j and z >= b)):
                    raise ArithmeticError("invalid secant certificate")
                return dict(D=D, B=B, Z=Z, width=width, k=k, excess=limit*m)
    return None


def check(data, *, witness=False):
    path,scale,orientation = components._polygon(data,None)
    n = len(path)-1
    reference = tips.tips(data)
    p,q = data["tips"]
    forward = tips._arms(tips._normalize(path,p,q),p,q)
    reverse = {k:[(i,1-x,v) for i,x,v in reversed(arm)] for k,arm in forward.items()}
    rows = []
    for test,arms in zip(reference["tips"],(forward,reverse)):
        results = []
        for probe in test["probes"]:
            t = F(probe["time"])
            sign = 1 if probe["arm"] == "upper" else -1
            prefix = _point_at(arms[sign],t,n)
            pair = _match(prefix,arms[-sign])
            results.append(dict(time=t, arm=probe["arm"], r=prefix[-1][1],
                                height=prefix[-1][2], match=pair,
                                earlier_failures=probe["failures"]))
        rows.append(dict(tip=test["tip"], probes=results,
                         excluded=any(a["match"] is None for a in results)))
    out = dict(status="Proof draft",test="A75",lemma="L98",tips=rows,
               both_excluded=all(r["excluded"] for r in rows))
    if witness and out["both_excluded"]:
        out["square"] = _square(path,scale,orientation,F(0))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true", help="seek an ordered square on success")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as source:
                data = json.load(source, parse_float=F)
        report = check(data, witness=args.witness)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, default=str, indent=2))


if __name__ == "__main__":
    main()
