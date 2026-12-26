#!/usr/bin/env python3
"""A173. Exact slope intervals for one cut or a sequence of similar graph cuts."""
import argparse
import json
from pathlib import Path

from cuspray import _banks, _number, _value


def _interval(bounds):
    """Solve a*s <= b for every pair (a, b), including parallel constraints."""
    lo = hi = None
    for a, b in bounds:
        if not a:
            if b < 0:
                return None
        elif a > 0:
            hi = b/a if hi is None else min(hi, b/a)
        else:
            lo = b/a if lo is None else max(lo, b/a)
    if lo is not None and hi is not None and lo > hi:
        return None
    return [lo, hi]


def check(data):
    if not isinstance(data, dict):
        raise ValueError("supply a graph object")
    rows = _banks(data)
    repeat = data.get("repeat", False)
    if type(repeat) is not bool:
        raise ValueError("repeat must be a boolean")
    smallest = 0
    if repeat:
        smallest = rows[1][0]
        ratio = smallest/rows[-1][0]
        if ratio >= 1 or tuple(ratio*v for v in rows[-1]) != rows[1]:
            raise ValueError("repeat requires matching scaled bank endpoints")
    probes = data.get("cuts")
    if not isinstance(probes, list) or not probes:
        raise ValueError("supply at least one cut pair")
    result = []
    for pair in probes:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError("give each cut as [upper x, lower x]")
        a, b = map(_number, pair)
        if not (0 < min(a, b) and smallest <= min(a, b) and max(a, b) <= rows[-1][0]):
            raise ValueError("cuts must be positive and in the supplied range")
        high, low = _value(rows, a, 2), _value(rows, b, 1)

        def prefix(stop, bank):
            points = [(p[0], p[bank]) for p in rows if p[0] < stop]
            points.append((stop, _value(rows, stop, bank)))
            if repeat:
                points.extend((ratio*p[0], ratio*p[bank]) for p in rows[1:])
            return points

        upper, lower = prefix(a, 2), prefix(b, 1)
        m = _interval([(a-y, high-z) for y, z in upper]+
                      [(z-high, a-y) for y, z in lower])
        n = _interval([(y-b, z-low) for y, z in lower]+
                      [(z-low, b-y) for y, z in upper])
        result.append(dict(cuts=[a, b], m=m, n=n, passes=m is not None and n is not None))
    return dict(status="Proof draft", ratio=ratio if repeat else None, rows=result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text())), default=str, indent=2))
    except (ValueError, OSError, ZeroDivisionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
