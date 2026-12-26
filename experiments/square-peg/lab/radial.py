"""Exact finite tests for squared-radius profiles and interval propagation."""
import argparse
from bisect import bisect_right
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from search import _number


def pair(item):
    if not isinstance(item, (list, tuple)) or len(item) != 2:
        raise ValueError("Expected a pair of rational numbers")
    return tuple(map(_number, item))


class Profile:
    """Interpolate real turns, linearly in squared radius."""

    def __init__(self, knots):
        if not isinstance(knots, list) or len(knots) < 2:
            raise ValueError("Supply a list of at least two [squared radius, turns] pairs")
        self.u, self.turns = zip(*map(pair, knots))
        if self.u[0] < 0 or any(x >= y for x,y in zip(self.u, self.u[1:])):
            raise ValueError("Squared radii must be nonnegative and strictly increasing")

    def at(self, point):
        if not self.u[0] <= point <= self.u[-1]:
            raise ValueError("Outside the profile")
        j = min(bisect_right(self.u, point), len(self.u)-1)
        ratio = (point-self.u[j-1])/(self.u[j]-self.u[j-1])
        return self.turns[j-1]+ratio*(self.turns[j]-self.turns[j-1])

    def oscillation(self, interval):
        a, b = interval
        if not 0 < a < b:
            raise ValueError("Use positive squared radii in increasing order")
        values = [self.at(a), self.at(b)]
        values.extend(self.turns[bisect_right(self.u, a):bisect_right(self.u, b)])
        return max(values)-min(values)


def burst(profile, window, extends_to_zero=False):
    a,b = pair(window)
    if not 0 < a < b <= F(101,100)*a:
        raise ValueError("The burst window needs 0 < a < b <= 1.01 a")
    if profile.u[0] and extends_to_zero is not True:
        raise ValueError("A9 needs a radial arm to zero. Start knots at zero or declare extends_to_zero")
    h = profile.oscillation((a,b))
    k = profile.oscillation((b,2*b))
    return {"test": "A9", "status": "certified" if h >= 4*k+18 else "inconclusive",
            "middle": (a,b), "outer": (b,2*b), "H": h, "K": k,
            "H_required": 4*k+18, "requires_extension": bool(profile.u[0])}


def reflect(i, j):
    """Equation (2) of A10, with a sufficient width check using the extrema."""
    a,b = i
    c,d = j
    if not 0 < a < b < c < d:
        raise ValueError("Need two strictly separated positive intervals I < J")
    low, high = 2*c-b, 2*d-a
    if (d-c)**2 >= a*low:
        raise ValueError("Width exceeds the certified angular range")
    return low,high


def chain(i, j, limit, block_size):
    """Exact check at each application. Stop after reaching [limit/4, limit]."""
    if type(block_size) is not int or block_size < 1:
        raise ValueError("block_size must be a positive integer")
    if not 0 < i[0] < i[1] < j[0] < j[1] <= limit:
        raise ValueError("Need positive separated intervals inside the domain")
    if 4*j[0] >= limit:
        return
    while True:
        for step in range(block_size):
            out = reflect(i, j)
            if out[1] > limit:
                raise ValueError("Next interval would exceed the profile")
            yield i, j, out
            if 4*out[0] >= limit:
                return
            last, j = j, out
        i = last


def transport(profile, intervals, block_size):
    if not isinstance(intervals, (list,tuple)) or len(intervals) != 2:
        raise ValueError("Provide two squared-radius intervals")
    left, right = map(pair, intervals)
    start = min(profile.oscillation(left), profile.oscillation(right))
    rows = []
    result = {"test":"A10", "status":"inconclusive", "initial_minimum":start,
              "steps":rows}
    for i,j,out in chain(left, right, profile.u[-1], block_size):
        bound = min(profile.oscillation(i), profile.oscillation(j))-4
        value = profile.oscillation(out)
        rows.append({"I":i, "J":j, "output":out, "oscillation":value,
                     "required_if_square_free":bound})
        if value < bound:
            return dict(result, status="certified", violating_step=len(rows))
    return dict(result, reason="no violated inequality")


def check(data):
    if not isinstance(data, dict) or ("burst" in data) == ("pair" in data):
        raise ValueError("Provide knots and exactly one of burst or pair")
    profile = Profile(data["knots"])
    if "burst" in data:
        return burst(profile, data["burst"], data.get("extends_to_zero", False))
    return transport(profile, data["pair"], data.get("block_size", 4))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Profile JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F))
    except (KeyError, ValueError, OSError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))
    return int(result["status"] == "inconclusive")


if __name__ == "__main__":
    sys.exit(main())
