#!/usr/bin/env python3
"""Proof draft A112 / L135. Exact subadditive area bound with a missing angle interval."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, str, F)):
        raise ValueError("use rational numbers")
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError("invalid rational") from error
    if result < 0:
        raise ValueError("negative bound")
    return result


def _envelope(caps):
    """For length i/n keep the least intercept for each slope of n times the cost."""
    table = [{0: F(0)}]
    for i, b in enumerate(caps, 1):
        row = {}

        def admit(k, value):
            if k not in row or value < row[k]:
                row[k] = value

        for k, value in table[-1].items():
            admit(k+int(b is None), value+(b or 0))
        for j in range(1, i//2+1):
            for k, left in table[j].items():
                for h, right in table[i-j].items():
                    admit(k+h, left+right)
        table.append(row)
    return table


def check(data, details=False):
    if not isinstance(data, dict) or not isinstance(data.get("caps"), list):
        raise ValueError("supply a list of cell caps")
    caps = [None if v is None else _number(v) for v in data["caps"]]
    n = len(caps)
    area = _number(data.get("area_over_pi"))
    if not area:
        raise ValueError("area must be positive")
    holes = [i for i, v in enumerate(caps) if v is None]
    if (not holes or holes != list(range(holes[0], holes[-1]+1)) or
            holes[0]+holes[-1]+1 != n or not holes[0]):
        raise ValueError("leave a proper centered interval of null cells")
    # Reverse the two diagonal roles to use either supplied upper bound.
    caps = [min(a, b) if a is not None else None for a, b in zip(caps, reversed(caps))]
    table = _envelope(caps)
    row = table[-1]
    upper = row.get(0)
    if max(row) != len(holes):
        raise ArithmeticError("centered interval multiplicity failed")
    result = dict(status="Proof draft", test="A112", lemma="L135",
                  interval_over_pi=[F(holes[0], n), F(holes[-1]+1, n)], area_over_pi=area,
                  costs=[dict(slope=k, intercept=row[k]) for k in sorted(row)],
                  deleted_capacity=min(row.values())/n,
                  compatible=upper is None or upper >= n*area,
                  scope="Conditional on the supplied bounds. No geometric realization is checked.")
    if result["compatible"]:
        bound = max([F(0)]+[(n*area-c)/k for k, c in row.items() if k])
        values = [min(c+k*bound for k, c in r.items())/n for r in table]
        if values[-1] < area or any(values[i] > values[j]+values[i-j]
                                    for i in range(n+1) for j in range(i+1)):
            raise ArithmeticError("subadditive profile failed")
        result.update(radius_squared_lower=bound,
                      integral_only_lower=max(F(0), (n*area-sum(v or 0 for v in caps))/len(holes)))
        if details:
            result["maximal_profile_at_bound"] = values
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="area divided by pi and squared radius caps in JSON, or -")
    parser.add_argument("--details", action="store_true", help="include profile at threshold")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F), args.details)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
