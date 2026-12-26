#!/usr/bin/env python3
"""L198. Decide the strict ordered pair test on both ends of a polygonal arc."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import cross, dot, sub
from itinerary import _at
from rootcuts import Poly, X, cuts


def _samples(events):
    """One rational in each open subinterval of (0,1) between event roots."""
    # Keep the Sturm calculations at degree four or below. Inserting a new
    # isolator only refines the older ones, preserving their strict separation.
    roots = []
    for p in dict.fromkeys(events):
        if len(p) <= 1:
            continue
        for root in cuts(p):
            while not root.lo or root.hi == 1:
                root.refine()
            for i, other in enumerate(roots):
                if (root.sign(X-other.lo) >= 0 and root.sign(X-other.hi) <= 0
                        and root.sign(other.p) == 0):
                    break  # Same algebraic root, including a rational point.
                while root.hi >= other.lo and other.hi >= root.lo:
                    root.refine()
                    other.refine()
                if root.hi < other.lo:
                    roots.insert(i, root)
                    break
            else:
                roots.append(root)
    previous = F(0)
    for root in roots:
        yield (previous+root.lo)/2
        previous = root.hi
    yield (previous+1)/2


def _events(rows, p, u, r2):
    """Changes to the feasible interval for s or the squared radii at its ends."""
    for a, b in rows:
        if not a:
            yield b
            continue
        yield a
        # At s = -b/a clear the positive denominator a^2.
        scaled = tuple(a*x-b*y for x, y in zip(p, u))
        yield dot(scaled, scaled)-a*a*r2
    for (a, b), (c, d) in combinations(rows, 2):
        yield a*d-b*c


def _interval(rows, t):
    """Intersect strict linear inequalities a(t)*s+b(t)>0 with 0<s<1."""
    lo, hi = F(0), F(1)
    for a, b in rows:
        m, c = a(t), b(t)
        if m > 0:
            lo = max(lo, -c/m)
        elif m < 0:
            hi = min(hi, -c/m)
        elif c <= 0:
            return None
    return (lo, hi) if lo < hi else None


def _pair(p, q, v, w, sign, same_edge):
    """Coordinates relative to the chosen end. S=p+s(q-p), R=v+t(w-v)."""
    # Each bilinear expression is a convex combination of its corner values.
    corners = [(a, b) for a in (p, q) for b in (v, w)]
    if (all(dot(a, b) >= 0 for a, b in corners) or
            all(sign*cross(a, b) <= 0 for a, b in corners)):
        return None
    u = sub(q, p)
    r = tuple(x+X*(y-x) for x, y in zip(v, w))
    r2 = dot(r, r)
    one = Poly([1])
    rows = [(one, Poly()), (-one, one),
            (sign*cross(u, r), sign*cross(p, r)), (-dot(u, r), -dot(p, r))]
    if same_edge:
        rows.append((-one, X))
    for t in _samples(_events(rows, p, u, r2)):
        interval = _interval(rows, t)
        if interval is None:
            continue
        lo, hi = interval

        def longer(s):
            z = tuple(x+s*y for x, y in zip(p, u))
            return dot(z, z) > r2(t)

        # Squared length is convex, so its supremum is at an endpoint.
        if not longer(lo) and not longer(hi):
            continue
        end = lo if longer(lo) else hi
        s = (lo+hi)/2
        while not longer(s):
            s = (s+end)/2
        return s, t
    return None


def _witness(poly, times, sign):
    anchor = _at(poly, times[0])
    offsets = [sub(_at(poly, z), anchor) for z in times]
    for i, (p, q) in enumerate(pairwise(offsets)):
        for j in range(i, len(times)-1):
            hit = _pair(p, q, offsets[j], offsets[j+1], sign, i == j)
            if hit is None:
                continue
            s, t = [times[k]+z*(times[k+1]-times[k]) for k, z in zip((i, j), hit)]
            x, y = (sub(_at(poly, z), anchor) for z in (s, t))
            det, scalar, excess = cross(x, y), dot(x, y), dot(x, x)-dot(y, y)
            if not (sign*times[0] < sign*s < sign*t < sign*times[-1] and
                    sign*det > 0 and scalar < 0 and excess > 0):
                raise ArithmeticError("invalid strict pair witness")
            return dict(clocks=[s, t], determinant=det, dot=scalar,
                        squared_length_difference=excess)
    return None


def check(data):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    arcs = data.get("arcs")
    if not isinstance(arcs, list) or not arcs:
        raise ValueError("supply a nonempty list of arcs")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    n = len(poly)-1
    rows = []
    for arc in arcs:
        if (not isinstance(arc, list) or len(arc) != 2 or
                any(type(v) not in (int, str) for v in arc)):
            raise ValueError("give two rational clocks per arc")
        a, b = (F(z) % n for z in arc)
        if a == b:
            raise ValueError("arc endpoints must be distinct modulo the period")
        if a > b:
            b += n
        times = [a, *(F(k) for k in range(int(a)+1, int(b)+1) if k < b), b]
        first = _witness(poly, times, 1)
        last = _witness(poly, times[::-1], -1)
        rows.append(dict(start=a, end=b, first=first, last=last,
                         neither_end=first is None and last is None))
    return dict(status="Proof draft", rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text())), default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as error:
        print(f"strictpair: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
