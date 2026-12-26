#!/usr/bin/env python3
"""Proof draft A73 / L96. Exact narrow slab tests over first-hit level ranges."""
import argparse
from fractions import Fraction as F
import json
import sys

import components
import search
import tandem
import tips
from sectors import _square


def _clip(interval, inequalities):
    """Clip an interval by rows (a,b,strict) imposing a*R+b >= 0 or > 0."""
    lo, hi, left, right = interval
    for a, b, strict in inequalities:
        if a == 0:
            if b < 0 or (strict and b == 0):
                return None
            continue
        t = -b/a
        if a > 0 and t >= lo:
            left = not strict and (t > lo or left)
            lo = t
        if a < 0 and t <= hi:
            right = not strict and (t < hi or right)
            hi = t
    if lo < hi or (lo == hi and left and right):
        return lo, hi, left, right


def _merge(intervals):
    out = []
    for a, b, l, r in sorted(intervals, key=lambda s: (s[0], not s[2])):
        if not out or a > out[-1][1] or (a == out[-1][1] and not (l or out[-1][3])):
            out.append((a, b, l, r))
        else:
            x, y, left, right = out[-1]
            flag = (r and b >= y) or (right and y >= b)
            out[-1] = (x, max(y, b), left, flag)
    return out


def _gaps(interval, pieces):
    """Complement inside interval of a list of its subintervals."""
    lo, hi, left, right = interval
    for a, b, l, r in _merge(pieces):
        if a > lo or (a == lo and left and not l):
            yield lo, a, left, not l
        lo, left = b, not r
    if lo < hi or (lo == hi and left and right):
        yield lo, hi, left, right


def _project(rows):
    """Eliminate edge fraction t from c*t+a*R+b >= 0, retaining strict rows."""
    for c, a, b, strict in rows:
        if not c:
            yield a, b, strict
        elif c > 0:
            for d, p, q, flag in rows:
                if d < 0:
                    yield c*p-d*a, c*q-d*b, strict or flag


def _possible(interval, start, end, probe, record):
    """Levels admitting an earlier point on this edge, including its endpoints."""
    _, x, y = start
    _, z, w = end
    a, b = probe
    c, d = record
    # u_A=a*R+b, v_B=c*R+d. The only strict inequality is r_D < R-u_A.
    rows = [(1, 0, 0, False), (-1, 0, 1, False),
            (z-x, a+c-1, x+b+d, False), (x-z, 1-a, -x-b, True),
            (w-y, -a, y-b, False)]
    return _clip(interval, _project(rows))


def _branches(arm):
    ends = {j: k for k, (j, _, _) in enumerate(arm)}
    for low, high, branch in tandem._branches(arm, 0, 0):
        i, j, _, _, r, u, d, v, peak, *_ = branch
        slope = (v-u)/(d-r)
        yield low, high, (slope, u-slope*r), peak, ends[j]


def _failures(probe, record, band):
    """All violations with the second arm supplying the record."""
    failed = []
    record_branches = list(_branches(record))
    for low, high, u, _, stop in _branches(probe):
        for start, end, v, peak, _ in record_branches:
            lo, hi = max(start, low), min(end, high)
            if lo >= hi:
                continue
            interval = _clip((lo, hi, False, True),
                             [(F(1), -band[0], False), (F(-1), band[1], False),
                              (v[0], v[1]-peak, False)])
            if interval is None:
                continue
            feasible = []
            for i in range(stop):
                candidate = _possible(interval, probe[i], probe[i+1], u, v)
                if candidate is not None:
                    feasible.append(candidate)
            failed.extend(_gaps(interval, feasible))
    return _merge(failed)


def _hit(arm, radius):
    for low, high, branch in tandem._branches(arm, 0, 0):
        if low < radius <= high:
            t, _, h = tandem._hit(branch, radius)
            return dict(edge=list(branch[:2]), fraction=str(t), height=str(h),
                        peak=str(max(branch[-3], h)))
    raise ArithmeticError("missing first hit")


def _check(arms, band):
    result = dict(range=list(map(str, band)))
    for side, name in ((1, "upper"), (-1, "lower")):
        intervals = _failures(arms[-side], arms[side], band)
        result[name+"_record"] = [dict(left=str(a), right=str(b), left_closed=l,
                                       right_closed=r) for a, b, l, r in intervals]
        if intervals and "sample" not in result:
            a, b, *_ = intervals[0]
            level = (a+b)/2
            record = _hit(arms[side], level)
            response = _hit(arms[-side], level)
            upper = level-F(response["height"])
            result["sample"] = dict(level=str(level), record_arm=name, record=record,
                                    response=response, slab_left=str(upper-F(record["height"])),
                                    slab_right_excluded=str(upper))
    return result


def stagger(data, *, witness=False):
    path, scale, orientation = components._polygon(data, None)
    n = len(path)-1
    marks = data.get("tips")
    if (not isinstance(marks, list) or len(marks) != 2 or
            any(type(i) is not int or not 0 <= i < n for i in marks) or marks[0] == marks[1]):
        raise ValueError(f"tips must give two distinct vertex indices in 0..{n-1}")
    ranges = data.get("ranges")
    if not isinstance(ranges, list) or not ranges:
        raise ValueError("ranges must be a nonempty list")
    bands = []
    for pair in ranges:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError("each range needs two endpoints")
        a, b = map(search._number, pair)
        if not 0 < a <= b < 1:
            raise ValueError("each range must satisfy 0 < a <= b < 1")
        bands.append((a, b))
    p, q = marks
    arms = tips._arms(tips._normalize(path, p, q), p, q)
    results = []
    for tip in marks:
        if tip == q:
            arms = {k: [(i, 1-x, v) for i, x, v in reversed(arm)] for k, arm in arms.items()}
        sector = tips._sector(arms)
        rows = [_check(arms, band) for band in bands]
        results.append(dict(tip=tip, sector=sector, ranges=rows,
                            excluded=any("sample" in row for row in rows)))
    report = dict(status="Proof draft", test="A73", lemma="L96",
                  polygon_orientation=orientation, tips=results,
                  both_excluded=all(r["excluded"] for r in results))
    if witness and report["both_excluded"]:
        report["square"] = _square(path, scale, orientation, F(0))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true", help="seek an ordered square on success")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        report = stagger(data, witness=args.witness)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
