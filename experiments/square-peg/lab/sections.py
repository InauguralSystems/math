#!/usr/bin/env python3
"""A29 / L52. Status: Proof draft. Check winding sections of a vertical return."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from cancellation import candidates, envelope
from endpoint import direct_winding
from slices import cells, read_arc
from variation import integral


def absolute_affine(left, right, a, b):
    """Integrate the absolute value of the line with endpoint values a and b."""
    left, right, a, b = map(F, (left, right, a, b))
    if a*b < 0:
        zero = left + (right-left)*a/(a-b)
        return ((zero-left)*abs(a) + (right-zero)*abs(b))/2, zero
    return (right-left)*(abs(a)+abs(b))/2, None


def section(arc, left, right, hits):
    """Compare time-ordered jumps with winding in height-ordered bands."""
    width = right-left
    mid = (left+right)/2
    sign = 1 if mid > arc[0][0] else -1
    if len(hits) % 2 or any(h[1] != sign*(-1)**i for i, h in enumerate(hits)):
        raise ValueError("expected paired crossings away from vertex levels")
    # Each pair bounds an excursion away from the return line. On the left
    # its ordinate jump has the opposite sign to the winding contribution.
    pairs = list(zip(hits[::2], hits[1::2], strict=True))
    jumps = [(sign*(b[2]-a[2]), sign*(b[3]-a[3])) for a, b in pairs]
    height = sum(h for h, _ in jumps)
    slope = sum(m for _, m in jumps)
    limits = [height-slope*width/2, height+slope*width/2]
    absolute, zero = absolute_affine(left, right, *limits)

    bands = []
    signed = mass = band_slope = F(0)
    matches = True
    for low, high in pairwise(sorted(hits, key=lambda h: h[2])):
        # In each open band the winding is constant. Band heights are affine.
        y0, y1 = low[2], high[2]
        y = (y0+y1)/2
        count = direct_winding(arc, (mid, y))
        indicators = sum((a[2] < y < b[2]) - (b[2] < y < a[2]) for a, b in pairs)
        matches &= count == sign*indicators
        band_slope += count*(high[3]-low[3])
        signed += count*(y1-y0)*width
        mass += abs(count)*(y1-y0)*width
        bands.append(dict(heights=[y0, y1], winding=count))

    discrepancy, _ = envelope(candidates(hits, width), width)
    variation = width*sum(abs(a[2]-b[2]) for a, b in pairwise(hits))
    checks = dict(counts=matches, signed_identity=(width*height == signed and slope == band_slope),
                  section_bounds=(abs(signed) <= absolute <= min(discrepancy, mass)),
                  variation_bound=(max(mass, discrepancy) <= variation))
    return dict(cell=[left, right], side="right" if sign == 1 else "left",
                signed_jumps_at_midpoint=[h for h, _ in jumps],
                density_limits=limits, interior_zero=zero, bands_at_midpoint=bands,
                jump_integral=width*height, winding_integral=signed,
                absolute_section=absolute, absolute_winding=mass,
                discrepancy=discrepancy, variation=variation, checks=checks)


def check(data):
    arc = read_arc(data)
    if arc[0][0] != arc[-1][0]:
        raise ValueError("the selected arc must return to the same vertical line")
    rows = [section(arc, *cell) for cell in cells(arc)]

    def total(field):
        return sum((r[field] for r in rows), F(0))

    direct = sum(integral(a, b) for a, b in pairwise(arc))
    jumps = total("jump_integral")
    signed = total("winding_integral")
    verified = (jumps == signed == -direct and all(all(r["checks"].values()) for r in rows))
    return dict(test="A29", lemma="L52", status="Proof draft", return_line=arc[0][0],
                cells=rows, path_integral=direct, jump_integral=jumps, winding_integral=signed,
                absolute_section=total("absolute_section"), absolute_winding=total("absolute_winding"),
                integrated_discrepancy=total("discrepancy"), integrated_variation=total("variation"),
                verified=verified)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON path or - for standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        report = check(json.loads(raw, parse_float=F))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
