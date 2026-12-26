"""Exact signed coarea and consecutive-visit costs on polar profile prefixes."""
from fractions import Fraction as F
from itertools import pairwise
import sys

from radial import pair
from returns import main
from search import _number


def _prefix(knots, t):
    if not 0 <= t <= len(knots)-1:
        raise ValueError("Prefix time outside the profile")
    k = int(t)
    out = knots[:k+1]
    if t > k:
        (r, p), (s, q) = knots[k:k+2]
        out.append((r+(t-k)*(s-r), p+(t-k)*(q-p)))
    return out


def _lift(edge, level):
    (r, p), (s, q) = edge
    return p + (q-p)*(level-r)/(s-r)


def _abs_mean(x, y):
    """Mean absolute value of an affine function with endpoint values x,y."""
    if x*y < 0:
        return (x*x+y*y)/(2*(abs(x)+abs(y)))
    return (abs(x)+abs(y))/2


def _integrals(knots):
    end = knots[-1][0]
    direct = variation = first = record = F(0)
    for edge in pairwise(knots):
        (r, p), (s, q) = edge
        direct += (s-r)*(p+q)/2
        variation += abs(s-r)
        # Integrate g independently along the record-setting outward pieces.
        hi = min(end, s)
        if record < hi:
            first += (hi-record)*(_lift(edge, record)+_lift(edge, hi))/2
            record = hi
    return direct, variation, first


def _evaluate(knots, t):
    end = knots[-1][0]
    direct, variation, first = _integrals(knots)
    signed = unpaired = paired = cost = mass = supremum = F(0)
    witness = None
    levels = sorted({r for r, _ in knots})
    for a, b in pairwise(levels):
        width = b-a
        visits = []
        for i, edge in enumerate(pairwise(knots)):
            (r, _), (s, _) = edge
            if min(r, s) > a or max(r, s) < b:
                continue
            sign = 1 if s > r else -1
            if sign != (-1 if len(visits) % 2 else 1):
                raise ArithmeticError("Level crossings do not alternate")
            x, y = _lift(edge, a), _lift(edge, b)
            signed += sign*width*(x+y)/2
            visits.append((i, sign, x, y))

        odd = len(visits) % 2
        if odd != (b <= end):
            raise ArithmeticError("Visit parity disagrees with terminal squared radius")
        if odd:
            unpaired += width*(visits[0][2]+visits[0][3])/2
        for j, (left, right) in enumerate(pairwise(visits)):
            i, sign, x, y = left
            k, _, u, v = right
            dx, dy = x-u, y-v
            # Test all adjacent visits, including those outside this pairing.
            # Endpoint values are one-sided limits on the open level interval.
            if max(abs(dx), abs(dy)) > supremum:
                supremum = max(abs(dx), abs(dy))
                witness = {"band": (a, b), "segments": (i, k),
                           "limiting_level": a if abs(dx) >= abs(dy) else b}
            if j % 2 == odd:
                paired += sign*width*(dx+dy)/2
                cost += width*_abs_mean(dx, dy)
                mass += width

    if not (direct == signed == unpaired+paired and unpaired == first):
        raise ArithmeticError("Signed coarea or first-hit identity failed")
    if 2*mass != variation-end or not abs(paired) <= cost <= supremum*mass:
        raise ArithmeticError("Pair count or cancellation bound failed")
    return {"time": t, "end_squared_radius": end, "variation": variation,
            "direct": direct, "signed_coarea": signed, "first_hit": first,
            "paired": paired, "paired_cost": cost, "pair_mass": mass,
            "consecutive_sup": supremum, "supremum_witness": witness,
            "consecutive_bound_ok": supremum <= F(3, 2),
            "unit_bound_ok": supremum <= 1,
            "observed_bound": supremum*mass,
            "pair_bound_if_admissible": F(3, 2)*mass,
            "variation_bound_if_admissible": F(3, 4)*variation}


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("knots"), list):
        raise ValueError("Provide a list of [squared radius, turns] knots")
    knots = list(map(pair, data["knots"]))
    if len(knots) < 2 or knots[0][0] or any(r <= 0 for r, _ in knots[1:]):
        raise ValueError("Start at zero and supply positive squared radii thereafter")
    times = data.get("prefixes", [len(knots)-1])
    if not isinstance(times, list) or not times:
        raise ValueError("Supply a nonempty list of prefix times")
    rows = [_evaluate(_prefix(knots, t), t) for t in map(_number, times)]
    ok = all(row["consecutive_bound_ok"] for row in rows)
    return {"status": "certified" if ok else "inconclusive", "prefixes": rows}


if __name__ == "__main__":
    sys.exit(main(check, __doc__))
