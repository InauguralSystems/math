"""Check sufficient square conditions on polygonal paths, using rational arithmetic."""
import argparse
import json
import sys
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import pairwise


def number(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, float, F)):
        raise ValueError("Expected a rational number")
    return F(str(value))


def point(v):
    if not isinstance(v, (list, tuple)) or len(v) != 2:
        raise ValueError("Expected an [x,y] pair")
    return number(v[0]), number(v[1])


def sub(p, q):
    return p[0]-q[0], p[1]-q[1]


def dot(p, q):
    return p[0]*q[0] + p[1]*q[1]


def det(p, q):
    return p[0]*q[1] - p[1]*q[0]


def norm2(p):
    return dot(p, p)


def radii2(path):
    """Squared distances including the nearest interior point on each segment."""
    lo, hi = min(map(norm2, path)), max(map(norm2, path))
    for p, q in pairwise(path):
        v = sub(q, p)
        if 0 < -dot(p, v) < norm2(v):
            lo = min(lo, det(p, v)**2 / norm2(v))
    return lo, hi


def direction_cmp(p, q):
    # Order by angle in [0, 1) turns, with the positive real axis first.
    def lower(z):
        return z[1] < 0 or (z[1] == 0 and z[0] < 0)
    if lower(p) != lower(q):
        return 1 if lower(p) else -1
    d = det(p, q)
    return (d < 0) - (d > 0)


def angle_diff(high, low):
    a, p = high
    b, q = low
    # Subtract the fractional parts as a complex quotient up to positive scale.
    return a-b-int(direction_cmp(p, q) < 0), (dot(q, p), det(q, p))


def span(path):
    """Lift each segment along the shorter turn. The caller excludes zero."""
    key = cmp_to_key(direction_cmp)
    turns = 0
    lifted = [(turns, path[0])]
    for p, q in pairwise(path):
        if det(p, q) > 0 and direction_cmp(p, q) > 0:
            turns += 1
        elif det(p, q) < 0 and direction_cmp(p, q) < 0:
            turns -= 1
        lifted.append((turns, q))
    ordered = lambda entry: (entry[0], key(entry[1]))
    return angle_diff(max(lifted, key=ordered), min(lifted, key=ordered))


def twelfths(angle):
    """Floor of 12 times a lifted angle. No trigonometry or rounding."""
    n, (x, y) = angle
    quadrant = 0
    while x <= 0 or y < 0:
        if x == y == 0:
            raise ValueError("Undefined argument at the origin")
        x, y = y, -x
        quadrant += 1
    # In [0,90 degrees) compare slopes against 1/sqrt(3) and sqrt(3).
    return 12*n + 3*quadrant + int(3*y*y >= x*x) + int(y*y >= 3*x*x)


def check(data):
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    mode = data.get("mode", "winding")
    if mode not in ("winding", "transverse"):
        raise ValueError("Use winding or transverse mode")
    origin = point(data.get("origin", [0, 0]))
    r, d = number(data["r"]), number(data["d"])
    if not 0 < 10*d <= r:
        raise ValueError("Require 0 < d <= r/10")
    middle = ["P"] if mode == "winding" or "P" in data else ["P1", "P2"]
    if "P" in data and ("P1" in data or "P2" in data):
        raise ValueError("Supply P or the pair P1,P2")
    paths, rad, gaps, failed = {}, {}, {}, []

    def require(ok, message):
        if not ok:
            failed.append(message)

    for name in ["T", "Q", *middle]:
        if not isinstance(data[name], list) or len(data[name]) < 2:
            raise ValueError(f"{name} must contain at least two points")
        paths[name] = [sub(point(v), origin) for v in data[name]]
        rad[name] = radii2(paths[name])
    t, q = paths["T"], paths["Q"]
    boundaries = ((13*r/10)**2, (16*r/10)**2)
    require(rad["T"] == boundaries == tuple(sorted((norm2(t[0]), norm2(t[-1])))),
            "T must cross and stay within the full outer band")
    require(rad["Q"][1] <= (r/2)**2, "Q exceeds radius r/2")
    for name in middle:
        lo, hi = rad[name]
        require(r*r <= lo and hi <= (r+d)**2, name+" leaves the middle band")

    if mode == "winding":
        require(rad["Q"][0] >= (2*d)**2, "Q goes below radius 2d")
    else:
        # A sufficient, deliberately conservative check over all Y on T.
        # With X fixed, the determinant is affine on each segment of T.
        D = 2*r*d + d*d

        def side(x):
            vals = [2*det(y, x) for y in t]
            return 1 if min(vals) > D else -1 if max(vals) < -D else 0

        a, b = side(q[0]), side(q[-1])
        ordered = (len(middle) == 2 and
                   (rad["P1"][0] > rad["P2"][1] or rad["P2"][0] > rad["P1"][1]))
        require(a*b == -1 or (ordered and
                ((not norm2(q[0]) and b) or (not norm2(q[-1]) and a))),
                "Need opposite transverse signs, or an origin endpoint, "
                "ordered middle bands and one transverse sign")

    needs = dict.fromkeys(middle, 14)
    if mode == "winding":
        needs["Q"] = 8
    for name, minimum in needs.items():
        if not rad["T"][0] or not rad[name][0]:
            failed.append(f"Undefined angle for T or {name}")
            continue
        gap = twelfths(angle_diff(span(paths[name]), span(t)))
        gaps[name] = gap
        require(gap >= minimum, f"{name} needs {minimum}/12 turn excess over T")
    result = {"status": "inconclusive" if failed else "conditions_met",
              "mode": mode, "failed": failed,
              "floor_12_times_excess_turns": gaps,
              "squared_radius_ranges": {k: list(map(str, v)) for k, v in rad.items()}}
    if not failed:
        result["side_strictly_greater_than"] = str(29*r/50)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (ValueError, ZeroDivisionError, KeyError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return int(bool(result["failed"]))


if __name__ == "__main__":
    sys.exit(main())
