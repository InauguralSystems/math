"""Exact finite tests for squared-radius profiles."""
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


def check(data):
    if not isinstance(data, dict) or "burst" not in data:
        raise ValueError("Provide knots and burst")
    return burst(Profile(data["knots"]), data["burst"], data.get("extends_to_zero", False))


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
