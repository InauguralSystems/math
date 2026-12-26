#!/usr/bin/env python3
"""Proof draft A93 / L116. Exact inverse fibers of both maps on a critical V."""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from itertools import product
import json
import sys


@total_ordering
@dataclass(frozen=True)
class Quad:
    """a + b sqrt(2), with rational coefficients."""
    a: Fraction
    b: Fraction = Fraction(0)

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __add__(self, z):
        return Quad(self.a + z.a, self.b + z.b)

    def __sub__(self, z):
        return self + (-z)

    def __mul__(self, z):
        return Quad(self.a*z.a + 2*self.b*z.b, self.a*z.b + self.b*z.a)

    def __truediv__(self, z):
        norm = z.a*z.a - 2*z.b*z.b
        return self * Quad(z.a/norm, -z.b/norm)

    def __lt__(self, z):
        a, b = self.a-z.a, self.b-z.b
        if (a < 0) == (b < 0):
            return a < 0
        return a < 0 if a*a > 2*b*b else b < 0

    def __abs__(self):
        return -self if self < ZERO else self


ZERO, ONE = Quad(Fraction(0)), Quad(Fraction(1))
C = Quad(Fraction(-1), Fraction(1))


def _number(value):
    parts = value if isinstance(value, list) else [value, 0]
    if len(parts) != 2 or not all(type(x) in (int, str, Fraction) for x in parts):
        raise ValueError("expected a rational or [a,b] for a + b sqrt(2)")
    try:
        return Quad(*(Fraction(x) for x in parts))
    except ZeroDivisionError:
        raise ValueError("zero denominator") from None


def _point(value):
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError("expected a point with two coordinates")
    return tuple(map(_number, value))


def _add(z, w):
    return z[0] + w[0], z[1] + w[1]


def _maps(pair, s):
    """F and G in coordinates centered on the V vertex."""
    u, v = pair
    y, Y = s*abs(u), s*abs(v)
    return (u+Y-y, y+u-v), (v+Y-y, Y+u-v)


def _fiber(z, s, inverse):
    """Return the extreme parameter pairs of the whole preimage in local coordinates."""
    q, t = z
    hits = set()
    for i, j in product((ONE, -ONE), repeat=2):
        a, b = i*s, j*s
        J = ONE + b - a + a*b
        if J == ZERO:
            # The only singular quadrant is u >= 0, v <= 0, at s = C.
            # The first coordinate is +/- C times the second there.
            if q == (-C if inverse else C)*t and t >= ZERO:
                r = t/(ONE+C)
                if inverse:
                    hits.update([(ZERO, -r), (t, ZERO)])
                else:
                    hits.update([(ZERO, -t), (r, ZERO)])
            continue
        if inverse:
            u, v = ((ONE-b)*q + (ONE+b)*t)/J, (q+a*t)/J
        else:
            u, v = (q+b*t)/J, ((ONE+a)*q - (ONE-a)*t)/J
        if i*u >= ZERO and j*v >= ZERO:
            hits.add((u, v))
    if len(hits) not in (1, 2) or (len(hits) == 2 and s != C):
        raise ArithmeticError("unexpected fiber")
    if any(_maps(p, s)[inverse] != z for p in hits):
        raise ArithmeticError("fiber reconstruction failed")
    return sorted(hits)


