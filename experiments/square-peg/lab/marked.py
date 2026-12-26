#!/usr/bin/env python3
"""Proof draft A55 / L78. Canonical triple words and marked suffix contacts."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
import sys

from crosscuts import path
from endpoint import cross, dot, sub
from search import search
from suffix import check as suffix_check, _at
from variation import lerp, restrict
from word import reduce_word


def _zero_runs(times, values):
    """Interior components of the zero set of a scalar PL function.

    Each record gives both end times and the signed crossing number. A zero
    component containing an endpoint is omitted. In our uses, such components
    are disjoint from the cuts under consideration.
    """
    nonzero = [i for i, y in enumerate(values) if y]
    for i, j in pairwise(nonzero):
        delta = int(values[j] > 0)-int(values[i] > 0)
        if j > i+1:
            yield times[i+1], times[j-1], delta
        elif delta:
            t = times[i]+(times[j]-times[i])*values[i]/(values[i]-values[j])
            yield t, t, delta


def _cut(v, w):
    """Cut containing the real quotient w/v, or the gap between cuts."""
    x = dot(v, w)
    if x == 0 or x == dot(v, v):
        raise ArithmeticError("normalized path met a puncture")
    return "a" if x < 0 else "b" if x > dot(v, v) else ""


def triple_word(ring, p, q, r):
    """Canonical word for three increasing, lifted times in edge units."""
    p, q, r = map(F, (p, q, r))
    if not 0 <= p < q < r < len(ring)-1:
        raise ValueError("expected three increasing lifted edge times")
    origin = _at(ring, p)
    r0 = (p+min(q, F(int(p)+1)))/2
    q0 = (p+r0)/2
    q_start = sub(_at(ring, q0), origin)
    r_end = sub(_at(ring, r), origin)
    # v is R-P and w is Q-P. Only one varies on each edge of this path.
    states = [(sub(z, origin), q_start) for _, z in restrict(ring, [r0, r])]
    states.extend((r_end, sub(z, origin)) for _, z in restrict(ring, [q0, q])[1:])
    values = [cross(v, w) for v, w in states]
    if not values[-1] and _cut(*states[-1]):
        raise ValueError("terminal triple lies on an exterior real cut")
    letters = []
    for t, _, delta in _zero_runs(list(map(F, range(len(states)))), values):
        if not delta:
            continue
        i = int(t)
        v, w = (lerp(states[i][j], states[i+1][j], t-i) for j in (0, 1))
        cut = _cut(v, w)
        if cut:
            positive = delta < 0 if cut == "a" else delta > 0
            letters.append(cut if positive else cut.upper())
    return reduce_word(letters)


def _words(ring, times):
    return {"".join("ABXD"[i] for i in ids): triple_word(ring, *(times[i] for i in ids))
            for ids in combinations(range(4), 3)}


def _crossings(ring, n, a, b, d, sample):
    origin = sample["a"]
    ray = sub(sample["c"], origin)
    knots = restrict(ring, [b, d])
    times = [t for t, _ in knots]
    values = [cross(ray, sub(z, origin)) for _, z in knots]
    for lo, hi, delta in _zero_runs(times, values):
        rho = [dot(ray, sub(_at(ring, t), origin))/dot(ray, ray) for t in [lo, hi]]
        if max(rho) < 0:
            continue
        if min(rho) <= 0:
            raise ArithmeticError("suffix meets the first endpoint")
        zone = "inward" if max(rho) < 1 else "outward" if min(rho) > 1 else "at_square"
        words = _words(ring, [a, b, lo, d])
        yield dict(time_interval=[lo/n, hi/n], rho_endpoints=rho, crossing=delta,
                   zone=zone, words=words, canonical=not any(words.values()))


def _marked_contact(ring, n, h, row):
    start, visit = row["time_pairs"][0]
    a, b, d = n*start, n*visit, n*(start+h)
    base_word = triple_word(ring, a, b, d)
    hits = list(_crossings(ring, n, a, b, d, row["sample"]))
    total = sum(hit["crossing"] for hit in hits if hit["canonical"])
    if total % 2 != int(not base_word):
        raise ArithmeticError("canonical crossing parity disagrees with the ABD word")
    inward = outward = None
    if not row["boundary_square"]:
        if any(hit["zone"] == "at_square" for hit in hits):
            raise ArithmeticError("ray hit at the missing corner escaped the gap check")
        raw = sum(hit["crossing"] for hit in hits if hit["zone"] == "outward")
        if raw != row["suffix_winding"]:
            raise ArithmeticError("unfiltered crossings disagree with suffix winding")
        inward = sum(hit["crossing"] for hit in hits
                     if hit["zone"] == "inward" and hit["canonical"]) % 2
        outward = sum(hit["crossing"] for hit in hits
                      if hit["zone"] == "outward" and hit["canonical"]) % 2
        if (inward+outward) % 2 != int(not base_word):
            raise ArithmeticError("marked inner and outer parities do not complement")
    return dict(time_pairs=row["time_pairs"], sample=row["sample"], signed_degree=row["signed_degree"],
                ABD_word=base_word, suffix_winding=row["suffix_winding"],
                hits=hits, total_parity=total % 2, inward_parity=inward, outward_parity=outward,
                boundary_square=row["boundary_square"])


def _comparison(polygon, ring, gap, outward, unmarked):
    """Use all positive cyclic labelings with first-to-last span below gap."""
    report = search(dict(polygon=polygon))
    n = len(polygon)
    shorter = []
    vertex = False
    for index, row in enumerate(report["squares"]):
        clock = {key: (edge+F(t)) % n for key, edge, t in
                 zip("XYZW", row["segments"], row["parameters"])}
        labels = "XWYZ"
        for j in range(4):
            order = labels[j:]+labels[:j]
            start = clock[order[0]]
            times = [start+(clock[key]-start) % n for key in order]
            if times != sorted(times) or times[-1]-start >= n*gap:
                continue
            words = _words(ring, times)
            shorter.append(dict(square=index, first=order[0], times=[t/n for t in times],
                                span=(times[-1]-start)/n, words=words,
                                canonical=not any(words.values())))
            vertex |= any(t.denominator == 1 for t in times)
    reasons = []
    if not report["finite_list_complete"]:
        reasons.append("continuous_square_family")
    if vertex:
        reasons.append("vertex_on_counted_square")
    if outward is None:
        reasons.append("square_at_gap")
    parity = None if reasons else sum(row["canonical"] for row in shorter) % 2
    if not reasons and (parity != outward or len(shorter) % 2 != unmarked):
        raise ArithmeticError("short-span square parity disagrees with the contact calculation")
    return dict(status="inconclusive" if reasons else "verified", reasons=reasons,
                sampled_squares=len(report["squares"]), short_labelings=shorter,
                canonical_short_parity=parity)


def check(data, *, squares=False):
    base = suffix_check(data)
    polygon = path(data["polygon"])
    if polygon[0] == polygon[-1]:
        polygon.pop()
    ring = polygon*2+polygon[:1]
    h = base["gap"]
    rows = [_marked_contact(ring, len(polygon), h, c) for c in base["contacts"]]
    inward = outward = None
    if base["status"] == "computed":
        inward = sum(c["signed_degree"]*c["inward_parity"] for c in rows) % 2
        outward = sum(c["signed_degree"]*c["outward_parity"] for c in rows) % 2
    result = dict(test="A55", lemma="L78", proof="Proof draft", status=base["status"],
                  gap=h, contacts=rows, inward_mod2=inward, outward_mod2=outward,
                  unmarked_D_mod2=base["D_mod2"])
    if squares:
        result["comparison"] = _comparison(polygon, ring, h, outward, base["D_mod2"])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    parser.add_argument("--squares", action="store_true",
                        help="compare with exact short-span squares and their words")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data, squares=args.squares)
        result = json.dumps(out, indent=2, default=str)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(result)
    return 0 if out["status"] == "computed" else 1


if __name__ == "__main__":
    sys.exit(main())
