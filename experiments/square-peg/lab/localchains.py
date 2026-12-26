#!/usr/bin/env python3
"""Proof draft. A31 §6 / L54. Chain inequalities with local vertical separation."""
import argparse
from fractions import Fraction as F
import json
from math import ceil
from pathlib import Path
import sys

from endpoint import point
from passages import extremes
from search import _number


def path(raw):
    if not isinstance(raw, (tuple, list)) or len(raw) < 2:
        raise ValueError("each path needs at least two points")
    return [point(p) for p in raw]


def differences(p, q, lo, hi):
    """Range of Y(q)-Y(p) for X(q)-X(p) in [lo, hi], or None for no pairs."""
    # Each segment pair maps affinely from a square. After imposing one
    # strip, all vertices still have one parameter on the square boundary.
    def values(a, b, left, right):
        start, end = min(x for x, _ in b), max(x for x, _ in b)
        for x, y in a:
            if x+left <= end and start <= x+right:
                for z in extremes(b, x+left, x+right):
                    yield z-y
    candidates = list(values(p, q, lo, hi))
    candidates.extend(-v for v in values(q, p, -hi, -lo))
    return [min(candidates), max(candidates)] if candidates else None


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected lower, upper, band and e")
    p, q = [path(data.get(name)) for name in ("lower", "upper")]
    a, b = point(data.get("band"))
    e = _number(data.get("e"))
    left, right = min(x for x, _ in q), max(x for x, _ in q)
    if e < 0 or not left < a < b < right:
        raise ValueError("require e >= 0 and a band strictly inside the upper projection")
    out = dict(test="A31 §6", lemma="L54", status="Proof draft", certified=False)
    if not min(p)[0] < left-e or not max(p)[0] > right+e:
        return dict(out, reason="the lower path needs more horizontal coverage")
    # Trim to a subpath connecting the two horizontal extremes if necessary.
    g, upper = differences(p, q, -e, e)
    out.update(g=g, G=upper)
    if g <= 0 or upper > b-a:
        return dict(out, reason="nonpositive local gap or insufficient band width")
    change = max(map(abs, differences(p, p, g, upper)))
    out.update(max_step_change=change)
    if change > e:
        return dict(out, reason="lower path fails the vertical change bound")
    mismatch = max(map(abs, differences(p, p, -2*e, 2*e)))

    def gap(s, t):
        bot = extremes(p, s-e, t+e)
        top = extremes(q, s, t)
        return [top[0]-bot[1], top[1]-bot[0]]

    steps = [ceil((a-left)/g), ceil((right-b)/g)]
    charges = [(n-1)*mismatch for n in steps]
    ends = [gap(left, left), gap(right, right)]
    mid = gap(a, b)
    high = mid[0]-max(end[1]+cost for end, cost in zip(ends, charges))
    low = min(end[0]-cost for end, cost in zip(ends, charges))-mid[1]
    out.update(steps=steps, mismatch=mismatch, charges=charges,
               end_gaps=ends, middle_gap=mid, high_margin=high, low_margin=low,
               certified=max(high, low) > 0)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        out = check(json.loads(raw, parse_float=F))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, default=str))
    return 0 if out["certified"] else 1


if __name__ == "__main__":
    sys.exit(main())
