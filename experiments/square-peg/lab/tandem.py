#!/usr/bin/env python3
"""Proof draft A70 / L93. Simultaneous prefix tests over intervals of cut levels."""
import argparse
from fractions import Fraction as F
import json
import sys

import components
import search
import tips
from sectors import _square


def _branches(arm, cut, support):
    """On each (low,high] the first hit is in the indicated oriented edge."""
    high = peak = slope = tilted = F(0)
    for (i, r, u), (j, d, v) in zip(arm, arm[1:]):
        peak = max(peak, u)
        if r:
            slope = max(slope, u/r)
        tilted = max(tilted, u-support*r)
        a, b = r-cut*u, d-cut*v
        if b <= high:
            continue
        yield high, b, (i, j, a, b, r, u, d, v, peak, slope, tilted)
        high = b


def _hit(branch, t):
    i, j, a, b, r, u, d, v, *_ = branch
    f = (t-a)/(b-a)
    return f, r+f*(d-r), u+f*(v-u)


def _tests(cut, support):
    yield "reversal"
    if cut == support == 0:
        yield "horizontal"
    if cut == support == 1:
        yield "peaks"


def _margins(branch, t, cut, support):
    """An arm satisfies a test iff all its affine margins are strictly positive."""
    _, r, u = _hit(branch, t)
    peak, slope, tilted = branch[-3:]
    m = tilted+support*r-(1+cut+support)*u
    rows = {"reversal": (m,)}
    if cut == support == 0:
        rows["horizontal"] = m, slope*r-(1+slope)*u
    if cut == support == 1:
        rows["peaks"] = t-2*peak, t-2*u
    return rows


def _failures(arm, cut, support, band):
    """Union of intervals on which this arm fails each strict comparison."""
    rows = {key: [] for key in _tests(cut, support)}
    for low, high, branch in _branches(arm, cut, support):
        left, right = max(band[0], low), min(band[1], high)
        if left > right or right <= low:
            continue
        lrow = _margins(branch, left, cut, support)
        rrow = _margins(branch, right, cut, support)
        for key in rows:
            for x, y in zip(lrow[key], rrow[key]):
                if min(x, y) > 0:
                    continue
                a, b = left, right
                if x > 0:
                    a += x*(right-left)/(x-y)
                if y > 0:
                    b -= y*(right-left)/(y-x)
                if b > low:
                    rows[key].append((a, b, a > low))
    return {key: _merge(values) for key, values in rows.items()}


def _merge(intervals):
    """Each interval has a closed right end and a flag for the left end."""
    result = []
    for a, b, closed in sorted(intervals):
        if not result or a > result[-1][1]:
            result.append((a, b, closed))
        else:
            x, y, flag = result[-1]
            result[-1] = (x, max(y, b), flag or (a == x and closed))
    return result


def _joint(left, right):
    i = j = 0
    while i < len(left) and j < len(right):
        x, y, c = left[i]
        z, w, d = right[j]
        a, b = max(x, z), min(y, w)
        closed = (a > x or c) and (a > z or d)
        if a < b or (a == b and closed):
            yield a, b, closed
        if y <= w:
            i += 1
        if w <= y:
            j += 1


def _report(arm, cut, support, t):
    for low, high, branch in _branches(arm, cut, support):
        if low < t <= high:
            f, r, u = _hit(branch, t)
            peak, slope, tilted = branch[-3:]
            return dict(edge=list(branch[:2]), fraction=str(f), r=str(r), height=str(u),
                        peak=str(max(peak, u)), slope_bound=str(max(slope, u/r)),
                        reversal=str(max(F(0), tilted-u+support*r)),
                        threshold=str((cut+support)*u))
    raise ArithmeticError("missing first hit")


def _cut(arms, raw):
    band = raw.get("range") if isinstance(raw, dict) else None
    if not isinstance(band, list) or len(band) != 2:
        raise ValueError("each cut needs range [a,b]")
    a, b = map(search._number, band)
    lam = search._number(raw.get("lambda", 0))
    mu = search._number(raw.get("mu", 0))
    if not 0 < a <= b < 1 or min(lam, mu) < 0:
        raise ValueError("require 0 < a <= b < 1 and nonnegative tilts")
    upper = _failures(arms[1], mu, lam, (a, b))
    lower = _failures(arms[-1], lam, mu, (a, b))
    failures = {}
    for key in upper:
        intervals = list(_joint(upper[key], lower[key]))
        if not intervals:
            failures[key] = []
            continue
        failures[key] = [dict(left=str(x), right=str(y), left_closed=flag)
                         for x, y, flag in intervals]
    result = {"range": [str(a), str(b)], "lambda": str(lam), "mu": str(mu),
              "failures": failures}
    for key, spans in failures.items():
        if spans:
            t = (F(spans[0]["left"])+F(spans[0]["right"]))/2
            result["sample"] = dict(test=key, level=str(t),
                                    upper=_report(arms[1], mu, lam, t),
                                    lower=_report(arms[-1], lam, mu, t))
            break
    return result


def tandem(data, *, witness=False):
    path, scale, orientation = components._polygon(data, None)
    marks = data.get("tips")
    n = len(path)-1
    if (not isinstance(marks, list) or len(marks) != 2 or
            any(type(i) is not int or not 0 <= i < n for i in marks) or marks[0] == marks[1]):
        raise ValueError(f"tips must give two distinct vertex indices in 0..{n-1}")
    cuts = data.get("cuts")
    if not isinstance(cuts, list) or not cuts:
        raise ValueError("cuts must be a nonempty list")
    p, q = marks
    arms = tips._arms(tips._normalize(path, p, q), p, q)
    results = []
    for tip in marks:
        if tip == q:
            arms = {k: [(i, 1-x, v) for i, x, v in reversed(arm)] for k, arm in arms.items()}
        sector = tips._sector(arms)
        rows = [_cut(arms, c) for c in cuts]
        results.append(dict(tip=tip, sector=sector, cuts=rows,
                            excluded=any("sample" in row for row in rows)))
    report = dict(status="Proof draft", test="A70", lemma="L93",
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
        report = tandem(data, witness=args.witness)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