def _query(target, vertex, inverse, ns):
    h, k = vertex
    z = target[0]-h, target[1]-k
    ends = _fiber(z, C, inverse)

    def record(p, s):
        return dict(parameters=_add((h, h), p), other=_add(vertex, _maps(p, s)[not inverse]))

    result = dict(target=target, kind="segment" if len(ends) == 2 else "point",
                  endpoints=[record(p, C) for p in ends])
    if len(ends) == 1:
        return result

    # For a fixed singular target, the approximating inverses select the midpoint.
    t = z[1]

    def fixed(s):
        w = t/(ONE+ONE+C+s)
        return ((ONE+C)*w, -w) if inverse else (w, -(ONE+C)*w)

    mid = fixed(C)
    if _add(mid, mid) != _add(*ends) or _maps(mid, C)[inverse] != z:
        raise ArithmeticError("midpoint formula failed")
    result["fixed_input_limit"] = record(mid, C)
    trials = []
    for n in ns:
        s = C*Quad(Fraction(n-1, n))
        if _fiber(z, s, inverse) != [fixed(s)]:
            raise ArithmeticError("fixed input formula failed")
        moving = []
        for p in ends:
            query = _maps(p, s)[inverse]
            if _fiber(query, s, inverse) != [p]:
                raise ArithmeticError("perturbed input failed to recover the endpoint")
            moving.append(dict(target=_add(vertex, query), **record(p, s)))
        trials.append(dict(n=n, slope=s, fixed_input=record(fixed(s), s),
                           moving_inputs=moving))
    result["approximants"] = trials
    return result


def _step(raw, vertex, ns):
    """A93 §4. Select a solution for a directed increment of G."""
    if not isinstance(raw, dict):
        raise ValueError("each step must specify base, d and e")
    h = vertex[0]
    x, X = _point(raw.get("base"))
    base = x-h, X-h
    d, e = _number(raw.get("d")), _number(raw.get("e"))
    if d <= ZERO or abs(e) > C:
        raise ValueError("a step needs d > 0 and |e| <= sqrt(2)-1")

    def target(scale):
        return _add(_maps(base, scale*C)[1], (d*scale*e, d))

    def compare(pair, s):
        u, v = _maps(pair, s)[0]
        U, V = _maps(base, s)[0]
        dx, dy = u-U, v-V
        good = dx >= ZERO and dy >= (ONE-s)/(ONE+s)*dx
        return dict(parameters=_add((h, h), pair), delta=(dx, dy), passes=good)

    ends = _fiber(target(ONE), C, True)
    tests = [compare(p, C) for p in ends]
    # Select the largest first parameter in the G fiber, including ties in the level.
    floor = (ONE/(ONE+C)-C)*d
    if not tests[-1]["passes"] or tests[-1]["delta"][0] < floor:
        raise ArithmeticError("right endpoint failed the comparison")
    result = dict(target=_add(vertex, target(ONE)), endpoints=tests, horizontal_floor=floor)
    if len(ends) == 2:
        mid = tuple(w/(ONE+ONE) for w in _add(*ends))
        result["fixed_input_limit"] = compare(mid, C)
    trials = []
    for n in ns:
        scale = Quad(Fraction(n-1, n))
        s = scale*C
        pair, = _fiber(target(scale), s, True)
        trial = compare(pair, s)
        if not trial["passes"] or trial["delta"][0] <= ZERO:
            raise ArithmeticError("strict approximation failed the comparison")
        trials.append(dict(n=n, target=_add(vertex, target(scale)), **trial))
    result["approximants"] = trials
    return result


def check(data):
    if not isinstance(data, dict) or not any(k in data for k in ("forward", "inverse", "steps")):
        raise ValueError("expected forward, inverse or steps")
    vertex = _point(data.get("vertex", [0, 0]))
    ns = data.get("n", [])
    if not isinstance(ns, list) or not all(type(n) is int and n >= 1 for n in ns):
        raise ValueError("n must be a list of positive integers")
    result = dict(status="Proof draft", test="A93", lemma="L116", vertex=vertex, slope=C)
    for key in ("forward", "inverse"):
        queries = data.get(key, [])
        if not isinstance(queries, list):
            raise ValueError("queries must be arrays")
        result[key] = [_query(_point(z), vertex, key == "inverse", ns) for z in queries]
    steps = data.get("steps", [])
    if not isinstance(steps, list):
        raise ValueError("steps must be an array")
    result["steps"] = [_step(raw, vertex, ns) for raw in steps]
    return result


def _encode(value):
    if isinstance(value, Quad):
        return [str(value.a), str(value.b)]
    raise TypeError("cannot encode value")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=Fraction)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=Fraction)
        result = check(data)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, default=_encode))


if __name__ == "__main__":
    main()
