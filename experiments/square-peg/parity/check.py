"""Replay all three certificates directly from the supplied subdivision."""
import csv
from collections import defaultdict
from math import factorial
from pathlib import Path

from loop_certificate import Q
from loop_certificate import L, SQ, U, I, pair
import reach

# Fractional clock offset, clearance bound, cells, maximum depth, winding.
cases = [
    (Q(1, 3), Q(1, 100), 148, 14, 0),
    (Q(3, 10), Q(1, 400), 161, 14, 1),
    (Q(7, 25), Q(1, 5000), 226, 18, 2),
]


def check_bounds():
    # Upper bounds for the Taylor remainders used in the fixed-point library.
    assert 4**65 * U < factorial(65)
    r = Q(34, 100)
    assert 2*r**97 / (97*(1-r*r)) < Q(1, 10**44)
    K = (1 + (L + I(1)/SQ)*(L + I(1)/SQ)).sqrt()
    assert K.b * 100 < 334 * U
    assert (K*(2 + SQ)).b < 12 * U
    assert Q(1, 5) - Q(2, 1200) > Q(198, 1000)


def replay(d, margin, count, depth, winding, cells):
    assert len(cells) == count and max(h for n,h,j in cells) == depth
    left = Q(0)
    turns = 0
    prev = cells[-1][-1]
    for n,h,j in cells:
        width = Q(1, 2**h)
        assert left == n*width
        x, y = pair(left + width/2, d)
        val = (x.a, y.a, -x.b, -y.b)[j]
        assert Q(val, U) > 54*width/2 + margin
        turn = (j - prev) % 4
        assert turn != 2
        turns += -1 if turn == 3 else turn
        prev = j
        left += width
    assert left == 1 and turns == 4*winding
    print(f"Offset {d}   {count} cells   W = {winding}   parity = {(1+winding)%2}")


if __name__ == "__main__":
    check_bounds()
    table = defaultdict(list)
    with Path(__file__).with_name('loop_cells.csv').open(newline='') as f:
        for d,n,h,face in list(csv.reader(f))[1:]:
            j = ['x+', 'y+', 'x-', 'y-'].index(face)
            table[Q(d)].append((int(n), int(h), j))
    assert set(table) == {row[0] for row in cases}
    for row in cases:
        replay(*row, table[row[0]])
    assert reach.check() == (2173, 12)
    print("All clearance, winding and chord checks passed.")
