#!/usr/bin/env python3
"""Proof draft A60 / L83. Both chronological triangle orders and actual interior."""
import argparse
from bisect import bisect_right
from fractions import Fraction as F
from itertools import pairwise, permutations, product
import json
from math import lcm, prod
import sys

from crosscuts import path, shoelace, simple_loop
from endpoint import cross, direct_winding, dot, sub
from search import _number, _reduce, _term, search
from suffix import _at, _hits
from variation import lerp, restrict


UNIT = dict(A=(0, 0), B=(1, 0), C=(1, 1), D=(0, 1))
# Each pair specifies a retained gap P->Q and its complementary arc Q->R->P.
# Within each chord, positive chronological ABD comes first.
MODES = {"AB": (("x", "BDA"), ("z'", "ADB")),
         "AD": (("z", "ABD"), ("x'", "DBA")),
         "BD": (("y", "DAB"), ("y'", "BAD"))}


def _corners(ring, start, span, arc):
    """Apply the direct similarity taking unit Q,P to the two arc endpoints."""
    q, r, p = arc
    a, b = _at(ring, start), _at(ring, start+span)
    u, (dx, dy) = sub(UNIT[p], UNIT[q]), sub(b, a)
    result = {q: a, p: b}
    for key in (r, "C"):
        v = sub(UNIT[key], UNIT[q])
        real, imag = F(dot(u, v), dot(u, u)), F(cross(u, v), dot(u, u))
        result[key] = a[0]+real*dx-imag*dy, a[1]+real*dy+imag*dx
    return result


def _intervals(n, span):
    knots = {F(j) for j in range(n+1)}
    knots.update(j-span for j in range(1, 2*n) if 0 < j-span < n)
    return pairwise(sorted(knots))


def _groups(ring, n, span, arc):
    """Knot lists of all contacts in the lifted (Q time, R time) cylinder."""
    segments = set()
    for xs in _intervals(n, span):
        targets = [_corners(ring, x, span, arc)[arc[1]] for x in xs]
        segments.update(_hits(ring, xs, targets, xs, [x+span for x in xs]))

    groups = []
    for point in sorted({p for edge in segments for p in edge}):
        if not groups or (groups[-1][-1], point) not in segments:
            groups.append([])
        groups[-1].append(point)
    if len(groups) > 1 and groups[0][0][0] == 0 and groups[-1][-1][0] == n:
        last = groups.pop()
        if len(last) > 1:
            first = groups.pop(0)
            groups.append(last+[(s+n, t+n) for s, t in first[1:]])
    return groups


def _distance_winding(ring, n, span, chord, orders):
    """Read the two signed-distance signs along the moving chord.

    Split at every endpoint of every zero component, including isolated
    contacts. Between events the sign pair is constant. Sampling each event
    and each intervening interval suffices, even on collinear overlaps.
    """
    third, = set("ABD")-set(chord)
    arc = chord[0]+third+chord[1]
    pair = third+"C"
    events = {F(0), F(n)}
    starts, ends = {k: [] for k in pair}, {k: [] for k in pair}
    for xs in _intervals(n, span):
        corners = [_corners(ring, t, span, arc) for t in xs]
        for k in pair:
            targets = [v[k] for v in corners]
            for (u, _), (v, _) in _hits(ring, xs, targets, [F(0)]*2, [F(n)]*2):
                events.update((u, v))
                # Different trace edges can only meet at their common vertex.
                # Accumulate the closed time intervals in start-time order below.
                starts[k].append((u, v))
    for k in pair:
        intervals = sorted(starts[k])
        starts[k] = []
        for u, v in intervals:
            starts[k].append(u)
            ends[k].append(max(v, ends[k][-1]) if ends[k] else v)
    signs = []
    for left, right in pairwise(sorted(events)):
        for s in (left, (left+right)/2):
            corner = _corners(ring, s, span, arc)
            value = []
            for key in pair:
                i = bisect_right(starts[key], s)-1
                on_curve = i >= 0 and s <= ends[key][i]
                value.append(0 if on_curve else 1 if direct_winding(ring[:n], corner[key]) else -1)
            signs.append(tuple(value))
    winding = None if (0, 0) in signs else direct_winding(signs, (0, 0))
    values = [orders[name]["interior_degree"] for name, _ in MODES[chord]]
    expected = None if None in values else -sum(values)
    if winding != expected:
        raise ArithmeticError("signed-distance winding disagrees with the two interior degrees")
    return dict(pair=pair, winding=winding)


