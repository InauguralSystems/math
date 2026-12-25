#!/usr/bin/env python3
"""A44 / L67. Status: Proof draft. Synthetic binary trace occupancy and Green limits."""
import argparse
from bisect import bisect_right
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

import primitives as prim


def curl_table(raw, end):
    if not isinstance(raw, list) or len(raw) < 2 or any(
            not isinstance(row, (list, tuple)) or len(row) != 2 for row in raw):
        raise ValueError("curl needs [time, value] pairs from 0 to the period")
    times = prim._times([t for t, _ in raw], "curl")
    values = [prim._number(v) for _, v in raw]
    if times[-1] != end or values[-1] != values[0]:
        raise ValueError("curl must end at the period with its initial value")
    return times, values


def variation(values):
    return sum((abs(x-y) for x, y in pairwise(values+values[:1])), F(0))


def limits(area, target, curl, bulk):
    # Work on the density and test breakpoints alone, independently of switches.
    times = sorted(set(area[0]+target[0]+curl[0]))
    rho, green, strong = [], bulk, F(0)
    for a, b in pairwise(times):
        p, q = prim._rate(area, a), prim._rate(target, a)
        r = q/p if p else F(0)
        rho.append(r)
        strong += 2*q*(1-r)*(b-a)
        green += q*(b-a)*(prim._value(curl, a)+prim._value(curl, b))/2
    jumps = {t: y-x for t, x, y in zip(times[1:-1], rho, rho[1:]) if x != y}
    return dict(l1=strong, green=green, strong_convergence=strong == 0,
                rho_variation=variation(rho), curl_variation=variation(curl[1])), jumps


def experiment(model, area, target, curl, bulk, limit, jumps, pattern, details):
    schedule = []
    for i, cell in enumerate(model["cells"]):
        a, b = cell["interval"]
        early = pattern == "early" or (pattern == "alternating" and i % 2 == 0)
        on = [a, cell["switch"]] if early else [cell["late_target_start"], b]
        schedule.append(dict(interval=[a, b], on=on, early=early))

    grid = sorted(set(curl[0]) | {r["time"] for r in model["knots"]})
    # E(t) is the observed minus target mass accumulated up to t.
    error = {grid[0]: F(0)}
    l1 = F(0)
    green = bulk
    for a, b in pairwise(grid):
        index = bisect_right(model["mesh"], a)-1
        start, stop = schedule[index]["on"]
        bit = int(start <= a < stop)
        p, q = prim._rate(area, a), prim._rate(target, a)
        error[b] = error[a]+(b-a)*(bit*p-q)
        l1 += (b-a)*abs(bit*p-q)
        green += (b-a)*bit*p*(prim._value(curl, a)+prim._value(curl, b))/2

    matches = True
    for row in model["knots"]:
        t = row["time"]
        i = min(bisect_right(model["mesh"], t)-1, len(schedule)-1)
        choice = "switched" if schedule[i]["early"] else "late_target"
        matches &= row["target"]-row[choice] == error[t]

    lo, hi = min(grid, key=error.get), max(grid, key=error.get)
    gap = error[hi]-error[lo]
    sup = max(-error[lo], error[hi])
    l1_parts = 2*sum((error[t]*dr for t, dr in jumps.items()), F(0))
    green_parts = -sum((error[a]+error[b])*(prim._value(curl, b)-prim._value(curl, a))/2
                       for a, b in pairwise(grid))
    l1_bound = gap*limit["rho_variation"]
    green_bound = gap*limit["curl_variation"]/2
    largest = model["error"]["largest_mesh_mass"]
    checks = dict(switch_primitives=matches, node_masses=all(error[t] == 0 for t in model["mesh"]),
                  discrepancy=(sup <= model["error"]["sharp_bound"] and gap <= 2*sup <= largest),
                  l1_identity=(l1-limit["l1"] == l1_parts),
                  l1_bound=(abs(l1_parts) <= l1_bound),
                  green_identity=(green-limit["green"] == green_parts),
                  green_bound=(abs(green_parts) <= green_bound))
    result = dict(cells=len(schedule), largest_cell_mass=largest, prefix_error=sup,
                  interval_error=gap, maximizing_arc=[lo, hi], wraps=lo > hi,
                  l1=l1, l1_error=l1_parts, l1_bound=l1_bound,
                  green=green, green_error=green_parts, green_bound=green_bound,
                  checks=checks)
    if details:
        result.update(schedule=schedule, prefix_discrepancy=list(error.items()))
    return result


def check(data, *, details=False):
    base = prim.check(data)
    mesh = base["mesh"]
    end = mesh[-1]
    counts = data.get("subdivisions", [1, 2, 4, 8, 16])
    if (not isinstance(counts, list) or not counts or
            any(type(n) is not int or n < 1 for n in counts) or
            any(a >= b for a, b in pairwise(counts))):
        raise ValueError("subdivisions must be strictly increasing positive integers")
    pattern = data.get("pattern", "alternating")
    if pattern not in ("early", "late", "alternating"):
        raise ValueError("pattern must be early, late or alternating")
    curl = curl_table(data.get("curl", [[0, 1], [end, 1]]), end)
    bulk = prim._number(data.get("bulk", 0))
    report = dict(test="A44", lemma="L67", status="Proof draft",
                  model="synthetic trace measures", area_mass=base["area_mass"],
                  target_mass=base["target_mass"], pattern=pattern, bulk=bulk,
                  density_violations=base["density_violations"], levels=[], verified=False)
    if not base["verified"]:
        return report
    area = prim._table(data["area"], "area", end)
    target = prim._table(data["target"], "target", end)
    limit, jumps = limits(area, target, curl, bulk)
    report["limits"] = limit
    for n in counts:
        refined = [a+(b-a)*i/n for a, b in pairwise(mesh) for i in range(n)]+[end]
        model = base if n == 1 else prim.check(dict(data, mesh=refined))
        row = experiment(model, area, target, curl, bulk, limit, jumps, pattern, details)
        report["levels"].append(dict(subdivisions=n, **row))
    report["verified"] = all(all(r["checks"].values()) for r in report["levels"])
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON path or - for standard input")
    parser.add_argument("--details", action="store_true", help="include all binary switches and errors")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        report = check(json.loads(raw, parse_float=F), details=args.details)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
