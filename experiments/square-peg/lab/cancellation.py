#!/usr/bin/env python3
"""Proof draft A27. Integrate signed partial sums of return heights exactly."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from slices import cells, read_arc
from variation import integral


def envelope(lines, width):
    """Integral of the maximum of affine functions on [0, width]."""
    # Keep only the largest intercept at each slope, then build the upper
    # envelope with its ordered starts, clipped on the left at zero.
    best = {}
    for slope, intercept in lines:
        best[slope] = max(best.get(slope, intercept), intercept)
    hull = []
    for slope, intercept in sorted(best.items()):
        while hull:
            start, m, b = hull[-1]
            cut = F(b-intercept, slope-m)
            if cut > start:
                break
            hull.pop()
        hull.append((cut if hull else F(0), slope, intercept))
    total, count = F(0), 0
    for i, (start, m, b) in enumerate(hull):
        if start >= width:
            break
        stop = min(width, hull[i+1][0]) if i+1 < len(hull) else width
        total += (stop-start)*(b+m*(stop+start)/2)
        count += 1
    return total, count


def candidates(hits, width):
    """All signed even-block sums, as lines in distance from the left cut."""
    yield F(0), F(0)
    for i in range(len(hits)):
        slope = intercept = F(0)
        for j in range(i, len(hits)):
            _, direction, y, m = hits[j]
            slope += direction*m
            intercept += direction*(y-m*width/2)
            if (j-i) % 2:
                yield slope, intercept
                yield -slope, -intercept


def check(data):
    arc = read_arc(data)
    rows = []
    total = variation = F(0)
    for left, right, hits in cells(arc):
        width = right-left
        value, pieces = envelope(candidates(hits, width), width)
        cost = width*sum(abs(a[2]-b[2]) for a, b in zip(hits, hits[1:]))
        rows.append(dict(cell=[left, right], crossings=len(hits), pieces=pieces,
                         signed_bound=value, variation_area=cost))
        total += value
        variation += cost
    path = sum(integral(a, b) for a, b in zip(arc, arc[1:]))
    bound = total+max(abs(y) for x, y in arc)*abs(arc[-1][0]-arc[0][0])
    ok = abs(path) <= bound and all(0 <= r["signed_bound"] <= r["variation_area"]
                                   for r in rows)
    return dict(test="A27", lemma="L50", status="Proof draft", cells=rows,
                integrated_discrepancy=total, integrated_variation=variation,
                path_integral=path, bound=bound, verified=ok)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON path or - for standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        report = check(json.loads(raw, parse_float=F))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
