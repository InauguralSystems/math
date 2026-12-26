#!/usr/bin/env python3
"""Proof draft A65 (L88). Exact parity check for finite angular square charges."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

ZERO = (0, 0, 0, 0, 0)


def V(j):
    return (0, 0, j, j, j)


def U(j):
    return (j, j, 0, 0, j)


def turn_index(theta_pi, corner, arc):
    """Read L at one model-disk contact. Give theta/pi exactly."""
    if corner not in ("D", "C") or arc not in ("AB", "BA"):
        raise ValueError("expected corner D or C and forward arc AB or BA")
    if type(theta_pi) is not int and not isinstance(theta_pi, Fraction):
        raise ValueError("expected an integer or Fraction in units of pi")
    parity = int((corner == "D") != (arc == "AB"))
    offset = theta_pi + Fraction(1, 2) - parity
    turns, remainder = divmod(offset, 2)
    if not remainder:
        raise ValueError("excluded vertical direction on this semicircle")
    return parity + 2*turns


def rotate(w, negative=False):
    """Take B,C,D,A as the new A,B,C,D, preserving chronological type."""
    r, u, p, v, q = w
    e = int(negative)
    return (-p, v-p, q-p+e, u-p+e, r-p+e)


def orbit(w, negative=False):
    """The four terms in the parity equation, including any repetitions."""
    terms = [w]
    for _ in range(3):
        terms.append(rotate(terms[-1], negative))
    if rotate(terms[-1], negative) != w:
        raise ArithmeticError("rotation does not close")
    return terms


def supported(w):
    return w[:2] == (0, 0) or w[2:4] == (0, 0)


def _common_zero(a, b):
    """Integers j with a+j*(b-a)=0 in all coordinates. None means all integers."""
    answer = None
    for intercept, at_one in zip(a, b):
        slope = at_one-intercept
        if slope == 0:
            if intercept:
                return set()
        else:
            j, remainder = divmod(-intercept, slope)
            if remainder or (answer is not None and j not in answer):
                return set()
            answer = {j}
    return answer


def reduction(negative=False):
    """Check the affine orbit of V_j over ALL integer j using j=0,1 as coefficients."""
    e = int(negative)
    at_zero, at_one = orbit(V(0), negative), orbit(V(1), negative)
    if (at_zero[3], at_one[3]) != (U(-e), U(1-e)):
        raise ArithmeticError("unexpected exit from the V line")
    middle = []
    for i in (1, 2):
        a, b = at_zero[i], at_one[i]
        first = _common_zero(a[:2], b[:2])
        second = _common_zero(a[2:4], b[2:4])
        if first is None or second is None:
            raise ArithmeticError("unrestricted middle term")
        middle.append(sorted(first | second))
    exceptional = sorted(set(middle[0] + middle[1]))
    if exceptional != list(range(e+1)):
        raise ArithmeticError("unexpected exceptional parameters")
    # The exceptional orbits coincide as sets. Keep the multiplicities in
    # the actual rotation tests below, especially at the positive origin.
    if negative and set(at_zero) != set(at_one):
        raise ArithmeticError("two distinct negative exceptions")
    survivors = sorted(set(w for w in at_zero if supported(w)))
    expected = [U(-1), ZERO, V(1)] if negative else [ZERO]
    if survivors != expected:
        raise ArithmeticError("unexpected exceptional support")
    return {"U_shift": -e, "middle_support_j": middle,
            "exceptional_j": exceptional, "exceptional_support": survivors}


def _charges(data, key):
    rows = data.get(key)
    if not isinstance(rows, list):
        raise ValueError(f"{key} must be an array of five-integer arrays")
    result = set()
    for i, row in enumerate(rows):
        if (not isinstance(row, (list, tuple)) or len(row) != 5
                or any(type(x) is not int for x in row)):
            raise ValueError(f"{key}[{i}] must have exactly five integers")
        if tuple(row) in result:
            raise ValueError(f"{key}[{i}] repeats a tuple")
        result.add(tuple(row))
    return result


def _audit(active, negative, issues):
    name = "negative" if negative else "positive"
    rule = reduction(negative)
    seen = set()
    periods = {1: 0, 2: 0, 4: 0}
    for w in sorted(active):
        if not supported(w):
            issues.append({"order": name, "violation": "support", "tuple": w})
        if w in seen:
            continue
        terms = orbit(w, negative)
        periods[len(set(terms))] += 1
        seen.update(terms)
        bits = [int(t in active) for t in terms]
        if sum(bits) % 2:
            issues.append({"order": name, "violation": "rotation",
                           "terms": terms, "bits": bits})
    # Visit the paired groups from either end. A missing partner outside the
    # input range has charge zero, just like any other absent tuple.
    shift = rule["U_shift"]
    paired = set()
    for w in active:
        j = w[4]
        if w == V(j):
            paired.add(j)
        if w == U(j):
            paired.add(j-shift)
    paired.difference_update(rule["exceptional_j"])
    groups = [rule["exceptional_support"]]
    groups.extend([V(j), U(j+shift)] for j in sorted(paired))
    rows = [{"terms": group, "bits": [int(t in active) for t in group]}
            for group in groups]
    return {"odd_tuples": len(active),
            "active_orbits_by_period": {str(i): n for i, n in periods.items()},
            "reduction": rule, "groups": rows,
            "parity_on_S": sum(sum(g["bits"]) for g in rows) % 2}


def check(data):
    if not isinstance(data, dict) or set(data) - {"positive", "negative", "status"}:
        raise ValueError("expected positive, negative and optional status only")
    if data.get("status", "Proof draft") != "Proof draft":
        raise ValueError("status must be Proof draft")
    P = _charges(data, "positive")
    N = _charges(data, "negative")
    issues = []
    if ZERO not in P:
        issues.append({"order": "positive", "violation": "missing origin"})
    pos = _audit(P, False, issues)
    neg = _audit(N, True, issues)
    out = {"test": "A65", "lemma": "L88", "proof": "Proof draft",
           "status": "inconsistent" if issues else "verified",
           "positive": pos, "negative": neg, "issues": issues}
    if issues:
        return out

    # A separate direct sum, independent of the grouping used in _audit.
    cuts = []
    for w in sorted(P ^ N):
        r, u, p, v, q = w
        if w not in (V(q), U(q)):
            continue
        if v-r != p-u:
            raise ArithmeticError("unequal winding indices on S")
        cuts.append({"tuple": w, "charge": "positive" if w in P else "negative",
                     "k_D": v-r, "k_C": p-u, "L_max": -1-2*q})
    if (pos["parity_on_S"], neg["parity_on_S"], len(cuts) % 2) != (1, 0, 1):
        raise ArithmeticError("failed parity reduction")
    out.update(parity_on_S=1, odd_cuts=cuts)
    return out


def chain(k):
    """Formal data with just one surviving cut, of any prescribed common index."""
    m = abs(k)
    P, N = [ZERO], []
    for j in range(1, m+1):
        N.extend([U(j-1), V(j)])
        if j < m or k < 0:
            P.extend([V(j), U(j)])
    return {"status": "Proof draft", "positive": P, "negative": N}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON file or - for stdin")
    parser.add_argument("--chain", type=int, metavar="K",
                        help="generate and check formal data at common index K")
    args = parser.parse_args()
    if (args.input is None) == (args.chain is None):
        parser.error("supply either an input file or --chain K")
    try:
        if args.chain is not None:
            data = chain(args.chain)
        else:
            raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
            data = json.loads(raw)
        result = check(data)
        if args.chain is not None:
            result["generated_input"] = data
        print(json.dumps(result, indent=2))
    except (OSError, ValueError) as exc:
        print(f"common.py: {exc}", file=sys.stderr)
        return 2
    return int(result["status"] != "verified")


if __name__ == "__main__":
    sys.exit(main())
