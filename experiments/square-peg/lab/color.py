#!/usr/bin/env python3
"""Proof draft A90 / L113. Exchange colors on both arms and signed split counts."""
import argparse
from fractions import Fraction as F
from itertools import combinations
import json
import sys

from components import _polygon
from faces import _witness
import farthest
from itinerary import _at
from search import _number
from sectors import _separation
import split


def _star(poly, pivot, old, new):
    """Signed difference k(pivot,new)-k(pivot,old), from the split rectangles."""
    n = len(poly)-1
    forward = (old-pivot) % n < (new-pivot) % n
    left, right = (old,new) if forward else (new,old)
    opposite = split._arc(poly,left,right)
    complement = split._arc(poly,right,left)
    pieces = {}
    for sign in (1,-1):
        part = split._part(poly,_at(poly,pivot),opposite,complement,sign)
        if "square" in part:
            return dict(change=None, square=part["square"])
        # The Q-first rectangles use (q,u), hence the opposite of the
        # degree in (u,q). The star difference already subtracts that part.
        pieces[part["moving"]] = sum(part["degrees"])
    return dict(change=(1 if forward else -1)*sum(pieces.values()),
                direction=1 if forward else -1, rectangle_sums=pieces)


def _cycle(poly, raw):
    n = len(poly)-1
    if not isinstance(raw, list) or len(raw)<3:
        raise ValueError("cycle must list at least three mark times")
    cycle = [_number(v) for v in raw]
    if len(set(cycle)) != len(cycle) or not all(0 <= t < n for t in cycle):
        raise ValueError("cycle times must be distinct and in one lap")
    for i,s in enumerate(cycle):
        if not split._excluded(poly,_at(poly,s),_at(poly,cycle[i-1])):
            raise ValueError("every pair consecutive in the cycle must be excluded")
    rows = []
    for i,s in enumerate(cycle):
        value = _star(poly,s,cycle[(i+1)%len(cycle)],cycle[i-1])
        rows.append(dict(pivot=s,**value))
    even = len(rows) % 2 == 0
    if any(row["change"] is None for row in rows):
        return dict(rows=rows, reason="split_square")
    total = sum(((-1)**i if even else 1)*row["change"] for i,row in enumerate(rows))
    fails = total != 0 if even else total % 2 == 0
    return dict(rows=rows, test="alternating_zero" if even else "odd_sum", total=total,
                reason="cycle_discrepancy" if fails else "inconclusive")


def _event(poly, s, old, new):
    n = len(poly)-1
    p = _at(poly,s)
    dist = [farthest._squared(p,v) for v in poly[:-1]]
    maximum = max(dist)
    ties = [j for j,d in enumerate(dist) if d==maximum]
    if old not in ties or new not in ties:
        raise ArithmeticError("switch is not at a tie")
    step = 1 if (old-s) % n < (new-s) % n else -1
    length = (step*(new-old)) % n
    ev = dict(pivot_time=s,pivot=p,ties=ties,old=old,new=new,
              direction=step,length=length)
    ev["plus"] = farthest._part(poly,ev,1)
    ev["minus"] = farthest._part(poly,ev,-1)
    ev["star"] = _star(poly,s,F(old),F(new))
    plus,minus = ev["plus"]["weight"], ev["minus"]["weight"]
    if plus is not None and minus is not None:
        if ev["star"]["change"] != minus-plus:
            raise ArithmeticError("signed split degree disagrees with switch colors")
    return ev


