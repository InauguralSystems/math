#!/usr/bin/env python3
"""Proof draft A56 / L79. Lift classes from a full diagonal and three probes."""
import argparse
from fractions import Fraction as F
import json
import sys

from crosscuts import path
from endpoint import cross, dot, sub
from marked import check as marked_check, _crossings, _zero_runs, _words
from suffix import _at
from variation import restrict


# Forgetting one fixed point leaves the corresponding moving triple.
TRIPLES = {"a": "BXD", "b": "AXD", "d": "ABX"}


def _reduce(letters):
    stack = []
    for letter in letters:
        if stack and stack[-1] == letter.swapcase():
            stack.pop()
        else:
            stack.append(letter)
    return "".join(stack)


def difference(u, v):
    """Loop from C to the u hit, along the suffix to the v hit, back to C."""
    return _reduce(u[::-1].swapcase()+v)


def forget(word, letter):
    """Fill the puncture and reduce after deleting its two letters."""
    return _reduce(x for x in word if x.lower() != letter)


def _intersections(ring, knots, origin, direction):
    """Connected components on a positive ray, with signed crossing number.

    The path avoids the origin and its two ends miss the positive ray.
    Thus a zero component meeting an endpoint is on the backward extension.
    """
    times = [t for t, _ in knots]
    values = [cross(direction, sub(p, origin)) for _, p in knots]
    for lo, hi, delta in _zero_runs(times, values):
        params = [dot(direction, sub(_at(ring, t), origin))/dot(direction, direction)
                  for t in (lo, hi)]
        if max(params) < 0:
            continue
        if min(params) <= 0:
            raise ArithmeticError("a path through the ray origin is inadmissible")
        yield lo, hi, delta, params


def _hits(ring, n, h, row):
    # A55 already computed all hits on the *whole* diagonal from A.
    for hit in row["hits"]:
        yield dict(probe="A", time_interval=hit["time_interval"], zone=hit["zone"],
                   t_endpoints=[rho-1 for rho in hit["rho_endpoints"]],
                   crossing=hit["crossing"], words=hit["words"], marked=hit["canonical"])
    if row["boundary_square"]:
        return
    sample = row["sample"]
    s, t = row["time_pairs"][0]
    a, b, d = n*s, n*t, n*(s+h)
    knots = restrict(ring, [b, d])
    for key in ("b", "d"):
        direction = sub(sample["c"], sample[key])
        for lo, hi, delta, params in _intersections(ring, knots, sample["c"], direction):
            words = _words(ring, [a, b, lo, d])
            yield dict(probe=key.upper(), time_interval=[lo/n, hi/n], zone="outward",
                       t_endpoints=params, crossing=delta, words=words,
                       marked=not any(words.values()))


def _prefixes(ring, n, sample, hits):
    """Read all cuts between the first and last hits in suffix order."""
    times = [n*hit["time_interval"][0] for hit in hits]
    if len(times) < 2:
        return [""]*len(times)
    knots = restrict(ring, [times[0], times[-1]])
    events = []
    for key in TRIPLES:
        direction = sub(sample[key], sample["c"])
        for lo, _, delta, _ in _intersections(ring, knots, sample[key], direction):
            if delta:
                events.append((lo, key if delta > 0 else key.upper()))
    events.sort()
    prefixes = []
    j, word = 0, ""
    for t in times:
        while j < len(events) and events[j][0] < t:
            word = _reduce(word+events[j][1])
            j += 1
        prefixes.append(word)
    return prefixes


def _canonical_words(hits, prefixes):
    """Base every word at the unique odd class on the complete diagonal."""
    sums = {}
    for hit, prefix in zip(hits, prefixes, strict=True):
        if hit["probe"] == "A":
            sums[prefix] = sums.get(prefix, 0)+hit["crossing"]
    odd = [word for word, signed in sums.items() if signed % 2]
    if len(odd) != 1 or sums[odd[0]] != 1 or any(abs(s) > 1 for s in sums.values()):
        raise ArithmeticError("expected exactly one nonzero full-diagonal class of sign +1")
    return [difference(odd[0], prefix) for prefix in prefixes]


def _check_deletions(classes):
    # For every pair, equality of a remaining triple's sheet is equivalent
    # to equality of the two reduced words with its missing point filled.
    for key, triple in TRIPLES.items():
        forward, backward = {}, {}
        for word, group in classes.items():
            quotient = forget(word, key)
            label = group["words"][triple]
            if (forward.setdefault(quotient, label) != label or
                    backward.setdefault(label, quotient) != quotient or
                    bool(quotient) != bool(label)):
                raise ArithmeticError("cut deletion disagrees with triple transport")


