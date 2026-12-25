"""Numerical replay of saved spiral roots and estimates using only Python."""
from ast import literal_eval
from cmath import exp
from itertools import permutations
from math import atan, hypot, log, log2, pi, prod, sqrt
from pathlib import Path


C = pi / (2 * log(2))
L = hypot(1, C)
T = 2 * L + pi / 2


def point(t):
    """Return position and tangent in arclength units, away from joins."""
    if L < t < T - L:
        z = exp(1j * (t - L))
        return z, 1j * z
    r = min(t, T - t) / L
    z = exp(1j * C * log(r))
    tangent = z * (1 + 1j * C) / L
    return (r * z, tangent) if t < L else (1j * r * z, -1j * tangent)


def determinant(matrix):
    total = 0.0
    for p in permutations(range(4)):
        inversions = sum(x > y for j, y in enumerate(p) for x in p[:j])
        total += (-1)**inversions * prod(matrix[i][p[i]] for i in range(4))
    return total


def check_row(line):
    summary, values = line.split('[', 1)
    fields = summary.replace('=', ' ').split()
    side, margin, det, h = map(float, fields[1::2])
    times, saved = literal_eval('[' + values.replace('] [', '], ['))
    assert len(times) == len(saved) == 4 and all(0 < t < T for t in times)
    assert times == sorted(times)
    coords, tangents = zip(*(point(t) for t in times))
    assert max(abs(u-v) for u, v in zip(saved, coords)) < 1e-12
    # Consecutive sides rotate through a quarter turn.
    sides = [v-u for u, v in zip(coords, coords[1:]+coords[:1])]
    assert max(abs(sides[j]-1j*sides[j-1]) for j in range(4)) < 3e-9
    assert abs(side - abs(sides[0])) < 5.1e-7 and side > 0
    m = min(abs(t-u) for t in times for u in (0, L, T-L, T))
    assert abs(margin - m) < 5.1e-5 and m > 0
    gaps = [abs(t-u)/T for t, u in zip(times[:2], times[2:])]
    assert abs(h - max(min(g, 1-g) for g in gaps)) < 5.1e-7
    cols = []
    for j, tangent in enumerate(tangents):
        u = (-1)**j * tangent
        v = (-1j, 1, 1j, -1)[j] * tangent
        cols.append((u.real, u.imag, v.real, v.imag))
    assert abs(determinant(cols) - det) < 5.1e-7 and abs(det) > 1
    return tuple(times)


def main():
    *rows, count = Path(__file__).with_name('roots.txt').read_text().splitlines()
    assert len(rows) == int(count) == 6
    samples = [check_row(row) for row in rows]
    assert len(set(samples)) == len(rows)
    assert abs(abs(point(samples[0][0])[0]-point(samples[0][1])[0])-1/sqrt(5)) < 1e-9
    rho, eps = 1/50, 1/2000
    theta = atan(.5) - pi/4 * log2(5/4)
    assert .2 < theta < .22
    assert .5*((3+sqrt(2))*L**2*exp(rho).real+sqrt(5)) < 16
    assert 16*rho**2 + 4*sqrt(5)*eps < .01088 < rho/1.5
    assert sqrt(2/5) - rho - L*(exp(rho).real-1)/sqrt(5) - 2*eps > .58
    for x in [-rho, rho]:
        assert .411 < (pi/2-theta-x+L*(1-exp(x).real/sqrt(5)))/T < .425
    print("Six stored spiral samples and local estimates passed numerical replay.")


if __name__ == '__main__':
    main()
