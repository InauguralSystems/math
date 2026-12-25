"""Exact first hits, inward angular changes and the finite A11 test."""
import argparse
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, pairwise
import json
from math import ceil
from pathlib import Path
import sys

from radial import pair


def vertices(planes):
    """Vertices of a bounded planar intersection a*x+b*y <= c, including ties."""
    for (a,b,c),(d,e,f) in combinations(planes, 2):
        det = a*e-b*d
        if det:
            x,y = F(c*e-b*f, det), F(a*f-c*d, det)
            if all(u*x+v*y <= w for u,v,w in planes):
                yield x,y


def max_return(knots, cutoff):
    """Return the largest angular change and two witnessing knot times."""
    best = None
    for i,j in combinations_with_replacement(range(len(knots)-1), 2):
        (r,p),(u,q) = knots[i:i+2]
        (s,a),(v,b) = knots[j:j+2]
        if max(r,u) < max(cutoff, min(s,v)):
            continue
        planes = [(-1,0,0),(0,-1,0),(1,0,1),(0,1,1),
                  (r-u,0,r-cutoff),(r-u,v-s,r-s)]
        if i == j:
            planes.append((1,-1,0))
        for x,y in vertices(planes):
            change = abs(p+(q-p)*x-a-(b-a)*y)
            if best is None or change > best[0]:
                best = change, (i+x, j+y)
    if best is None:
        raise ValueError("No squared radius reaches the cutoff")
    return best


def first_hit(knots, target):
    for i,((r,p),(s,q)) in enumerate(pairwise(knots)):
        if r < target <= s:
            w = F(target-r,s-r)
            return i+w, p+(q-p)*w
    raise ValueError("Missing positive squared radius")


def oscillation(knots, lo, hi):
    t,p = first_hit(knots, lo)
    u,q = first_hit(knots, hi)
    values = [p,q]+[value for i,(_,value) in enumerate(knots) if t < i < u]
    return max(values)-min(values)


def profile(data):
    if not isinstance(data, dict) or not isinstance(data.get("knots"),list):
        raise ValueError("Provide knots and burst")
    knots = list(map(pair,data["knots"]))
    if len(knots) < 2 or knots[0][0] or any(x <= 0 for x,_ in knots[1:]):
        raise ValueError("Start at radius zero and supply only positive radii thereafter")
    u,v = pair(data["burst"])
    if not 0 < u < v <= F(101,100)*u or max(x for x,_ in knots) <= 4*u:
        raise ValueError("Need 0 < u < v <= 1.01 u and maximum squared radius > 4u")
    return knots, u, v


def check(data):
    knots, u, v = profile(data)
    c,times = max_return(knots, u/2)
    h,k = oscillation(knots,u,v), oscillation(knots,v,2*v)
    p = k+2*(c+4)
    step = ceil(c+2)
    n = ceil(2*(p+c+3))+2
    threshold = 4*c+p+2*(c+1)+2*(p+2*n*step+2)
    return {"test":"A11", "status":"certified" if h > threshold else "inconclusive",
            "C":c, "maximizing_times":times, "H":h, "K":k, "P":p, "L":step,"N":n,
            "H_must_exceed":threshold,
            "squared_radius_variation":sum(abs(x-y) for (x,_),(y,_) in pairwise(knots))}


def main(test=check, description=__doc__):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("input", help="Polar knot file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = test(json.loads(raw, parse_float=F))
    except (KeyError, ValueError, OSError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))
    return int(result["status"] == "inconclusive")


if __name__ == "__main__":
    sys.exit(main())
