"""Proof draft A13. Locate a narrow burst or a failed transport inequality."""
from fractions import Fraction as F
import sys

from crossings import compare
from returns import main, max_return, oscillation, profile
from search import _number


def depth(b):
    """40 + 3 ceil(log2 b) by integer arithmetic, b >= 10."""
    return 40 + 3*((b.numerator-1)//b.denominator).bit_length()


def transport(knots, left, right, loss, limit):
    """Follow a separated high pair until the first failed A11 inequality."""
    a, b = left
    fixed = oscillation(knots, a, b)
    for k in range(1, limit+1):
        c, d = right
        image = (2*c-b, 2*d-a)
        if b >= c or (d-c)**2 >= a*image[0]:
            raise ArithmeticError("Unexpected separation or width failure")
        required = min(fixed, oscillation(knots, c, d))-loss
        actual = oscillation(knots, *image)
        if actual < required:
            return {"test": "A11 transport", "status": "certified",
                    "step": k, "I": left, "J": right, "image": image,
                    "required": required, "actual": actual}
        right = image
    raise ArithmeticError("Separated high intervals reached the outer band")


def check(data):
    if not isinstance(data, dict):
        raise ValueError("Provide knots and scale")
    u = _number(data["scale"])
    stop = F(101, 100)*u
    knots, _, _ = profile(dict(data, burst=[u, stop]))
    if max(r for r, _ in knots) <= 4*stop:
        raise ValueError("Maximum squared radius must exceed 4.04 times the scale")
    returns = max_return(knots, u/2)
    c = returns[0]
    outer = oscillation(knots, stop, 3*u)
    m = depth(outer+c+10)
    loss = 4*(c+1)
    cutoff = outer+(m+4)*loss+1
    trace = []
    a, b = u, stop
    while True:
        result = compare(knots, a, b, u, returns)
        trace.append([a, b, result["H"]])
        if result["status"] == "certified" or (b-a)*2**m <= u:
            break
        width = (b-a)/8
        children = [(a+i*width, a+(i+1)*width) for i in range(8)]
        values = [oscillation(knots, *child) for child in children]
        high = [i for i, value in enumerate(values) if value > cutoff]
        if not high:
            high = [values.index(max(values))]
        first, last = children[high[0]], children[high[-1]]
        if high[-1]-high[0] >= 2:
            result = transport(knots, first, last, loss, m+4)
            break
        a, b = first[0], last[1]
    return {"test": "A13", "status": result["status"], "V": outer,
            "C": c, "m": m, "high_above": cutoff, "retained": trace,
            "comparison": result}


if __name__ == "__main__":
    sys.exit(main(check, __doc__))
