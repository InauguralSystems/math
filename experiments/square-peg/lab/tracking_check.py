"""Optional full comparison against the two tracking archives in this repository."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
import json
from pathlib import Path

from search import search


def check_one(case):
    polygon, witnesses = case
    vertices = polygon["xy"]

    def point(index, fraction):
        t = F(fraction)
        if not 0 <= t <= 1:
            raise ValueError("Archived parameter outside segment")
        a, b = vertices[index], vertices[(index+1) % len(vertices)]
        return tuple((1-t)*x+t*y for x, y in zip(a, b))

    expected = {tuple(sorted(point(i, t) for i, t in quad)) for quad in witnesses}
    result = search(polygon)
    actual = {tuple(sorted(tuple(map(F, p)) for p in sq["vertices"].values()))
              for sq in result["squares"]}
    if not result["finite_list_complete"] or actual != expected or len(expected) != len(witnesses):
        raise ValueError(f'{polygon["id"]} missing {len(expected-actual)}, extra {len(actual-expected)}, '
                         f'continuous families {len(result["families"])}')
    stats = result["counts"]
    return polygon["id"], len(actual), stats["linear_systems"], stats["combinations"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--case", help="check one named polygon")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]/"tracking"
    cases = []
    for folder in (root/"results", root/"check/results"):
        stored = json.loads((folder/"witnesses.json").read_text())
        for poly in json.loads((folder/"inputs.json").read_text()):
            if args.case is None or poly["id"] == args.case:
                cases.append((poly, stored[poly["id"]]))
    if not cases or args.jobs < 1:
        parser.error("Choose a known case and a positive job count")
    cases.sort(key=lambda pair: len(pair[0]["xy"]), reverse=True)
    total = solved = possible = 0
    with ProcessPoolExecutor(max_workers=min(args.jobs, len(cases))) as pool:
        for name, count, systems, combinations in pool.map(check_one, cases):
            print(f"{name}  {count} squares  {systems}/{combinations} systems", flush=True)
            total += count
            solved += systems
            possible += combinations
    if not args.case and (len(cases), total) != (87, 9793):
        raise ValueError("Unexpected archive size")
    print(f"Matched {total} squares on {len(cases)} polygons. Solved {solved}/{possible} systems.")


if __name__ == "__main__":
    main()
