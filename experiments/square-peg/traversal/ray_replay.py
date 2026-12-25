"""Reproduce the four supplied seeds and audit the same rational data."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from contextlib import redirect_stdout
import csv
from fractions import Fraction as F
import importlib.util
from io import StringIO
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def load_script():
    spec = importlib.util.spec_from_file_location("rays", HERE / "supplied" / "ray_casting.py")
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    return script


def circles(records):
    """Require four distinct directed records per positive square, each exactly once."""
    sides = set(records)
    if len(sides) != len(records):
        raise ValueError("duplicate directed side")
    disks = []
    while sides:
        a, d = next(iter(sides))
        dx, dy = a[0] - d[0], a[1] - d[1]
        b = a[0] - dy, a[1] + dx
        c = d[0] - dy, d[1] + dx
        orbit = {(a, d), (b, a), (c, b), (d, c)}
        if len(orbit) != 4 or not orbit <= sides:
            raise ValueError("zero side or incomplete cyclic orbit")
        sides -= orbit
        # Twice the center and four times the squared radius.
        disks.append((a[0] + c[0], a[1] + c[1], 2 * (dx**2 + dy**2)))
    return disks


def edge_counts(n, pieces):
    """Sweep both projections over every open cell of every polygon edge."""
    events = [Counter({0: 0, 1: 0}) for _ in range(n)]
    for i, j, _, _, (r, v), lo, hi, good in pieces:
        for edge, x, y in ((i, lo, hi), (j, r + v*lo, r + v*hi)):
            x, y = sorted((x, y))
            assert 0 <= x < y <= 1
            events[edge][x] += int(good)
            events[edge][y] -= int(good)
    cells = 0
    for changes in events:
        count = 0
        for t, change in sorted(changes.items()):
            count += change
            if t < 1:
                assert count > 0 and count % 2 == 1, (t, count)
                cells += 1
        assert count == 0
    return cells


def replay(seed):
    # Instrument a private module. No extra random draws or changes to return values.
    rays = load_script()
    original, contacts, covering = rays.three_corners, rays.contacts, rays.covering
    disks = []
    audit = dict(squares=0, edge_cells=0, disk_checks=0, outside_count_differs=0)

    def inspect(polygon):
        pieces, records = original(polygon)
        disks[:] = circles(records)
        audit["squares"] += len(disks)
        audit["edge_cells"] += edge_counts(len(polygon), pieces)
        return pieces, records

    def check_contacts(pieces, o, c, s):
        inside, total = contacts(pieces, o, c, s)
        assert total % 2 == 0
        audit["outside_count_differs"] += (total - inside != inside)
        return inside, total

    def check_cover(records, o, c, s):
        count = covering(records, o, c, s)
        if c == -s:  # Includes random draws at 135 degrees.
            x, y = o
            assert count == sum((2*x - u)**2 + (2*y - v)**2 < r for u, v, r in disks)
            audit["disk_checks"] += 1
        return count

    rays.three_corners, rays.contacts, rays.covering = inspect, check_contacts, check_cover
    output = StringIO()
    with redirect_stdout(output):
        rays.main(seed, 400)
    lines = output.getvalue().splitlines()
    assert len(lines) == 5 and lines[-1] == "ALL CHECKS PASS", lines
    used, dropped, skipped = map(int, re.fullmatch(
        r"(\d+) polygons used, (\d+) dropped, (\d+) trials skipped", lines[0]).groups())
    points, even, a_only = map(int, re.fullmatch(
        r"N\(X\) at (\d+) points: (\d+) even \(must be 0\). Control, corner A only: (\d+) even",
        lines[1]).groups())
    trials, wrong, ignore_b = map(int, re.fullmatch(
        r"identity in (\d+) trials: (\d+) failures \(must be 0\). Control, ignoring B: (\d+)",
        lines[2]).groups())
    busy = int(re.fullmatch(
        r"  trials by angle: 135: 1200, 180: 1200, 90: 1200, random: 1200 \| with something to count: (\d+)",
        lines[3]).group(1))
    assert (used, skipped, points, even, trials, wrong) == (400, 0, 4000, 0, 4800, 0)
    assert a_only and ignore_b and audit["outside_count_differs"]
    return dict(seed=seed, polygons=used, dropped=dropped, skipped=skipped,
                points=points, even=even, a_only_even=a_only, trials=trials,
                wrong=wrong, ignoring_B_wrong=ignore_b, nonempty=busy, **audit)


def controls():
    a, b, c, d = (1, 0), (1, 1), (0, 1), (0, 0)
    good = [(a, d), (b, a), (c, b), (d, c)]
    assert circles(good) == [(1, 1, 2)]
    for bad in (good[:3] + [(a, d)], good[:3] + [(d, (0, 2))], [(a, a)]):
        try:
            circles(bad)
        except ValueError:
            continue
        raise AssertionError("bad square accepted")
    rays = load_script()
    o = (F(1, 2), F(-1, 2))
    for triangle, expected in (([(-2, 0), (5, 0), (4, 3)], (2, 2)),
                               ([(-3, 0), (3, 0), (-9, 4)], (0, 2))):
        pieces, records = rays.three_corners(triangle)
        assert rays.contacts(pieces, o, 0, 1) == expected
        assert not rays.inside(triangle, o) and rays.covering(records, o, 0, 1) == 0
    piece = (0, 1, None, None, (1, -1), 0, 1, True)
    assert edge_counts(2, [piece]) == 2
    try:
        edge_counts(2, [piece, (*piece[:5], F(1, 2), F(5001, 10000), True)])
    except AssertionError:
        return
    raise AssertionError("missed even interval")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    controls()
    with ProcessPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(replay, range(1, 5)))
    assert sum(r["dropped"] for r in rows) == 167
    with (HERE / "ray_replay.csv").open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print({k: sum(r[k] for r in rows) for k in rows[0] if k != "seed"})