def _classify(hits, prefixes, row):
    boundary = bool(row["boundary_square"])
    classes = {}
    for hit, word in zip(hits, _canonical_words(hits, prefixes), strict=True):
        hit["word"] = word
        if word not in classes:
            sums = dict(diagonal=0)
            if not boundary:
                sums.update(inward=0, A=0, B=0, D=0)
            classes[word] = dict(word=word, marked=hit["marked"], words=hit["words"], sums=sums)
        group = classes[word]
        if hit["words"] != group["words"]:
            raise ArithmeticError("a single class has inconsistent triple words")
        if hit["probe"] == "A":
            group["sums"]["diagonal"] += hit["crossing"]
        if not boundary:
            key = "inward" if hit["zone"] == "inward" else hit["probe"]
            group["sums"][key] += hit["crossing"]
    _check_deletions(classes)
    result = dict(hits=hits, classes=[classes[w] for w in sorted(classes)],
                  odd_diagonal=sorted(w for w, g in classes.items() if g["sums"]["diagonal"]),
                  probes_agree=None, odd_inward=None, odd_outward=None,
                  odd_marked_outward=None, canonical_outward=None)
    if boundary:
        return result
    for group in classes.values():
        sums = group["sums"]
        if max(map(abs, sums.values())) > 1 or not sums["A"] == sums["B"] == sums["D"]:
            raise ArithmeticError("a lift sum exceeds one or depends on the probe")
    odd = sorted(w for w, g in classes.items() if g["sums"]["A"])
    marked = [w for w in odd if classes[w]["marked"]]
    if sum(g["sums"]["A"] for g in classes.values()) != row["suffix_winding"]:
        raise ArithmeticError("signed sum disagrees with ordinary suffix winding")
    if len(marked) % 2 != row["outward_parity"]:
        raise ArithmeticError("odd marked classes disagree with A55")
    result.update(probes_agree=True, odd_outward=odd, odd_marked_outward=marked,
                  odd_inward=sorted(w for w, g in classes.items() if g["sums"]["inward"]),
                  canonical_outward=int("" in odd))
    return result


def _witness_word(ring, n, witness):
    """A54's boundary witness can lie strictly inside a contact component."""
    times = witness["times"]
    a, b, x, d = [n*(t-int(times[0])) for t in times]
    sample = dict(zip("abcd", witness["vertices"], strict=True))
    diagonal = [dict(probe="A", **hit) for hit in _crossings(ring, n, a, b, d, sample)]
    words = _canonical_words(diagonal, _prefixes(ring, n, sample, diagonal))
    for hit, word in zip(diagonal, words, strict=True):
        lo, hi = hit["time_interval"]
        if lo <= x/n <= hi and hit["zone"] == "at_square":
            return word
    raise ArithmeticError("missing full-diagonal hit at a boundary square")


def _component(ring, n, h, index, row):
    result = dict(index=index, **{key: row[key] for key in
                  ("time_pairs", "sample", "signed_degree", "suffix_winding",
                   "outward_parity", "boundary_square")})
    hits = sorted(_hits(ring, n, h, row), key=lambda hit: hit["time_interval"])
    prefixes = _prefixes(ring, n, row["sample"], hits)
    status = "square_at_gap" if row["boundary_square"] else "computed"
    if row["boundary_square"]:
        result["boundary_word"] = _witness_word(ring, n, row["boundary_square"])
    return dict(result, status=status, **_classify(hits, prefixes, row))


def check(data):
    base = marked_check(data)
    polygon = path(data["polygon"])
    if polygon[0] == polygon[-1]:
        polygon.pop()
    ring = polygon*2+polygon[:1]
    rows, skipped = [], []
    for index, row in enumerate(base["contacts"]):
        if row["ABD_word"]:
            skipped.append(dict(index=index, ABD_word=row["ABD_word"],
                                boundary_square=row["boundary_square"]))
        else:
            rows.append(_component(ring, len(polygon), base["gap"], index, row))
    canonical = degrees = None
    if base["status"] == "computed":
        by_word = {}
        for row in rows:
            for group in row["classes"]:
                sign = group["sums"]["A"]
                if sign:
                    w = group["word"]
                    by_word[w] = by_word.get(w, 0)+row["signed_degree"]*sign
        degrees = [dict(word=w, signed_sum=by_word[w], parity=by_word[w] % 2)
                   for w in sorted(by_word)]
        canonical = by_word.get("", 0) % 2
    return dict(test="A56", lemma="L79", proof="Proof draft", status=base["status"],
                gap=base["gap"], contacts=rows, unmarked_contacts=skipped,
                unmarked_D_mod2=base["unmarked_D_mod2"], outward_by_word=degrees,
                marked_outward_mod2=base["outward_mod2"], canonical_outward_mod2=canonical)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data)
        result = json.dumps(out, indent=2, default=str)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(result)
    return 0 if out["status"] == "computed" else 1


if __name__ == "__main__":
    sys.exit(main())
