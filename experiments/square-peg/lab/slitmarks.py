#!/usr/bin/env python3
"""Proof draft A101 / L124. Three-interval itineraries and the side cut."""
import argparse
from fractions import Fraction as F
from itertools import product
import json
import sys

from components import _polygon
from endpoint import cross, sub
from marked import triple_word
from suffix import _at


NAMES = "ABCD"


def _itinerary(names, word, positive):
    """A55 skips crossings of the middle interval. Restore them by half-plane."""
    path = []
    lower = True
    for ch in word:
        if lower != (ch in "Ab"):
            path.append(names[1])
            lower = not lower
        path.append(names[0] if ch.lower() == "a" else names[2])
        lower = not lower
    if lower != positive:
        path.append(names[1])
    return "".join(path)


def _rotation(w, negative):
    r, u, p, v, q = w
    return -p, v-p, q-p+negative, u-p+negative, r-p+negative


def _selected(w):
    r, u, p, v, q = w
    return (r == u == 0 and p == v == q) or (p == v == 0 and r == u == q)


def _arcs(names):
    a, b, c, d = names
    return (a, b), (b, a)  # (tested point, omitted point)


def _formal(w, negative):
    """Test the cancellation using only the two vertex comparisons of A101."""
    orbit = []
    for i in range(4):
        orbit.append((NAMES[i:]+NAMES[:i], w))
        w = _rotation(w, negative)
    assert orbit[0][1] == w
    # At zero in positive order use the separate cyclic quotient argument.
    if not negative and not any(w):
        return 0
    # Only tests that appear in a base reading matter.
    keys = [key for names, _ in orbit for key in _arcs(names)]
    checked = 0
    for bits in product((False, True), repeat=8):
        passes = dict(zip(keys, bits))
        possible, selected = [], []
        for names, label in orbit:
            a, b, c, d = names
            r, u, p, v, q = label
            if ((p == v == q and passes[b, a] != passes[d, a]) or
                    (r == u == q and passes[a, b] != passes[c, b])):
                break
            def available(x):
                return all(value for (e, _), value in passes.items() if e == x)
            possible.append((r == u == 0 and available(a)) or
                            (p == v == 0 and available(b)))
            selected.append(_selected(label) and passes[a, b] and passes[b, a])
        else:
            for odd in product(*[(0, 1) if ok else (0,) for ok in possible]):
                if not any(odd) or sum(odd) % 2:
                    continue
                if sum(t for t, keep in zip(odd, selected) if keep) % 2:
                    raise ArithmeticError("unpaired rotation")
                checked += 1
    return checked


def audit(bound):
    """Use one V_j representative for each tested orbit apart from duplicates."""
    if not isinstance(bound, int) or bound < 1:
        raise ValueError("audit bound must be a positive integer")
    counts = {}
    for negative in (False, True):
        for j in range(-bound, bound+1):
            if j == int(negative):
                continue  # positive origin or a repeat of the negative orbit of zero
            counts[("N" if negative else "P")+str(j)] = _formal((0, 0, j, j, j), negative)
    return dict(bound=bound, orbits=counts, patterns=sum(counts.values()))


def check(data):
    ring, _, orientation = _polygon(data, None)
    raw = data.get("times")
    n = len(ring)-1
    if not isinstance(raw, list) or len(raw) != 4 or any(isinstance(t, bool) for t in raw):
        raise ValueError("supply four times in geometric order A,B,C,D")
    try:
        times = {x: F(t) % n for x, t in zip(NAMES, raw)}
    except (ValueError, TypeError, ZeroDivisionError) as e:
        raise ValueError("invalid boundary time") from e
    if orientation == "cw":
        ring.reverse()
        times = {x: -t % n for x, t in times.items()}
    corners = {x: _at(ring, t) for x, t in times.items()}
    a, b, c, d = corners.values()
    dx, dy = sub(b, a)
    if a == b or sub(d, a) != (-dy, dx) or sub(c, b) != (-dy, dx):
        raise ValueError("expected distinct vertices of a positive geometric square")
    order = "".join(sorted(NAMES, key=lambda x: (times[x]-times["A"]) % n))
    if order not in ("ABCD", "ADCB"):
        raise ValueError("the rotation check takes cyclic squares in either order")
    triples = {}
    for omit in NAMES:
        names = "".join(sorted(NAMES.replace(omit, ""), key=times.get))
        p, q, r = (corners[x] for x in names)
        word = triple_word(ring, *(times[x] for x in names))
        path = _itinerary(names, word, cross(sub(q, p), sub(r, p)) > 0)
        triples[omit] = dict(order=names, cuts=word, itinerary=path,
                             passes=sorted(set(names)-set(path)))

    def turns(e, x, y):
        omitted, = set(NAMES)-set((e, x, y))
        row = triples[omitted]
        seq = row["order"]*2
        sign = 1 if e+x+y in seq else -1
        return sign*sum(1 if j % 2 else -1 for j, k in enumerate(row["itinerary"]) if k == e)

    readings = []
    for i in range(4):
        names = NAMES[i:]+NAMES[:i]
        a, b, c, d = names
        r, u = turns(a, d, b), turns(a, c, b)
        p, v = turns(b, c, a), turns(b, d, a)
        q = v+turns(d, c, b)
        if q != u-turns(c, a, d):
            raise ArithmeticError("opposite angle readings disagree")
        w = r, u, p, v, q
        passed = [e in triples[omit]["passes"] for e, omit in _arcs(names)]
        readings.append(dict(side=a+b, defects=w, on_lines=_selected(w),
                             slit=passed, retained=_selected(w) and all(passed)))
    for curr, nxt in zip(readings, readings[1:]+readings[:1]):
        if _rotation(curr["defects"], order == "ADCB") != nxt["defects"]:
            raise ArithmeticError("the lifted angles do not rotate")
    return dict(status="Proof draft", test="A101", lemma="L124", orientation=orientation,
                order=order, triples_by_omission=triples, readings=readings)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon and four boundary times in JSON, or -")
    parser.add_argument("--audit", type=int, help="audit rotations through this positive bound")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as src:
                data = json.load(src, parse_float=F)
        result = check(data)
        if args.audit is not None:
            result["audit"] = audit(args.audit)
        print(json.dumps(result, indent=2))
    except (OSError, ValueError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
