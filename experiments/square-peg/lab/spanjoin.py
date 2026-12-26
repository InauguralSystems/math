#!/usr/bin/env python3
"""Proof draft A146. Compare the smaller arm width to a limiting sector threshold."""
import argparse
import json
from pathlib import Path
import sys

from cornercone import _order, _ray
from endpoint import cross, dot


def _case(row, details):
    if not isinstance(row, list) or len(row) != 4:
        raise ValueError("supply the two extreme rays of each arm")
    a, b, c, d = map(_ray, row)
    if any(_order(p, q) < 0 for p, q in ((a, b), (c, d), (a, c), (b, d))):
        raise ValueError("check the order of the two arm intervals")
    x, y = dot(a, d), cross(a, d)
    if x+y < 0:
        raise ValueError("the total spread must be at most 135 degrees")
    # Vectors aligned with the threshold. Avoid tangent at the right angle.
    threshold = (x*x+y*y+x*y, y*y) if x >= 0 else (x+y, y-x)
    widths = [(dot(p, q), cross(p, q)) for p, q in ((a, b), (c, d))]
    signs = [int(z > 0)-int(z < 0) for z in (cross(w, threshold) for w in widths)]
    out = dict(passes=1 in signs, outgoing=signs[0] == 1, incoming=signs[1] == 1)
    if details:
        out.update(threshold=threshold, widths=widths, threshold_vs_width=signs)
    return out


def check(data, details=False):
    corners = data.get("corners") if isinstance(data, dict) else None
    if not isinstance(corners, list) or not corners:
        raise ValueError("give a nonempty list of corners")
    rows = [_case(row, details) for row in corners]
    return dict(status="Proof draft", corners=rows,
                all_supplied_corners_pass=all(row["passes"] for row in rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError) as exc:
        print(f"spanjoin: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
