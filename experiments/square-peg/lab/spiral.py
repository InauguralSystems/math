#!/usr/bin/env python3
"""Check the finite spiral proof draft on exact piecewise linear profiles."""

import argparse
from bisect import bisect_right
from collections import deque
from dataclasses import dataclass
from fractions import Fraction as Q
import json
from math import ceil, floor, isqrt
from pathlib import Path
import sys


def number(value, name):
    if not isinstance(value, (int, Q, str)) or isinstance(value, bool):
        raise ValueError(f"{name} must be a rational number")
    try:
        return Q(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid rational number for {name}") from exc


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate field {key!r}")
        obj[key] = value
    return obj


def reject_constant(token):
    raise ValueError(f"invalid JSON number {token}")


def load_profile(text):
    """Parse JSON decimals directly as fractions, without a binary float step."""
    data = json.loads(text, parse_float=Q, parse_constant=reject_constant,
                      object_pairs_hook=unique_keys)
    if not isinstance(data, dict) or set(data) != {"k", "b", "knots"}:
        raise ValueError("expected precisely k, b and knots at the top level")
    k = number(data["k"], "k")
    if k <= 0 or k % 8:
        raise ValueError("k must be a positive multiple of eight")
    k = int(k)
    knots = data["knots"]
    if not isinstance(knots, list) or len(knots) < 2:
        raise ValueError("at least two knots are required")
    rows = []
    for i, knot in enumerate(knots):
        if not isinstance(knot, dict) or not {"t", "F"} <= set(knot) <= {"t", "F", "R", "psi"}:
            raise ValueError(f"knot {i} requires t and F, with optional R and psi")
        s = number(knot["t"], f"knots[{i}].t") / k
        f = number(knot["F"], f"knots[{i}].F")
        r = number(knot.get("R", f), f"knots[{i}].R")
        psi = number(knot.get("psi", 0), f"knots[{i}].psi")
        if rows and s <= rows[-1][0]:
            raise ValueError("knot times must increase strictly")
        if min(f, r) <= 0:
            raise ValueError("F and R must be positive")
        rows.append((s, f, r, psi))
    b = number(data["b"], "b") / k
    if not rows[0][0] <= b <= rows[-1][0]:
        raise ValueError("b must be in the supplied interval")
    times, values, radii, phases = zip(*rows)
    return Profile(k, b, Linear(times, values), radii, Linear(times, phases))


@dataclass(frozen=True)
class Linear:
    times: tuple
    values: tuple

    def __call__(self, s):
        if not self.times[0] <= s <= self.times[-1]:
            raise ValueError("evaluation outside the supplied interval")
        j = bisect_right(self.times, s)
        i = j - 1
        if s == self.times[i]:
            return self.values[i]
        u = (s - self.times[i]) / (self.times[j] - self.times[i])
        return self.values[i] + u * (self.values[j] - self.values[i])

    def breaks(self, lo, hi, *offsets):
        """Breakpoints for combinations of f(s + offset) on a closed interval."""
        points = {lo, hi}
        for shift in offsets:
            points.update(t - shift for t in self.times if lo < t - shift < hi)
        return sorted(points)


@dataclass(frozen=True)
class Profile:
    k: int
    B: Q
    f: Linear
    radii: tuple
    psi: Linear


def window_max(psi, width=605):
    """Exact maximum of |psi(u)-psi(v)| for |u-v| <= width, in scaled time."""
    # A vertex of a clipped knot rectangle uses two knots, or a knot and
    # a point exactly width away. Deques give both extrema over prior knots.
    times, values = psi.times, psi.values
    low, high = deque(), deque()
    best = (Q(0), times[0], times[0])
    for i, t in enumerate(times):
        for queue, sign in ((low, 1), (high, -1)):
            while queue and times[queue[0]] < t - width:
                queue.popleft()
            while queue and sign * values[queue[-1]] >= sign * values[i]:
                queue.pop()
            queue.append(i)
            j = queue[0]
            best = max(best, (abs(values[i] - values[j]), times[j], t))
        for u in (t - width, t + width):
            if times[0] <= u <= times[-1]:
                best = max(best, (abs(values[i] - psi(u)), min(t, u), max(t, u)))
    return best


def injective(profile):
    """Test equality of radius and equality of phase modulo one over all segment pairs."""
    r = profile.radii
    if all(a > b for a, b in zip(r, r[1:])):
        return True
    phase = [profile.k * t + h for t, h in zip(profile.psi.times, profile.psi.values)]
    for i in range(len(r) - 1):
        dr, da = r[i + 1] - r[i], phase[i + 1] - phase[i]
        if dr == 0 and not 0 < abs(da) < 1:
            return False
        for j in range(i + 1, len(r) - 1):
            if max(r[i:i+2]) < min(r[j:j+2]) or max(r[j:j+2]) < min(r[i:i+2]):
                continue
            # On [0,1]^2, equal radius cuts out a point, segment or entire
            # square. The phase difference has its extrema at the vertices.
            ds, db = r[j + 1] - r[j], phase[j + 1] - phase[j]
            if dr == ds == 0:
                vertices = {(u, v) for u in (0, 1) for v in (0, 1)}
            else:
                vertices = set()
                for h in (0, 1):
                    if ds:
                        vertices.add((h, (r[i+h] - r[j]) / ds))
                    if dr:
                        vertices.add(((r[j+h] - r[i]) / dr, h))
                vertices = {(u, v) for u, v in vertices if 0 <= u <= 1 and 0 <= v <= 1}
            offsets = {point: phase[j] + db * point[1] - phase[i] - da * point[0]
                       for point in vertices}
            lo, hi = min(offsets.values()), max(offsets.values())
            if j > i + 1:
                if ceil(lo) <= floor(hi):
                    return False
            else:
                # The shared parameter (1,0) is the only allowed zero.
                if lo <= -1 or hi >= 1 or lo < 0 < hi:
                    return False
                if any(d == 0 and point != (1, 0) for point, d in offsets.items()):
                    return False
    return True


def witnesses(profile):
    """Compute the last 10% drop and the two strict signs of equation (1)."""
    f, B = profile.f, profile.B
    A, V = f.times[0], f.times[-1]
    L, eta = B + 3000, Q(1, 100) / (V - A)
    right, positive = B, f(B + 300) - Q(9, 10) * f(B)
    for left in reversed(f.breaks(A, B, 0, 300)[:-1]):
        value = f(left + 300) - Q(9, 10) * f(left)
        if value <= 0:
            x = left - value * (right - left) / (positive - value)
            break
        right, positive = left, value
    else:
        raise ArithmeticError("the required 10% drop was not located")

    def diff(s, shift):
        return f(s) + f(s + 605) - 2 * f(s + shift)

    p = max(f.breaks(x, L, 0, 300, 605), key=lambda s: diff(s, 300))
    q = min(f.breaks(L, V - 605, 0, 302, 605), key=lambda s: diff(s, 302))
    p_margin = diff(p, 300) - eta * f(x)
    q_margin = -diff(q, 302) - eta * f(B)
    if min(p_margin, q_margin) <= 0 or f(x + 300) != Q(9, 10) * f(x):
        raise ArithmeticError("the required signed margins were not established")
    return {"x": x, "p": p, "q": q, "p_margin": p_margin, "q_margin": q_margin}


def square_root(r):
    a, b = isqrt(r.numerator), isqrt(r.denominator)
    if a * a == r.numerator and b * b == r.denominator:
        return str(Q(a, b))
    return f"sqrt({r})"


def check(profile):
    k, B, f = profile.k, profile.B, profile.f
    A, V = f.times[0], f.times[-1]
    report = {"status": "inconclusive", "failed": []}
    failed = report["failed"]
    if B < A + 300:
        failed.append("b must be at least a + 300k")
    if B + 9000 >= V:
        failed.append("b + 9000k must be strictly below v")
    if failed:
        return report
    if any(u < v for u, v in zip(f.values, f.values[1:])):
        failed.append("F must be nonincreasing")
    if f(A + 300) > Q(9, 10) * f(A):
        failed.append("initial 10% drop missing")
    if f(B + 9000) < Q(9999, 10000) * f(B):
        failed.append("plateau loses more than 0.01%")
    if f(V) != Q(9, 10) * f(B):
        failed.append("F(v) must equal 0.9 F(b) exactly")

    # The two relative-error bounds become affine inequalities on each segment.
    err, when = max((abs(r / ref - 1), k * t)
                    for t, r, ref in zip(f.times, profile.radii, f.values))
    cap = Q(1, 1000) / (V - A)
    swing, u, v = window_max(profile.psi)
    report["measurements"] = {
        "N": V - A, "F_b": f(B),
        "radius_squared_error": err, "radius_squared_limit": cap, "error_at_t": when,
        "phase_swing": swing, "phase_limit": Q(k, 8), "phase_pair_t": [k * u, k * v],
    }
    if err > cap:
        failed.append("relative squared-radius error exceeds 1/(1000N)")
    if swing > Q(k, 8):
        failed.append("phase swing exceeds k/8 in a 605k window")
    if failed:
        return report
    report["scaled_witnesses"] = witnesses(profile)
    simple = injective(profile)
    bound = Q(36, 25) * f(B)
    report.update(status="pass", injective=simple, distinct_squares_at_least=(k // 2)**3 if simple else 1,
                  side_strictly_above=square_root(bound), side_squared_strictly_above=bound)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", help="JSON profile, or - to read standard input")
    args = parser.parse_args(argv)
    try:
        text = sys.stdin.read() if args.profile == "-" else Path(args.profile).read_text(encoding="utf-8")
        report = check(load_profile(text))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