def _arm(poly, legs, a, b):
    n = len(poly)-1
    span = (b-a) % n
    # Every mark is a vertex, so its time is an envelope breakpoint.
    retained = sorted((leg for leg in legs if (leg["interval"][0]-a) % n < span),
                      key=lambda leg: (leg["interval"][0]-a) % n)
    if sum(leg["interval"][1]-leg["interval"][0] for leg in retained) != span:
        raise ArithmeticError("incomplete arm")
    old = b
    events = []
    # Start with the designated reciprocal vertex, even if another vertex
    # wins the index tie-break along the open first leg. Restore it at b.
    for leg in retained+[dict(interval=[F(b),F(b)],vertex=a)]:
        t,new = leg["interval"][0] % n,leg["vertex"]
        if old != new:
            events.append(_event(poly,t,old,new))
            old = new
    if sum(e["direction"]*e["length"] for e in events) != n-span:
        raise ArithmeticError("farthest arm failed to exchange endpoints")

    def total(key):
        values = [e[key]["weight"] for e in events]
        return None if None in values else sum(values)

    plus,minus = total("plus"), total("minus")
    return dict(start=a,end=b,plus=plus,minus=minus,events=events,
                changes_color=None if None in (plus,minus) else (minus-plus)%2==1)


def _gap(legs, n, arms):
    cuts = [min(abs(s-leg["vertex"]),n-abs(s-leg["vertex"]))
            for leg in legs for s in leg["interval"]]
    # Include both artificially chosen endpoints of each switch.
    for arm in arms:
        for event in arm["events"]:
            for j in (event["old"],event["new"]):
                delta = abs(event["pivot_time"]-j)
                cuts.append(min(delta,n-delta))
    return min([F(n,4)]+cuts)


def _pair(poly, data):
    n = len(poly)-1
    distance = lambda a,b: farthest._squared(poly[a],poly[b])
    i,j = max(combinations(range(n),2),key=lambda ab:distance(*ab))
    ends = data.get("pair",[i,j])
    if (not isinstance(ends,list) or len(ends)!=2 or ends[0]==ends[1] or
            any(type(t) is not int or not 0<=t<n for t in ends)):
        raise ValueError("pair must be two distinct vertex indices")
    a,b = ends
    d = distance(a,b)
    if any(distance(t,k)>d for t in (a,b) for k in range(n)):
        raise ValueError("pair must be mutually farthest")
    return a,b,d==distance(i,j)


def check(data, *, witness=False):
    path,scale,orientation = _polygon(data,None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [(F(x,scale),F(y,scale)) for x,y in path]
    n = len(poly)-1
    a,b,diameter = _pair(poly,data)
    legs = farthest._schedule(poly)
    arms = [_arm(poly,legs,a,b),_arm(poly,legs,b,a)]
    report = dict(status="Proof draft",test="A90",lemma="L113",pair=[a,b],
                  diameter=diameter,arms=arms)
    if "cycle" in data:
        report["cycle"] = _cycle(poly,data["cycle"])
    # Report the A88 result separately. Splitting at a diameter with
    # extra ties can insert a visit to a vertex omitted by its schedule.
    full = farthest.check(data)
    report["A88"] = dict(reason=full["reason"],windings=full["windings"])
    x,y = arms
    if any(arm["changes_color"] is None for arm in arms):
        reason = "square_on_switch"
    elif not all(arm["changes_color"] for arm in arms):
        reason = "even_exchange"
    elif (x["plus"],x["minus"]) != (y["minus"],y["plus"]):
        reason = "exchange_discrepancy"
    else:
        reason = "inconclusive"
    report["arm_reason"] = reason
    if reason!="inconclusive":
        gap = _gap(legs,n,arms)
        distance2,times = _separation(path,scale,gap)
        report.update(eta_laps=gap/n,minimizing_times=times,
                      side_lower_bound_squared=distance2/2)
        if witness:
            report["witness"] = _witness(path,scale,distance2/2)
            if report["witness"] is None:
                raise ArithmeticError("missing witness at proven bound")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",help="polygon JSON file or - for stdin")
    parser.add_argument("--witness",action="store_true",help="find a square at the arm bound")
    args = parser.parse_args()
    try:
        if args.input=="-":
            data = json.load(sys.stdin,parse_float=F)
        else:
            with open(args.input,encoding="utf-8") as stream:
                data = json.load(stream,parse_float=F)
        result = check(data,witness=args.witness)
    except (ValueError,OSError) as error:
        parser.error(str(error))
    print(json.dumps(result,default=str,indent=2))


if __name__=="__main__":
    main()
