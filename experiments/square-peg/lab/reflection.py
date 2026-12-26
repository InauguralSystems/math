#!/usr/bin/env python3
"""Proof draft A132. Signed triangle counts and the two reflected indices."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from components import _polygon
from mixedpath import check as trace
from smallturn import _triangles
from typetable import _angles


ZERO = (0, 0)


def _clean(table):
    return {k: n for k, n in table.items() if n}


def _rows(table):
    return [[*k, n] for k, n in sorted(_clean(table).items())]


def _reflect(table, twice_center):
    for (m,), n in table.items():
        if n != -table.get((twice_center-m,), 0):
            raise ArithmeticError("signed reflection failed")


def _recover(states):
    """Prefix sum of right and left marginals at a cut."""
    jumps = Counter()
    for (e, a, b), n in states.items():
        jumps[1-e, *a] -= n
        jumps[1+e, *b] -= n
    result = Counter()
    for h, j in {(h, j) for _, h, j in jumps}:
        changes = sorted((m, n) for (m, r, s), n in jumps.items() if (r, s) == (h, j) and n)
        value = 0
        for i, (m, n) in enumerate(changes):
            value += n
            if value and i+1 < len(changes):
                for t in range(m, changes[i+1][0]):
                    result[t, h, j] = value
        if value:
            raise ArithmeticError("infinite tail in reconstruction")
    return result


def invert(short, long):
    """Recover every signed side entry from both exterior tables."""
    poles = {(h, j) for _, h, j in set(short) | set(long)}
    side = Counter()
    side[ZERO, ZERO] = short.get((0, 0, 0), 0)+sum(
        n for (m, h, j), n in short.items() if m == 1 and (h, j) != ZERO)
    for b in poles | {ZERO}:
        mkeys = {m for m, h, j in set(short) | set(long) if (h, j) == b}
        diff = {m: long.get((m, *b), 0)-short.get((m, *b), 0) for m in mkeys}
        if sum(diff.values()):
            raise ArithmeticError("pole total changed")
        moment = sum(m*n for m, n in diff.items())
        if b != ZERO:
            side[b, ZERO] = moment
            side[ZERO, b] = moment-sum(short.get((m, *b), 0) for m in mkeys)
        else:
            first = moment
    if first != sum(n for (a, _), n in side.items() if a == ZERO):
        raise ArithmeticError("first moment for the zero pole")
    return _clean(side)


def project(side):
    """Apply the signed short-gap formula to a formal side table X[a,b]."""
    answer, long, states, grouped = Counter(), Counter(), Counter(), Counter()
    for (a, b), n in _clean(side).items():
        if a != ZERO and b != ZERO:
            raise ValueError("both side poles are bad")
        r = a[0]+b[1]
        states[r, a, b] += n
        states[r+1, a, b] -= n
        answer[-r, *a] += n
        answer[1+r, *b] -= n
        long[1-r, *a] += n
        long[1+r, *b] -= n
    if _clean(answer) != _clean(_recover(states)):
        raise ArithmeticError("projection and cut transfer disagree")
    for (m, h, j), n in answer.items():
        grouped[m,] += n
    _reflect(grouped, 1)
    good = answer[0, 0, 0]+sum(n for (m, h, j), n in answer.items() if m == 1 and (h, j) != ZERO)
    bad = sum(n for (_, h, j), n in answer.items() if (h, j) != ZERO)
    if good != side.get((ZERO, ZERO), 0):
        raise ArithmeticError("good side not recovered")
    recovered = invert(_clean(answer), _clean(long))
    if recovered != _clean(side):
        raise ArithmeticError("failed to recover the signed side table")
    return dict(short=_rows(answer), long=_rows(long), inverted=_rows(recovered),
                good_side=good, bad_diagonal=bad)


def check(data, compare=False, details=False):
    graph = trace(data, compare=compare, details=True)
    result = dict(status="Proof draft", lemma="L155", test="A132", length=graph["length"])
    if not graph["regular"]:
        return dict(result, regular=False, reason=graph["reason"])
    raw, scale, _ = _polygon(data, None)
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    hits = list(_triangles(poly, F(graph["length"]), include_interior=True))
    tau = [-s for _, _, _, s in hits]  # smallturn negates the first output.
    labels = graph["labels"]
    for item in graph["intervals"]:
        i, j = item["ends"]
        if tau[i-1]+tau[j-1]:
            raise ArithmeticError("mixed interval orientation")
    states, ends = Counter(), Counter()
    for ((times, (_, _, _, d), side, _), tag, n) in zip(hits, labels, tau, strict=True):
        if side != 1:
            continue
        _, (p, q, r), (u, v, w) = _angles(poly, None, tuple(times), d)
        a, b, c = (u, p-u), (v, q-v), (w, r-w)
        if b != tag["pole"]:
            raise ArithmeticError("central pole")
        e, f = tag["active"]
        states[e, a, b] += n
        ends[f, b, c] += n
    if _clean(states) != _clean({k: -n for k, n in ends.items()}):
        raise ArithmeticError("unpaired active state")
    for kind in ("interior", "exterior"):
        loops = []
        for component in graph[kind]:
            visits = [abs(i)-1 for i in component["visits"]]
            if any(tau[i]+tau[j] for i, j in zip(visits, visits[1:]+visits[:1])):
                raise ArithmeticError("side portion orientation")
            binary = all(labels[i]["gap"] in (0, 1) for i in visits)
            loop = dict(binary=binary, discrepancy=component["heading"]-component["position"])
            if binary:
                zero, one = Counter(), Counter()
                for i in visits:
                    t = labels[i]
                    (zero, one)[t["gap"]][t["mark"],] += tau[i]
                _reflect(zero, 1)
                _reflect(one, 2)
                positive = sum(v for (m,), v in zero.items() if m > 0)
                if (positive-loop["discrepancy"]) % 2:
                    raise ArithmeticError("parity of reflected pairs")
                loop.update(gap_zero=_rows(zero), gap_one=_rows(one), positive=positive)
            if details:
                loop.update(signed_hits=[tau[i]*(i+1) for i in visits])
            loops.append(loop)
        result[kind] = loops
    binary = all(tag["gap"] in (0, 1) for tag in labels)
    if binary:
        interior, exterior = Counter(), Counter()
        for n, t in zip(tau, labels):
            if not t["gap"]:
                table = interior if t["side"] > 0 else exterior
                table[t["mark"], *t["pole"]] += n
        recovered = _recover(states)
        if _clean(interior) != _clean(recovered) or _clean(interior) != _clean(
                {k: -n for k, n in exterior.items()}):
            raise ArithmeticError("mixed table reconstruction")
        result.update(direct=_rows(interior), recovered=_rows(recovered), outside=_rows(exterior))
    if compare:
        result.update(larger_parity=graph["larger_parity"], catalog=graph.get("catalog"))
    if details:
        result["active"] = _rows(states)
    if "formal" in data:
        side = Counter()
        for a, b, n in data["formal"]:
            side[tuple(a), tuple(b)] += n
        result["formal_projection"] = project(side)
    return dict(result, regular=True, binary=binary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--length")
    parser.add_argument("--compare", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.length is not None:
            if not isinstance(data, dict):
                raise ValueError("expected a JSON object")
            data["length"] = args.length
        print(json.dumps(check(data, args.compare, args.details), indent=2, default=str))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
