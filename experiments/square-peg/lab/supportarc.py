#!/usr/bin/env python3
"""Proof draft A61 / L84. Convex feasibility for each nonsupport arc."""
import argparse
from fractions import Fraction as F
from itertools import product
import json
import sys

import components


CASES = ("adjacent_plus", "adjacent_minus", "opposite")


def _hull(points):
    """Counterclockwise extreme vertices, omitting collinear subdivisions."""
    ordered = sorted(set(points))

    def chain(seq):
        stack = []
        for p in seq:
            while len(stack) >= 2 and components._turn(stack[-2], stack[-1], p) <= 0:
                stack.pop()
            stack.append(p)
        return stack[:-1]

    return chain(ordered) + chain(reversed(ordered))


def _lines(hull):
    """Closed left half-planes in the form a*x+b*y+c >= 0."""
    for (x, y), (u, v) in zip(hull, hull[1:]+hull[:1]):
        yield y-v, u-x, x*v-y*u
    if len(hull) == 2:
        # The two opposite edge inequalities impose collinearity.
        for (x, y), (u, v) in (hull, hull[::-1]):
            yield u-x, v-y, (x-u)*x+(y-v)*y


def _at(row, z):
    a, b, c = row
    return a*z[0]+b*z[1]+c


def _corners(t, e, case):
    x, y = t
    u, v = e
    j, k = v-y, x-u  # positive quarter-turn of T-E
    if case == "opposite":
        return ((x+u+j)/2, (y+v+k)/2), ((x+u-j)/2, (y+v-k)/2)
    sign = 1 if case == "adjacent_plus" else -1
    return (x+sign*j, y+sign*k), (u+sign*j, v+sign*k)


def _constraints(k, p, t, case):
    """Substitute a variable E into the constraints for E, U, V."""
    for index, line in enumerate(_lines(p)):
        yield ("E", index), line
    # Three probes recover the affine coefficients exactly.
    values = [_corners(t, e, case) for e in ((0, 0), (1, 0), (0, 1))]
    for label, (origin, ex, ey) in zip(("U", "V"), zip(*values)):
        for index, line in enumerate(_lines(k)):
            c = _at(line, origin)
            yield (label, index), (_at(line, ex)-c, _at(line, ey)-c, c)


def _eliminate_x(rows):
    """Yield y-only half-lines and their nonnegative source multipliers."""
    pos = [i for i, (a, _, _) in enumerate(rows) if a > 0]
    neg = [i for i, (a, _, _) in enumerate(rows) if a < 0]
    for i, (a, b, c) in enumerate(rows):
        if not a:
            yield b, c, {i: F(1)}
    for i, j in product(pos, neg):
        a, b, c = rows[i]
        d, e, f = rows[j]
        yield a*e-d*b, a*f-d*c, {i: -d, j: a}


def _solve(rows):
    """Return an exact feasible point or weights giving the inequality -1 >= 0."""
    lower = upper = None
    for b, c, weights in _eliminate_x(rows):
        if not b:
            if c < 0:
                return None, {i: w/(-c) for i, w in weights.items()}
            continue
        bound = -c/b
        if b > 0 and (lower is None or bound > lower[0]):
            lower = bound, {i: w/b for i, w in weights.items()}
        if b < 0 and (upper is None or bound < upper[0]):
            upper = bound, {i: w/(-b) for i, w in weights.items()}
        if lower and upper and lower[0] > upper[0]:
            gap = lower[0]-upper[0]
            weights = {}
            for _, source in (lower, upper):
                for i, w in source.items():
                    weights[i] = weights.get(i, 0)+w/gap
            return None, weights

    # The constraints include the bounded polygon P.
    y = (lower[0]+upper[0])/2
    lo = max(-(b*y+c)/a for a, b, c in rows if a > 0)
    hi = min(-(b*y+c)/a for a, b, c in rows if a < 0)
    return ((lo+hi)/2, y), None


def _strings(values):
    return list(map(str, values))


def _test(k, p, case):
    samples = []
    for it, t in enumerate(k):
        sources, rows = zip(*_constraints(k, p, t, case))
        e, weights = _solve(rows)
        if weights is not None:
            check = [sum(w*rows[i][j] for i, w in weights.items()) for j in range(3)]
            if check != [0, 0, -1] or min(weights.values()) <= 0:
                raise ArithmeticError("invalid infeasibility certificate")
            certificate = [dict(point=sources[i][0], edge=sources[i][1],
                                coefficients=_strings(rows[i]), weight=str(w))
                           for i, w in sorted(weights.items())]
            return dict(feasible=False, obstructed_vertex=it, T=_strings(t),
                        certificate=certificate)
        if any(_at(row, e) < 0 for row in rows):
            raise ArithmeticError("invalid feasibility witness")
        u, v = _corners(t, e, case)
        samples.append(dict(T=_strings(t), E=_strings(e), U=_strings(u), V=_strings(v)))
    return dict(feasible=True, witnesses=samples)


def supportarc(data):
    """Check the three completions on the closure of every nonsupport arc."""
    path, scale, orientation = components._polygon(data, None)
    polygon = [tuple(F(x, scale) for x in z) for z in path[:-1]]
    k = _hull(polygon)
    faces = list(_lines(k))
    contacts = [{j for j, line in enumerate(faces) if not _at(line, z)}
                for z in polygon]
    marks = [i for i, incident in enumerate(contacts) if incident]
    n = len(polygon)
    arcs, survivors = [], []
    for a, b in zip(marks, marks[1:]+[marks[0]+n]):
        if b == a+1 and contacts[a] & contacts[b % n]:
            continue  # entire edge lies on a supporting line
        indices = [i % n for i in range(a, b+1)]
        p = _hull(polygon[i] for i in indices)
        tests = {case: _test(k, p, case) for case in CASES}
        for case, result in tests.items():
            if result["feasible"]:
                survivors.append(dict(arc=len(arcs), case=case))
        arcs.append(dict(indices=indices, P=list(map(_strings, p)), tests=tests))
    return dict(status="Proof draft", test="A61", lemma="L84",
                polygon_orientation=orientation, K=list(map(_strings, k)),
                support_vertices=marks, arcs=arcs, survivors=survivors,
                all_excluded=not survivors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for standard input")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        report = supportarc(data)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
