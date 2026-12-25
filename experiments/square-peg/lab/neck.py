#!/usr/bin/env python3
"""Proof draft A36 (L59). Exact four-path tests for a neck, with optional search."""
import argparse
from fractions import Fraction as F
import json
import sys

from endpoint import point
from passages import extremes
from search import search


def reach_factor(k):
    """Sharp cone reach divided by the gap, or None if no finite reach works."""
    if k < 0:
        raise ValueError("negative cone slope")
    if k >= 1:
        return None
    if k == 0:
        return F(1, 2)
    return max(F(1), F(2)*(1+k)/(3-k*k), F(1)/(2*(1-k)))


def paths_from(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object with four paths A, B, C, D")
    paths = {}
    for j in "ABCD":
        raw = data.get(j)
        if not isinstance(raw, (list, tuple)) or len(raw) < 2:
            raise ValueError(f"{j} needs at least two vertices")
        paths[j] = [point(p) for p in raw]
    R = -paths["A"][-1][0]
    if R <= 0:
        raise ValueError("A must end at a strictly negative abscissa")
    for j, path in paths.items():
        sign = -1 if j in "AD" else 1
        if path[0][0] != 0 or path[-1][0] != sign*R:
            raise ValueError(f"{j} must start on x=0 and end on x={sign*R}")
        if any(not 0 <= sign*x <= R for x, _ in path):
            raise ValueError(f"{j} leaves its horizontal half-strip")
    return paths, R


def cones(paths, R):
    tips = {j: path[0][1] for j, path in paths.items()}
    h = tips["C"]-tips["A"]
    if tips["A"] != tips["B"] or tips["C"] != tips["D"] or h <= 0:
        return {"verified": False, "reason": "two common tips with positive gap required"}
    k = F(0)
    for j, path in paths.items():
        for i, (x, y) in enumerate(path):
            departure = y-tips[j] if j in "CD" else tips[j]-y
            if departure < 0 or (not x and departure):
                return {"verified": False, "h": h, "path": j, "vertex": i,
                        "reason": "outside every finite outward cone"}
            if x:
                k = max(k, departure / abs(x))
    factor = reach_factor(k)
    required = None if factor is None else h*factor
    return {"h": h, "k": k, "factor": factor, "required_reach": required,
            "verified": required is not None and R >= required}


def comparison(paths, R):
    ys = {j: [y for _, y in path] for j, path in paths.items()}
    a = [(min(ys["D"])-max(ys["B"]))/2, (max(ys["D"])-min(ys["B"]))/2]
    b = [(min(ys["C"])-max(ys["A"]))/2, (max(ys["C"])-min(ys["A"]))/2]
    g, upper = a[0]+b[0], a[1]+b[1]
    out = {"a": a, "b": b, "u": [g, upper], "verified": False}
    if min(a[0], b[0]) <= 0 or upper > R:
        out["reason"] = "need strictly positive a, b and max u at most the reach"
        return out
    margins = {}
    for j, opposite in zip("ABCD", "BADC"):
        lo, hi = extremes(paths[j], *([-R, -g] if j in "AD" else [g, R]))
        tip = ys[opposite][0]
        margins[j] = lo-tip if j in "CD" else tip-hi
    out.update(band=[g, R], margins=margins, verified=min(margins.values()) >= 0)
    return out


def check(data, *, witness=False):
    paths, R = paths_from(data)
    cone = cones(paths, R)
    tips = comparison(paths, R)
    certified = cone["verified"] or tips["verified"]
    bound = cone["h"] if cone["verified"] else tips["u"][0] if tips["verified"] else None
    out = {"test": "A36", "lemma": "L59", "proof": "Proof draft", "reach": R,
           "cone": cone, "comparison": tips, "side_lower_bound": bound,
           "status": "certified" if certified else "inconclusive"}
    if witness:
        # X=A, Y=C are opposite. Z=D and W=B satisfy Z-W=i(Y-X).
        result = search(dict(Q=paths["A"], T=paths["C"], P1=paths["D"], P2=paths["B"]))
        square = next(iter(result["squares"]), None)
        if certified and (square is None or F(square["side_squared"]) < bound**2):
            raise ArithmeticError("exact square search disagrees with the certificate")
        out["witness"] = None
        if square is not None:
            out["witness"] = {"vertices": {j: square["vertices"][key]
                                          for j, key in zip("ABCD", "XWYZ")},
                              "side_squared": square["side_squared"],
                              "residual": square["residual"]}
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true", help="also run exact polygonal search")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data, witness=args.witness)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