def _degrees(ring, n, span, arc, groups):
    if not groups:
        return []
    if groups[0][-1][0]-groups[0][0][0] == n:
        return [0]
    windings = []
    for j, group in enumerate(groups):
        left = group[-1][0]
        right = groups[(j+1) % len(groups)][0][0]+(n if j+1 == len(groups) else 0)
        if left >= right:
            raise ArithmeticError("overlapping contact components")
        s = ((left+right)/2) % n
        target = _corners(ring, s, span, arc)[arc[1]]
        points = [v for _, v in restrict(ring, [s, s+span])]
        windings.append(direct_winding(points, target))
    return [w-windings[i-1] for i, w in enumerate(windings)]


def _chronology(times):
    return "A"+"".join(sorted("BCD", key=lambda k: (times[k]-times["A"]) % 1))


def _square(ring, n, span, arc, group):
    """A witness anywhere on this graph, with C anywhere on the full lap."""
    for left, right in pairwise(group if len(group) > 1 else group*2):
        xs = [left[0], right[0]]
        targets = [_corners(ring, s, span, arc)["C"] for s in xs]
        for (s, z), _ in _hits(ring, xs, targets, xs, [t+n for t in xs]):
            t = left[1] if xs[0] == xs[1] else lerp(left, right, (s-xs[0])/(xs[1]-xs[0]))[1]
            times = dict(zip(arc, (s/n, t/n, (s+span)/n)), C=z/n)
            return dict(order=_chronology(times), times=times, vertices=_corners(ring, s, span, arc))
    return None


def _order(ring, n, chord, gap, name, arc):
    retained = arc[-1]+arc[0]
    threshold = gap if retained == chord else 1-gap
    span = n*(1-threshold)
    groups = _groups(ring, n, span, arc)
    degrees = _degrees(ring, n, span, arc, groups)
    contacts = []
    for group, degree in zip(groups, degrees, strict=True):
        s, t = group[0]
        sample = _corners(ring, s, span, arc)
        if not s < t < s+span or _at(ring, t) != sample[arc[1]]:
            raise ArithmeticError("invalid triangle contact")
        square = _square(ring, n, span, arc, group)
        inside = None if square else bool(direct_winding(ring[:n], sample["C"]))
        contacts.append(dict(time_pairs=[[u/n, v/n] for u, v in group],
                             sample_times=dict(zip(arc, (s/n, t/n, (s+span)/n))),
                             vertices=sample, signed_degree=degree,
                             c_inside=inside, boundary_square=square))
    if sum(degrees):
        raise ArithmeticError("unrestricted contact degree must vanish")
    blocked = any(c["boundary_square"] for c in contacts)
    signed = None if blocked else sum(c["signed_degree"] for c in contacts if c["c_inside"])
    return dict(name=name, order="ABD" if arc in ("ABD", "BDA", "DAB") else "ADB",
                retained=retained, threshold=threshold, complement_order=arc,
                status="square_at_gap" if blocked else "computed", contacts=contacts,
                interior_degree=signed, parity=None if blocked else signed % 2)


def _sign(order):
    return (-1)**sum(x > y for i, x in enumerate(order) for y in order[i+1:])


def _det_sign(matrix):
    value = sum(_sign(p)*prod(matrix[i][j] for i, j in enumerate(p))
                for p in permutations(range(4)))
    return int(value > 0)-int(value < 0)


def _multiplicity(polygon, row):
    """Signed local degree in X,Y,Z,W time order, including polygon vertices.

    On each of up to 16 incident cones take the four columns of the linear
    residual. At a vertex both columns point away from that vertex and the
    corresponding coordinate is constrained to be nonnegative.
    """
    n = len(polygon)
    options = []
    for key, i, t in zip("XYZW", row["segments"], row["parameters"], strict=True):
        if 0 < F(t) < 1:
            directions = [sub(polygon[(i+1) % n], polygon[i])]
        else:
            j = (i+int(F(t))) % n
            directions = [sub(polygon[(j+k) % n], polygon[j]) for k in (-1, 1)]
        options.append([_term(key, v) for v in directions])
    scale = lcm(*(x.denominator for choices in options for col in choices for x in col))
    cones = []
    for branch in product(*(range(len(c)) for c in options)):
        cols = [choices[j] for choices, j in zip(options, branch)]
        matrix = [[int(x*scale) for x in line] for line in zip(*cols)]
        # The backward ray at a vertex reverses its forward time coordinate.
        reverse = sum(len(c) == 2 and j == 0 for c, j in zip(options, branch))
        cones.append((matrix, (-1)**reverse*_det_sign(matrix)))
    if len(cones) == 1:
        if not cones[0][1]:
            raise ArithmeticError("a square strictly inside four edges is not isolated")
        return cones[0][1]
    # Each rank-deficient span or zero-coordinate condition rules out
    # at most three values of j on this moment curve.
    for j in range(1, 12*len(cones)+2):
        count = 0
        for matrix, degree in cones:
            rows, pivots = _reduce([r+[j**k] for k, r in enumerate(matrix)])
            if rows is None:
                continue
            if len(pivots) < 4 or any(r[4] == 0 for r in rows):
                break
            if all(len(options[i]) == 1 or r[i]*r[4] > 0 for i, r in enumerate(rows)):
                count += degree
        else:
            return count
    raise ArithmeticError("could not choose a generic local target")


