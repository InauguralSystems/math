#!/usr/bin/env python3
"""Proof draft A98 / L121. Test angular charge requirements on A80's formal lists."""
import argparse
from itertools import combinations, product
import json
import sys

import formal


DEFAULT = {"diagonal": "K", "side-": "L", "side+": "T"}
# In each projection the arguments are ordered B,V,X. Swapping B,X
# reverses the degree and sends the sheet h to 1-h.
LISTS = {"diagonal+": ("x", "UPQ"), "diagonal-": ("z", "QPU"),
         "side-": ("x", "PUQ"), "side+": ("z", "PQU")}
GAPS = {frozenset(pair): gap for pair, gap in zip(("UP", "PQ", "UQ"), "xzy")}


def _sheet(row, name):
    return formal._sheet(row["labels"], name[:-1], LISTS[name][0])


def _transpose(label):
    h, b, x = label
    return 1-h, x, b


def _requirements(rows):
    """Read all six choices of B,V,X from the signed A80 degrees."""
    for tag, row in rows.items():
        a, b, c, d, _, _ = row["labels"]
        good = {"U": a == b == 0, "P": row["G"], "Q": c == d == 0}
        for name, (_, order) in LISTS.items():
            label = _sheet(row, name)
            # For diagonals the opposite order has a named list already.
            for swap in range(1 if name.startswith("diagonal") else 2):
                B, V, X = order[::-1] if swap else order
                if good[B]:
                    continue
                bv, vx, bx = [row["counts"][GAPS[frozenset(pair)]]
                              for pair in (B+V, V+X, B+X)]
                e = _transpose(label) if swap else label
                if not bv % 2 or (not e[1] and bx % 2):
                    continue
                yield dict(row=tag, BVX=B+V+X, degrees=(bv, vx, bx),
                           defects=e[1:], list=name, transpose=bool(swap),
                           required=label, uses_localization=not e[1])


def _reduce(rows, letters, name, split):
    """Free reduction around the circle, splitting only the named pairs."""
    stack = []
    key = LISTS[name][0]
    for event in letters:
        token = event["token"]
        if not token.endswith(key):
            continue
        tag = token[-2]
        label = ("bar_" if tag in split and token.startswith("-") else "")+tag
        sign = event["entry"]
        if stack and stack[-1] == (label, -sign):
            stack.pop()
        else:
            stack.append((label, sign))
    while len(stack) > 1 and stack[0] == (stack[-1][0], -stack[-1][1]):
        stack = stack[1:-1]
    reduced = [dict(label=t, sign=s, angular=_sheet(rows[t[-1]], name))
               for t, s in stack]
    expected = set(split) | {"bar_"+t for t in split}
    valid = (len(stack) == len(expected) and {t for t, _ in stack} == expected
             and all(u[1] == -v[1] for u, v in zip(stack, stack[1:]+stack[:1]))
             and all(r["angular"][0] in (0, 1) for r in reduced))
    return dict(valid=valid, reduced=reduced)


def _evaluate(control, requirements, split):
    cycles = {name: _reduce(control["rows"], control["letters"], name,
                            split["diagonal" if name.startswith("diagonal") else name])
              for name in LISTS}

    def diagonal(sign):
        rows = cycles["diagonal"+sign]["reduced"]
        return {r["label"]: (r["sign"], r["angular"]) for r in rows}

    transposed = diagonal("-") == {t: (-s, _transpose(e)) for t, (s, e) in
                                   diagonal("+").items()}
    valid = (not control["broken_links"] and control["common_degrees_vanish"]
             and all(c["valid"] for c in cycles.values()) and transposed)
    missing = []
    for req in requirements:
        charges = cycles[req["list"]]["reduced"]
        if not any(c["angular"] == req["required"] for c in charges):
            missing.append(req)
    return dict(split=split, cycles=cycles, valid_lists=valid,
                missing=missing,
                passes=valid and not missing)


def _subsets(tags):
    return ["".join(part) for size in range(1, len(tags)+1)
            for part in combinations(sorted(tags), size)]


def check(data):
    if not isinstance(data, dict) or set(data)-{"status", "test", "lemma", "twist", "word", "split"}:
        raise ValueError("supply twist and optionally word, split or proof metadata")
    for key, expected in (("status", "Proof draft"), ("test", "A98"), ("lemma", "L121")):
        if data.get(key, expected) != expected:
            raise ValueError(f"expected {key} equal to {expected}")
    control = formal.check({k: data[k] for k in ("twist", "word") if k in data})
    rows = control["rows"]
    used = [{t for t in rows if rows[t]["counts"][gap]} for gap in "xz"]
    choices = {"diagonal": _subsets(used[0] & used[1]),
               "side-": _subsets(used[0]), "side+": _subsets(used[1])}
    split = data.get("split", DEFAULT)
    if (not isinstance(split, dict) or set(split) != set(choices)
            or any(split[k] not in choices[k] for k in choices)):
        raise ValueError(f"split needs one string per list from {choices}")
    requirements = list(_requirements(rows))
    initial = _evaluate(control, requirements, split)
    passes = []
    tried = valid = 0
    for candidate in product(*choices.values()):
        variant = dict(zip(choices, candidate))
        result = _evaluate(control, requirements, variant)
        tried += 1
        valid += result["valid_lists"]
        if result["passes"]:
            passes.append(variant)

    def summary(variants):
        def distance(v):
            return sum(len(set(v[k]) ^ set(split[k])) for k in split)

        nearest = min(variants, key=distance, default=None)
        return dict(count=len(variants),
                    by_diagonal={s: sum(v["diagonal"] == s for v in variants)
                                 for s in choices["diagonal"]},
                    nearest=nearest, changes=distance(nearest) if nearest else None)

    return dict(status="Proof draft", test="A98", lemma="L121", twist=control["twist"],
                A80_original_passes=control["formal_control"],
                broken_links=control["broken_links"], requirements=requirements, initial=initial,
                search=dict(tried=tried, valid_lists=valid, passes=summary(passes)),
                scope="Formal label tests only. No geometric charges or potential values computed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="A98 JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream)
        result = check(data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return int(not result["search"]["passes"]["count"])


if __name__ == "__main__":
    sys.exit(main())
