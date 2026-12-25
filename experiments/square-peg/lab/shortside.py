#!/usr/bin/env python3
"""Proof draft A106 / L129. Exact one-radius angular test on a Jordan polygon."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
import sys

from components import _cells, _polygon, _sample
from endpoint import cross, dot, sub
from forbidden import _dot_sign, _points
from halfturn import _sign, _value
from search import _number, _point


def _sector(ring, tip, cot, closed):
    """The widest pair of nonzero vertex rays determines the tight sector."""
    best = None
    for i, j in combinations((k for k in range(len(ring)-1) if k != tip), 2):
        u, v = ring[i], ring[j]
        d, c = dot(u, v), abs(cross(u, v))
        if d < 0 or (not d and not closed):
            return dict(valid=False, vertices=[i, j], reason="ray dot product outside the permitted range")
        if c:
            row = F(d, c), i, j
            if best is None or row < best:
                best = row
    maximum, i, j = best
    chosen = maximum if cot is None else cot
    result = dict(valid=chosen <= maximum, vertices=[i, j],
                  tight_cotangent=maximum, chosen_cotangent=chosen)
    if not result["valid"]:
        result["reason"] = "chosen sector is too narrow"
    return result


def _too_close(x, y, threshold):
    """dot(x,y) > threshold * |cross(x,y)|, in up to two quadratic fields."""
    def turn(p, t):
        return p[0]-t*p[1], p[1]+t*p[0]

    a, b, r = x
    return all(_dot_sign((turn(a, t), turn(b, t), r), y) > 0
               for t in (threshold, -threshold))


def _same_ray(x, p, v, lo, hi):
    """Intersection with the line of x, including a clipped segment interior."""
    a, b, r = x
    c, d = cross(a, v), cross(b, v)
    if not _sign(c, d, r):
        return None  # Either disjoint or collinear, handled at the ends.
    u, w = -cross(a, p), -cross(b, p)
    den = c*c-d*d*r  # r is zero or a rational nonsquare by halfturn._roots.
    h, s = F(u*c-w*d*r, den), F(w*c-u*d, den)
    if _sign(h, s, r) < 0 or _sign(1-h, -s, r) < 0:
        return None
    m, n = _value((dot(p, p), 2*dot(p, v), dot(v, v)), (h, s, r))
    if _sign(m-lo, n, r) >= 0 and _sign(hi-m, -n, r) >= 0:
        return h, s, r
    return None


def _angle(edges, q, hi, threshold, closed):
    # Since 2*delta >= alpha and no two rays are perpendicular, a clipped
    # segment with two passing ends must stay on one side of the fixed ray.
    lo = hi/5
    outer = list(_points(edges, hi))
    ends = outer+list(_points(edges, lo))
    ends.extend(((i, 0, 0, 0), (p, (0, 0), 0))
                for i, (p, _) in enumerate(edges) if lo <= dot(p, p) <= hi)
    for fixed, x in outer:
        first = fixed[0] < q

        for other, y in ends:
            if (other[0] < q) != first and _too_close(x, y, threshold):
                return dict(outer_arm="I" if first else "J",
                            X=fixed if first else other, Y=other if first else fixed)
        if closed and threshold == 1:
            # Passing ends at -45 and +45 degrees could straddle the ray.
            for j, (p, v) in enumerate(edges):
                if (j < q) != first:
                    t = _same_ray(x, p, v, lo, hi)
                    if t is not None:
                        other = (j, *t)
                        return dict(outer_arm="I" if first else "J",
                                    X=fixed if first else other, Y=other if first else fixed)
    return None


def _tip(poly, scale, k, q, radius, cot, closed):
    ring = [sub(p, poly[k]) for p in poly]
    sector = _sector(ring, k, cot, closed)
    result = dict(vertex=k, radius=radius, sector=sector, angle_pass=None, violation=None)
    if sector["valid"]:
        edges = [(p, sub(b, p)) for p, b in pairwise(ring)]
        threshold = 1+sector["chosen_cotangent"]
        violation = _angle(edges, q, (scale*radius)**2, threshold, closed)
        result.update(threshold_cotangent=threshold, angle_pass=violation is None,
                      violation=violation)
    return result


def _squares(poly, scale, q, radii, closed):
    """Inspect all square cells, using their relative interiors for open arms."""
    n = len(poly)-1
    samples, varying = {}, 0
    for indices, vertices, _ in _cells(poly, Counter()):
        mean = tuple((k+sum((v[j]-k) % n for v in vertices)/len(vertices)) % n
                     for j, k in enumerate(indices))

        def ordered(t):
            a, b, y, z = t
            if closed:
                return 0 <= a < b <= q <= y < (z or n) <= n and b < y
            return 0 < a < b < q < y < z < n

        if not ordered(mean):
            continue
        varying += len(vertices) > 1
        for clocks in [mean, *vertices]:
            if not ordered(clocks) or clocks in samples:
                continue
            raw = _sample(poly, scale, clocks)
            points = [_point(poly, int(t), t % 1, scale) for t in clocks]
            maxima = [max(sum((x-F(c, scale))**2 for x, c in zip(p, poly[k])) for p in points)
                      for k in (0, q)]
            samples[clocks] = dict(times=clocks, edges=[int(t) for t in clocks],
                                   fractions=[t % 1 for t in clocks], points=points,
                                   side_squared=F(raw["side_squared"]), max_squared=maxima,
                                   localized=all(m >= r*r for m, r in zip(maxima, radii)))
    hits = list(samples.values())
    found = any(w["localized"] for w in hits)
    return dict(order_exists=bool(hits), family_cells=varying,
                open_order_exists=any(0 < a < b < q < y < z < n for a, b, y, z in samples),
                finite_list_complete=not varying, witnesses=hits,
                localized_exists=True if found else None if varying else False)


def check(data, squares=False, closed=False):
    poly, scale, orientation = _polygon(data, None)
    n = len(poly)-1
    tips = data.get("tips")
    if (not isinstance(tips, list) or len(tips) != 2 or tips[0] == tips[1]
            or any(type(k) is not int or not 0 <= k < n for k in tips)):
        raise ValueError("tips must be two distinct vertex indices in [0,n)")
    p, q0 = tips
    step = 1 if orientation == "ccw" else -1
    order = [(p+step*i) % n for i in range(n)]
    q = order.index(q0)
    poly = [poly[k] for k in order+[p]]
    pq = sub(poly[q], poly[0])

    def pair(name):
        items = data.get(name)
        if not isinstance(items, list) or len(items) != 2:
            raise ValueError(f"give two rational values in {name}")
        return list(map(_number, items))

    radii = pair("radii")
    if any(r <= 0 or (r*scale)**2 >= dot(pq, pq) for r in radii):
        raise ValueError("each radius must be positive and strictly below the tip distance")
    cots = [None, None]
    if "cotangents" in data:
        cots = pair("cotangents")
        if min(cots) < 0:
            raise ValueError("sector cotangents must be nonnegative")
    tests = [_tip(poly, scale, k, q, radius, cot, closed)
             for k, radius, cot in zip((0, q), radii, cots)]
    verified = all(t["angle_pass"] is True for t in tests)
    report = dict(status="Proof draft", test="A106", lemma="L129", orientation=orientation,
                  vertex_order=order, closed=closed, normalized_tips=[0, q], tests=tests, verified=verified)
    if squares:
        direct = _squares(poly, scale, q, radii, closed)
        if verified and direct["localized_exists"] is False:
            raise ArithmeticError("angle test and exhaustive square search disagree")
        report["squares"] = direct
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon, tips, radii and optional cotangents in JSON, or -")
    parser.add_argument("--squares", action="store_true", help="also search for squares")
    parser.add_argument("--closed", action="store_true", help="allow right sectors and tip corners")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as src:
                data = json.load(src, parse_float=F)
        result = check(data, args.squares, args.closed)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, default=str, indent=2))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
