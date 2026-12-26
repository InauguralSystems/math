#!/usr/bin/env python3
"""Proof draft A97 / L120. Check ordering of proposed collapse times in the chord strip."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import floor
import sys


def _parse(family):
    if not isinstance(family, dict):
        raise ValueError("each family must be an object")
    order, limits = family.get("order"), family.get("limits")
    if not isinstance(order, str) or sorted(order) != sorted("UPQ"):
        raise ValueError("order must be a permutation of UPQ, bad vertex first")
    if not isinstance(limits, list) or len(limits) != 3 or not all(
            isinstance(row, list) for row in limits):
        raise ValueError("limits must be three lists of rational times")
    if sum(bool(row) for row in limits) < 2:
        raise ValueError("give limits at two or more different ends")
    try:
        limits = [sorted(set(F(x) for x in row)) for row in limits]
    except (ValueError, ZeroDivisionError, TypeError) as error:
        raise ValueError("invalid rational time") from error
    times = [x for row in limits for x in row]
    if max(times)-min(times) >= 1:
        raise ValueError("each family's lifted times must span less than one lap")
    return order, limits


def _ends(order, limits):
    """All possible lower and upper terminals for each ordered geometric reading."""
    for k in range(3):
        pair = order[k]+order[(k+1) % 3]
        for reverse in (False, True):
            name = pair[::-1] if reverse else pair
            if name not in ("UP", "PQ", "UQ", "QU"):
                continue
            ends = [[], []]
            for i, row in enumerate(limits):
                high = (k == i) ^ reverse
                # Second clock b_(k+1) or b_k+1 on reversal.
                offset = 1+int(k > i) if reverse else int(k >= i)
                ends[high].extend(t+offset for t in row)
            yield name, ends


def readings(order, limits):
    for name, ends in _ends(order, limits):
        for lo, hi in product(*ends):
            yield dict(pair=name, lower=lo, upper=hi)


def reversal(a, b):
    """Translate the second reading an integer number of laps. Ties are permitted."""
    low, high = sorted(a[key]-b[key] for key in ("lower", "upper"))
    n = floor(low)+1
    return n if n < high else None


def arches(order, limits):
    """All terminal pairs on the same edge, including pairs of the same type."""
    for name, ends in _ends(order, limits):
        for level, row in enumerate(ends):
            for left, right in combinations(sorted(set(row)), 2):
                yield dict(pair=name, edge=("lower", "upper")[level],
                           left=left, right=right)


def _inside(arch, x):
    n = floor(arch["left"]-x)+1
    return n if x+n < arch["right"] else None


def _compare(a, b):
    return ((a["pair"] in ("UP", "PQ")) == (b["pair"] in ("UP", "PQ"))
            and (a["family"], a["pair"]) != (b["family"], b["pair"]))


def arch_conflict(groups, spans):
    rows = [dict(r, family=j) for j, group in enumerate(groups) for r in group]
    chords = [dict(r, family=j) for j, group in enumerate(spans) for r in group]
    for a, b in product(rows, chords):
        if _compare(a, b):
            n = _inside(a, b[a["edge"]])
            if n is not None:
                return dict(first=a, second=b, shift_second=n)
    for a, b in combinations(rows, 2):
        if a["edge"] != b["edge"] or not _compare(a, b):
            continue
        for key in ("left", "right"):
            n = _inside(a, b[key])
            if n is None:
                continue
            l, r = b["left"]+n, b["right"]+n
            if l < a["left"] < r < a["right"] or a["left"] < l < a["right"] < r:
                return dict(first=a, second=b, shift_second=n)
    return None



def conflict(groups):
    rows = [dict(r, family=j) for j, group in enumerate(groups) for r in group]
    for a, b in combinations(rows, 2):
        if not _compare(a, b):
            continue
        n = reversal(a, b)
        if n is not None:
            return dict(first=a, second=b, shift_second=n)
    return None


def check(data):
    families = data.get("families") if isinstance(data, dict) else None
    if not isinstance(families, list) or not families:
        raise ValueError("give a nonempty families list, one entry per component")
    parsed = [_parse(f) for f in families]
    groups = [list(readings(*pair)) for pair in parsed]
    arcs = [list(arches(*pair)) for pair in parsed]
    witness = conflict(groups)
    result = dict(status="Proof draft", test="A97", lemma="L120",
                  compatible=witness is None, readings=groups, arches=arcs)
    if witness is not None:
        result["reversal"] = witness
    else:
        crossing = arch_conflict(arcs, groups)
        if crossing:
            result.update(compatible=False, alternating=crossing)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as src:
                data = json.load(src, parse_float=F)
        print(json.dumps(check(data), default=str, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
