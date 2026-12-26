"""Exact arithmetic for supplied circle lifetimes and companion bounds.

The inputs must be justified independently. No geometric or spectral data
are inferred from samples. See notes/circleequality.md and notes/sideorders.md.
"""
from fractions import Fraction as F


def _rational(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, F)):
        raise ValueError("expected an exact rational number")
    try:
        return F(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid rational number") from exc


def circle_bounds(radius, lifetime, ratio=1):
    """Return the two action bounds at a positive radius for a fixed ratio."""
    r, b, k = map(_rational, (radius, lifetime, ratio))
    if min(r, k) <= 0 or b < 0:
        raise ValueError("positive radius and ratio, nonnegative lifetime required")
    q = k*r*r/2
    return min(b, q), b+q


def companion_bounds(largest, lifetime, intervals):
    """Bound the action at the final radius, with lifetime B at that radius.

    Rows (right, shorter_upper, longer_lower) cover consecutive intervals
    starting at the largest square side, or 0 under square exclusion.
    A longer_lower of None means no longer companion a.e. on this interval.
    With no information about longer companions use 0, never None.
    """
    a, b = map(_rational, (largest, lifetime))
    if min(a, b) < 0:
        raise ValueError("negative side or lifetime")
    shorter = longer = a*a/2
    for right, shorter_upper, longer_lower in intervals:
        end, high = map(_rational, (right, shorter_upper))
        if end <= a or high < 0:
            raise ValueError("increasing radii and nonnegative bounds required")

        # Integral of min(t, high). The switch can lie outside the interval.
        cut = max(a, min(end, high))
        shorter += (cut*cut-a*a)/2 + (end-cut)*high
        if longer_lower is None:
            longer = None
        else:
            low = _rational(longer_lower)
            if low < 0:
                raise ValueError("negative companion bound")
            if longer is not None:
                # Integral of max(t, low), with the opposite order of pieces.
                cut = max(a, min(end, low))
                longer += (cut-a)*low + (end*end-cut*cut)/2
        a = end
    return b if longer is None else min(b, longer), b+shorter