def _catalog(polygon):
    report = search(dict(polygon=polygon))
    n = len(polygon)
    labels = []
    for i, square in enumerate(report["squares"]):
        clocks = {k: ((edge+F(t))/n) % 1 for k, edge, t in
                  zip("XYZW", square["segments"], square["parameters"], strict=True)}
        degree = _multiplicity(polygon, square) if report["finite_list_complete"] else None
        for j in range(4):
            # Positive geometric order in search.py is X,W,Y,Z.
            keys = "XWYZ"[j:]+"XWYZ"[:j]
            times = {k: clocks[v] for k, v in zip("ABCD", keys)}
            labels.append(dict(square=i, keys=keys, times=times,
                               order=_chronology(times), raw_degree=degree))
    return labels, report["finite_list_complete"]


def _comparison(labels, complete, result):
    p, q = result["retained"]
    coordinates = result["complement_order"]+"C"
    matches = []
    at_gap = False
    for row in labels:
        if row["order"].replace("C", "") != result["order"]:
            continue
        retained_gap = (row["times"][q]-row["times"][p]) % 1
        if retained_gap > result["threshold"]:
            keys, times = row["keys"], row["times"]
            perm = ["XYZW".index(keys["ABCD".index(k)]) for k in coordinates]
            signed = _sign(perm)*row["raw_degree"] if complete else None
            matches.append(dict(square=row["square"], first=keys[0], times=times,
                                order=row["order"], retained_gap=retained_gap,
                                local_degree=signed, local_parity=signed % 2 if complete else None))
        elif retained_gap == result["threshold"]:
            at_gap = True
    if complete and at_gap != (result["status"] == "square_at_gap"):
        raise ArithmeticError("square search disagrees on boundary contacts")
    reasons = [] if complete else ["continuous_square_family"]
    if result["status"] == "square_at_gap":
        reasons.append("square_at_gap")
    total = None if reasons else sum(r["local_degree"] for r in matches)
    parity = None if reasons else total % 2
    if not reasons and total != result["interior_degree"]:
        raise ArithmeticError(f"signed large-gap count disagrees for {result['name']}")
    return dict(status="inconclusive" if reasons else "verified", reasons=reasons,
                time_order=coordinates, labelings=matches, signed_sum=total, parity=parity)


def check(data, *, squares=False, all_chords=False):
    if not isinstance(data, dict) or data.keys() - {"polygon", "gap", "chord", "status"}:
        raise ValueError("expected polygon, gap and optional chord and status")
    if data.get("status", "Proof draft") != "Proof draft":
        raise ValueError("the optional status must be 'Proof draft'")
    chord = data.get("chord", "AB")
    if not isinstance(chord, str) or chord not in (*MODES, "all"):
        raise ValueError("chord must be AB, AD, BD or all")
    polygon = path(data.get("polygon"))
    if polygon and polygon[0] == polygon[-1]:
        polygon.pop()
    simple_loop(polygon)
    if shoelace(polygon) <= 0:
        raise ValueError("supply a counterclockwise polygon")
    h = _number(data.get("gap"))
    if not 0 < h < 1:
        raise ValueError("gap must be strictly between 0 and 1")
    chord = "all" if all_chords else chord
    n = len(polygon)
    ring = polygon*3+polygon[:1]
    modes = [mode for mode in MODES if chord in (mode, "all")]
    rows = [_order(ring, n, side, h, name, arc) for side in modes for name, arc in MODES[side]]
    result = dict(test="A60", lemma="L83", proof="Proof draft", gap=h, chord=chord,
                  status="computed" if all(r["status"] == "computed" for r in rows) else "square_at_gap",
                  orders={r["name"]: r for r in rows})
    result["distance_windings"] = {key: _distance_winding(ring, n, n*h, key, result["orders"])
                                   for key in modes}
    if squares:
        labels, complete = _catalog(polygon)
        result.update(sampled_squares=len(labels)//4, finite_list_complete=complete)
        for row in rows:
            row["comparison"] = _comparison(labels, complete, row)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    parser.add_argument("--all", action="store_true", help="use all three directed chords at this gap")
    parser.add_argument("--squares", action="store_true", help="compare with exact square labelings")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data, squares=args.squares, all_chords=args.all)
        text = json.dumps(out, indent=2, default=str)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(text)
    return 0 if out["status"] == "computed" else 1


if __name__ == "__main__":
    sys.exit(main())
