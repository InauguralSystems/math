#!/usr/bin/env python3
"""Proof draft A62 / L85. Split signed interior degrees by insertion arc."""
import argparse
import json
from fractions import Fraction as F
from itertools import pairwise
import sys

from crosscuts import path
from endpoint import direct_winding
from orders import check
from variation import restrict


def _pairs(word):
    return [a+b for a, b in pairwise(word+word[0])]


def _arc_windings(ring, n, arcs, contact):
    times = contact["sample_times"]
    point = contact["vertices"]["C"]
    result = {}
    for u, v in arcs:
        a = times[u] % 1
        b = a+(times[v]-a) % 1
        points = [p for _, p in restrict(ring, [a*n, b*n])]
        result[u+v] = direct_winding(points, point)
    if sum(result.values()) != int(contact["c_inside"]):
        raise ArithmeticError("arc windings disagree with full winding")
    return result


def _row(ring, n, row):
    arcs = _pairs(row["order"])
    out = dict(triangle=row["order"], gap=row["retained"], threshold=row["threshold"],
               interior_degree=row["interior_degree"], comparison=row["comparison"]["status"])
    if row["status"] == "square_at_gap":
        return dict(out, witness=next(c["boundary_square"] for c in row["contacts"]
                                      if c["boundary_square"]))
    contacts = [dict(times=c["sample_times"], degree=c["signed_degree"],
                     winding=_arc_windings(ring, n, arcs, c)) for c in row["contacts"]]
    totals = {arc: sum(c["degree"]*c["winding"][arc] for c in contacts) for arc in arcs}
    out.update(contacts=contacts, mixed=totals)
    if out["comparison"] == "verified":
        groups = {key: [] for key in arcs}
        for entry in row["comparison"]["labelings"]:
            word = entry["order"]
            i = word.index("C")
            key = word[i-1]+word[(i+1) % 4]
            groups[key].append(dict(square=entry["square"], first=entry["first"],
                                    degree=entry["local_degree"]))
        counts = {key: sum(x["degree"] for x in group) for key, group in groups.items()}
        if totals != counts:
            raise ArithmeticError(f"arc comparison failed at {row['name']}: {totals} vs {counts}")
        out.update(square_sums=counts, labelings=groups)
    else:
        out.update(reasons=row["comparison"]["reasons"])
    return out


def insertions(data):
    report = check(data, squares=True, all_chords=True)
    p = path(data["polygon"])
    if p[0] == p[-1]:
        p.pop()
    ring = p*2+p[:1]
    rows = {key: _row(ring, len(p), row) for key, row in report["orders"].items()}
    return dict(status="Proof draft", test="A62", lemma="L85", rows=rows,
                verified=sum(r["comparison"] == "verified" for r in rows.values())*3)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="polygon and gap JSON, or - for stdin")
    args = parser.parse_args(argv)
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = insertions(data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, default=str))
    return 0 if out["verified"] == 18 else 1


if __name__ == "__main__":
    sys.exit(main())
