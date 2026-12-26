"""Exact lagged oscillation transport for a piecewise affine radial lift (L230)."""
import argparse
from bisect import bisect_left, bisect_right
from collections import deque
from fractions import Fraction as F
import json
from math import ceil, floor
from pathlib import Path
import sys

from radial import Profile, reflect
from search import _number


def parameters(r):
    r = _number(r)
    if r <= 4:
        raise ValueError("The final squared radius must exceed four times the scale")
    # ceil(log2 r) is the bit length of the largest integer strictly below r.
    n = 10 + (ceil(r) - 1).bit_length()
    d = (16*n - 1).bit_length()
    d += d % 2
    m = 1 << d
    h = F(1, 2000 * (1 << (d//2)))
    return n, m, d, h


def _peak(profile, window, h):
    """Leftmost maximum on the equal partition, with work bounded by knot count."""
    a, b = map(_number, window)
    count = ceil((b-a)/h)
    width = (b-a)/count
    candidates = {0, count-1}
    for knot in profile.u[bisect_left(profile.u, a):bisect_right(profile.u, b)]:
        pos = (knot-a)/width
        # Both pieces count at an exact seam. Adjacent pieces cover the ends
        # of every knot-free run, whose oscillations agree by affinity.
        lo, hi = ceil(pos)-1, floor(pos)
        candidates.update(i for i in (lo-1, lo, hi, hi+1) if 0 <= i < count)

    def piece(i):
        return a+i*width, a+(i+1)*width

    value, neg_index = max((profile.oscillation(piece(i)), -i) for i in candidates)
    total = profile.oscillation(window)
    if width > h or total > count*value:
        raise ArithmeticError("Invalid oscillation partition")
    return {"window": window, "window_oscillation": total, "pieces": count,
            "checked": len(candidates), "index": -neg_index,
            "interval": piece(-neg_index), "oscillation": value}


def transport(profile, scale, details=False):
    scale = _number(scale)
    if scale <= 0 or scale < profile.u[0]:
        raise ValueError("Use a positive scale covered by the profile")
    r = profile.u[-1]/scale
    n, m, d, h = parameters(r)
    p = Profile([[x/scale, y] for x, y in zip(profile.u, profile.turns)])
    left = _peak(p, (F(1), F("1.005")), h)
    right = _peak(p, (F("1.01"), F(3)), h)
    piece_bound = 4000 * (1 << (d//2))
    q = right["interval"][0] - left["interval"][1]
    if max(left["pieces"], right["pieces"]) > piece_bound or not F(1, 200) <= q <= 2:
        raise ArithmeticError("Invalid starting intervals")

    outer = p.oscillation((r/4, r))
    minimum = min(left["window_oscillation"], right["window_oscillation"])
    bound = piece_bound*(outer + 4*n)
    result = {"status": "inconclusive", "scale": scale, "R": r, "N": n, "M": m,
              "d": d, "h": h, "I": left, "J0": right, "outer_oscillation": outer,
              "initial_window_minimum": minimum, "maximum_if_square_free": bound}
    if details:
        result["steps"] = []

    anchor = left["interval"], left["oscillation"]
    recent = deque([(right["interval"], right["oscillation"])], maxlen=d+1)
    start = min(left["oscillation"], right["oscillation"])
    for k in range(n+1):
        j, osc_j = recent[-1]
        power = 1 << k
        # Check (6) and the profile domain, including the terminal interval.
        if not (power*q/2 <= j[0]-anchor[0][1] <= power*q
                and j[1]-j[0] <= power*3*h and j[1] <= r):
            raise ArithmeticError("Lagged gap, width or domain bound failed")
        if 4*j[0] >= r:
            if "violation" not in result and (start > osc_j+4*k or minimum > bound):
                raise ArithmeticError("Finite oscillation bound failed without a violation")
            return dict(result, step_count=k, terminal_interval=j,
                        terminal_oscillation=osc_j)
        if k == n:
            raise ArithmeticError("Did not reach the outer band within N steps")

        i, osc_i = anchor if k < d else recent[0]
        out = reflect(i, j)  # Checks strict separation and the squared width.
        if out[1] > r:
            raise ArithmeticError("Lagged reflection left the profile")
        value = p.oscillation(out)
        required = min(osc_i, osc_j)-4
        row = {"k": k, "I": i, "J": j, "output": out, "oscillation_I": osc_i,
               "oscillation_J": osc_j, "oscillation": value,
               "required_if_square_free": required}
        if details:
            result["steps"].append(row)
        if value < required and "violation" not in result:
            result.update(status="certified", violating_step=k+1, violation=row)
        recent.append((out, value))


def check(data, details=False):
    if not isinstance(data, dict) or not {"knots", "scale"} <= data.keys():
        raise ValueError("Provide knots and scale")
    return transport(Profile(data["knots"]), data["scale"], details)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Profile JSON file or - for stdin")
    parser.add_argument("--details", action="store_true", help="Include every reflection")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F), args.details)
    except (ValueError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))
    return int(result["status"] == "inconclusive")


if __name__ == "__main__":
    sys.exit(main())
