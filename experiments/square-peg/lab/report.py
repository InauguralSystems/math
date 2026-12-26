"""Render exact search results for one or more polygonal inputs to offline HTML."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

import annuli
import search

TEMPLATE = Path(__file__).with_name("viewer.html")


def dataset(item, name, limit):
    data = search.expand_polygon(item)
    result = search.search(data, either_order=True, max_cases=limit)
    tests = annuli.check(data) if "r" in data and "d" in data else None
    paths = {k: [[float(F(x)), float(F(y))] for x, y in data[k]]
             for k in ("P", "P1", "P2", "Q", "T") if k in data and
             (k not in ("Q", "T") or data[k] != data.get("P"))}
    return dict(name=str(item.get("id", name)), paths=paths, checks=tests, report=result)


def render(inputs, limit=2000000):
    records = []
    for path in inputs:
        batch = json.loads(path.read_text(encoding="utf-8"), parse_float=F)
        if isinstance(batch, list):
            if not batch:
                raise ValueError("Empty batch")
            for i, item in enumerate(batch):
                records.append(dataset(item, f"{path.stem} {i+1}", limit))
        else:
            records.append(dataset(batch, path.stem, limit))
    payload = json.dumps(records, allow_nan=False, separators=(",", ":")).replace("<", r"\u003c")
    return TEMPLATE.read_text(encoding="utf-8").replace("/*records*/[]", payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    parser.add_argument("--max-cases", type=int, default=2000000, help="per input")
    args = parser.parse_args()
    if args.output.resolve() in [p.resolve() for p in args.inputs+[TEMPLATE]]:
        parser.error("Use a separate output file")
    try:
        args.output.write_text(render(args.inputs, args.max_cases), encoding="utf-8")
    except (ValueError, OSError, KeyError, OverflowError, ZeroDivisionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
