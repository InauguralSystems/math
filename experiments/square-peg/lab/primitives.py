#!/usr/bin/env python3
"""Proof draft A39 (L62). Check the measure construction in a rational finite model."""
import argparse
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, F, str)):
        raise ValueError(f"expected a rational number, got {value!r}")
    try:
        return F(str(value)) if isinstance(value, float) else F(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid rational number {value!r}") from exc


def _times(values, name):
    if not isinstance(values, (list, tuple)) or not values:
        raise ValueError(f"{name} needs a nonempty array")
    times = list(map(_number, values))
    if times[0] != 0 or any(b <= a for a, b in pairwise(times)):
        raise ValueError(f"{name} times must start at 0 and increase strictly")
    return times


def _table(raw, name, end):
    if not isinstance(raw, (list, tuple)) or not raw or any(
            not isinstance(p, (list, tuple)) or len(p) != 2 for p in raw):
        raise ValueError(f"{name} needs [time, value] pairs")
    times = _times([p[0] for p in raw], name)
    values = [_number(p[1]) for p in raw]
    if name == "inner":
        if times[-1] != end or values[0] != 0:
            raise ValueError("inner must start at [0,0] and end at the final mesh time")
    elif times[-1] >= end:
        raise ValueError(f"all {name} density starts must precede the final mesh time")
    if name == "area" and min(values) < 0:
        raise ValueError("area density must be nonnegative")
    return times, values


def _rate(table, t):
    times, values = table
    return values[bisect_right(times, t)-1]


def _value(table, t):
    times, values = table
    i = bisect_left(times, t)
    if times[i] == t:
        return values[i]
    w = (t-times[i-1])/(times[i]-times[i-1])
    return values[i-1]+w*(values[i]-values[i-1])


def _prefix(table, times):
    values = [F(0)]
    for a, b in pairwise(times):
        values.append(values[-1]+(b-a)*_rate(table, a))
    return times, values


def _level(area, i, j, mass):
    """Closed set of times in the cell with the prescribed local area mass."""
    times, values = area
    level = values[i]+mass
    k = bisect_left(values, level, i, j+1)
    if values[k] == level:
        last = bisect_right(values, level, i, j+1)-1
        return [times[k], times[last]]
    # This level lies strictly inside a positive-density segment.
    w = (level-values[k-1])/(values[k]-values[k-1])
    t = times[k-1]+w*(times[k]-times[k-1])
    return [t, t]


def _cell(area, target, a, b):
    times, mu = area
    i, j = bisect_left(times, a), bisect_left(times, b)
    mass = mu[j]-mu[i]
    requested = target[1][j]-target[1][i]
    first, last = _level(area, i, j, requested)
    # The latest possible allocation of this same target mass witnesses
    # the sharp bound, independently of the supplied target's shape.
    late = _level(area, i, j, mass-requested)[0]
    error = requested-(_value(target, first)-target[1][i])
    return {"interval": [a, b], "area_mass": mass, "target_mass": requested,
            "switch_interval": [first, last], "switch": first,
            "max_error": error, "sharp_bound": min(requested, mass-requested),
            "late_target_start": late}


def _evaluate(area, target, inner, mesh, cells):
    # Include every slope change. The two auxiliary primitives are integrated
    # separately so their errors can be checked against the cell formulas.
    times = set(area[0])
    for cell in cells:
        times.update(cell["switch_interval"])
        times.add(cell["late_target_start"])
    result = []
    switched = late = F(0)
    for t in sorted(times):
        mu, nu, base = _value(area, t), _value(target, t), _value(inner, t)
        row = {"time": t, "area": mu, "target_mass": nu,
               "inner": base, "outer": base-mu, "target": base-nu}
        if cells:
            if result:
                previous = result[-1]
                a = previous["time"]
                cell = cells[bisect_right(mesh, a)-1]
                increment = mu-previous["area"]
                if a < cell["switch"]:
                    switched += increment
                if a >= cell["late_target_start"]:
                    late += increment
            row.update(switched=base-switched, late_target=base-late,
                       error=switched-nu, late_error=switched-late)
        result.append(row)
    return result


def _extrema(rows, name):
    lo = min(rows, key=lambda r: r[name])
    hi = max(rows, key=lambda r: r[name])
    return {"minimum": lo[name], "minimum_time": lo["time"],
            "maximum": hi[name], "maximum_time": hi["time"]}


def _checks(rows, names):
    checks = {}
    for name in names:
        checks["inner_minus_"+name+"_nondecreasing"] = all(
            p["inner"]-p[name] <= q["inner"]-q[name] for p, q in pairwise(rows))
        checks[name+"_minus_outer_nondecreasing"] = all(
            p[name]-p["outer"] <= q[name]-q["outer"] for p, q in pairwise(rows))
        checks[name+"_within_extremes"] = all(
            r["outer"] <= r[name] <= r["inner"] for r in rows)
    return checks


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object with area, target and mesh")
    mesh = _times(data.get("mesh"), "mesh")
    if len(mesh) < 2:
        raise ValueError("mesh must contain both endpoints")
    end = mesh[-1]
    area = _table(data.get("area"), "area", end)
    target = _table(data.get("target"), "target", end)
    inner = _table(data.get("inner", [[0, 0], [end, 0]]), "inner", end)
    starts = sorted(set(area[0]+target[0]+[end]))
    violations = []
    for a, b in pairwise(starts):
        p, q = _rate(area, a), _rate(target, a)
        if not 0 <= q <= p:
            violations.append({"interval": [a, b], "area_density": p, "target_density": q})

    times = sorted(set(starts+inner[0]+mesh))
    mu, nu = _prefix(area, times), _prefix(target, times)
    cells = [] if violations else [_cell(mu, nu, a, b) for a, b in pairwise(mesh)]
    rows = _evaluate(mu, nu, inner, mesh, cells)
    names = ["target"] + (["switched", "late_target"] if cells else [])
    checks = _checks(rows, names)
    checks["dominated"] = not violations
    periods = {name: rows[-1][name]-rows[0][name] for name in ["inner", "outer", *names]}
    checks["period_identities"] = (
        periods["inner"]-periods["outer"] == mu[1][-1] and
        periods["inner"]-periods["target"] == nu[1][-1])
    checks["period_in_range"] = periods["outer"] <= periods["target"] <= periods["inner"]

    result = {"test": "A39", "lemma": "L62", "status": "Proof draft",
              "verified": not violations, "model": "piecewise constant densities",
              "mesh": mesh, "area_mass": mu[1][-1], "target_mass": nu[1][-1],
              "period_increments": periods, "extrema": {n: _extrema(rows, n) for n in periods},
              "checks": checks, "density_violations": violations, "cells": cells,
              "error": None, "knots": rows}
    if violations:
        return result

    indices = {r["time"]: i for i, r in enumerate(rows)}
    checks["node_agreement"] = all(
        rows[indices[t]]["error"] == rows[indices[t]]["late_error"] == 0 for t in mesh)
    checks["period_agreement"] = periods["switched"] == periods["target"] == periods["late_target"]
    checks["nonnegative_error"] = all(r["error"] >= 0 and r["late_error"] >= 0 for r in rows)
    checks["switch_errors"] = True
    checks["sharp_bound_attained"] = True
    for cell in cells:
        a, b = cell["interval"]
        local = rows[indices[a]:indices[b]+1]
        at_switch = rows[indices[cell["switch"]]]
        checks["switch_errors"] &= (
            max(r["error"] for r in local) == cell["max_error"] == at_switch["error"])
        checks["sharp_bound_attained"] &= (
            max(r["late_error"] for r in local) == cell["sharp_bound"] == at_switch["late_error"])
    checks["bounds"] = all(
        0 <= c["max_error"] <= c["sharp_bound"] <= c["area_mass"]/2 for c in cells)
    largest = max(c["area_mass"] for c in cells)
    peak = max(rows, key=lambda r: r["error"])
    result["error"] = {"sup": peak["error"], "time": peak["time"],
                       "sharp_bound": max(c["sharp_bound"] for c in cells),
                       "half_mesh_mass": largest/2, "largest_mesh_mass": largest}
    if not all(checks.values()):
        raise ArithmeticError("inconsistent exact primitive checks")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
