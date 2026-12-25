#!/usr/bin/env python3
"""Read a based polygonal loop in C minus {0, 1} using exact rational cuts.

Letters a,b denote positive meridians of 0,1 and A,B their inverses.
See WORD.md for the basis, input format and scope of the support test.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from typing import Iterable, TextIO

Point = tuple[Fraction, Fraction]
BASE = (Fraction(0), Fraction(1))
LETTERS = frozenset("aAbB")


def _rational(value: object) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str, Fraction)):
        raise ValueError("expected a rational number or a quoted fraction")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid rational coordinate {value!r}") from exc


def _vertices(loop: object) -> list[Point]:
    if not isinstance(loop, (list, tuple)) or len(loop) < 2:
        raise ValueError("loop must have at least two vertices, including the return")
    points: list[Point] = []
    for i, point in enumerate(loop):
        if not isinstance(point, (list, tuple)) or len(point) != 2:
            raise ValueError(f"loop[{i}] must be a pair [x,y]")
        try:
            points.append((_rational(point[0]), _rational(point[1])))
        except ValueError as exc:
            raise ValueError(f"loop[{i}] {exc}") from exc
    if points[0] != BASE or points[-1] != BASE:
        raise ValueError("loop must start and end at [0,1]")
    return points


def _segment_letters(p: Point, q: Point, index: int) -> str:
    x, y = p
    u, v = q
    if x == u:
        if x in (0, 1) and min(y, v) <= 0 <= max(y, v):
            raise ValueError(f"edge {index} meets puncture {x}")
        return ""

    # Scan cuts in travel order. At x=c use c+epsilon for a positive
    # infinitesimal epsilon. This also handles vertices lying along a cut.
    right = u > x
    lo, hi = (x, u) if right else (u, x)
    cuts = ((0, "a"), (1, "b")) if right else ((1, "B"), (0, "A"))
    result = ""
    for c, letter in cuts:
        if lo <= c <= hi:
            height = y + (v - y) * (c - x) / (u - x)
            if height == 0:
                raise ValueError(f"edge {index} meets puncture {c}")
            if height < 0 and c < hi:
                result += letter
    return result


def crossing_word(loop: object) -> str:
    """Return the unreduced cut crossings of a closed, based rational loop."""
    points = _vertices(loop)
    return "".join(
        _segment_letters(p, q, i)
        for i, (p, q) in enumerate(zip(points, points[1:]))
    )


def reduce_word(letters: Iterable[str]) -> str:
    """Cancel adjacent inverses, keeping the given basepoint."""
    stack: list[str] = []
    for letter in letters:
        if letter not in LETTERS:
            raise ValueError(f"invalid letter {letter!r}")
        if stack and stack[-1] == letter.swapcase():
            stack.pop()
        else:
            stack.append(letter)
    return "".join(stack)


def analyze_loop(loop: object) -> dict[str, object]:
    """Compute the based word, both winding numbers and the support test."""
    raw = crossing_word(loop)
    word = reduce_word(raw)
    generators = set(word.lower())
    possible = []
    if "a" not in generators:
        possible.append("P")
    if "b" not in generators:
        possible.append("Q")
    return {
        "crossings": raw,
        "word": word,
        "exponent_sums": {c: word.count(c) - word.count(c.upper()) for c in "ab"},
        "meridian_power": bool(possible),
        "possible_support_endpoints": possible,
    }


def example(name: str) -> dict[str, list[list[int | str]]]:
    """Produce exact input data with small diamond meridians and straight stems."""
    words = {"identity": "aA", "power": "bb", "commutator": "abAB"}
    loop: list[list[int | str]] = [[0, 1]]
    for letter in words[name]:
        x = int(letter.lower() == "b")
        start = [x, "1/4"]
        cycle = [start, [f"{4*x-1}/4", 0], [x, "-1/4"], [f"{4*x+1}/4", 0], start]
        loop.extend(cycle if letter.islower() else cycle[::-1])
        loop.append([0, 1])
    return {"loop": loop}


def _reject_constant(value: str) -> None:
    raise ValueError(f"nonfinite JSON number {value!r}")


def read_loop(stream: TextIO) -> object:
    """Read decimal JSON tokens as fractions without rounding through floats."""
    data = json.load(stream, parse_float=Fraction, parse_constant=_reject_constant)
    if not isinstance(data, dict) or "loop" not in data:
        raise ValueError("expected a JSON object containing 'loop'")
    return data["loop"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("file", nargs="?", help="JSON file, or - for standard input")
    source.add_argument("--example", choices=("identity", "power", "commutator"))
    parser.add_argument(
        "--show-input", action="store_true", help="print the selected example as input JSON"
    )
    args = parser.parse_args(argv)
    if args.show_input and args.example is None:
        parser.error("--show-input requires --example")
    try:
        if args.example is not None:
            data = example(args.example)
            if args.show_input:
                print(json.dumps(data))
                return 0
            loop = data["loop"]
        elif args.file in (None, "-"):
            loop = read_loop(sys.stdin)
        else:
            with open(args.file, encoding="utf-8") as stream:
                loop = read_loop(stream)
        print(json.dumps(analyze_loop(loop), indent=2))
    except (OSError, ValueError, OverflowError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
