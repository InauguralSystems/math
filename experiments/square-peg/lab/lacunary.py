#!/usr/bin/env python3
"""Proof draft A46 / L69. Exact side and area bounds for a lacunary spiral."""
import argparse
from fractions import Fraction as F
import json
from math import ceil
import sys

from search import _number


def _positive(value, name):
    number = _number(value)
    if number <= 0:
        raise ValueError(f"{name} must be positive")
    return number


def _exp_lower(x):
    """A lower bound for exp(x) on the nonnegative axis."""
    if x < 0:
        raise ValueError("the exponential argument must be nonnegative")
    return 1+x+x*x*F(1, 2)


def compare(epsilon, rate, drop):
    """Conditional on d <= epsilon, -d'/d >= rate and d(t+pi) <= drop*d(t)^2."""
    epsilon = _positive(epsilon, "epsilon")
    rate = _positive(rate, "rate")
    drop = _positive(drop, "drop")
    z = 2*epsilon*drop
    upper = lower = margin = None
    if z < 1:
        upper = z + (1+epsilon)*drop/(rate*(1-z))
        lower = 1-z
        margin = lower-upper
    return {"d_R_over_d_P_upper": z,
            "PQ_over_d_P_upper": upper, "PR_over_d_P_lower": lower,
            "margin": margin, "strict": margin is not None and margin > 0}


def _block(data, epsilon, rate):
    if not isinstance(data, dict) or data.keys() - {"scale", "turns", "target_over_pi"}:
        raise ValueError("a block accepts scale, turns and target_over_pi")
    scale = _positive(data.get("scale", 1), "scale")
    target = required = None
    if "target_over_pi" in data:
        target = _positive(data["target_over_pi"], "target_over_pi")
        required = ceil(target/scale**2)
    turns = data.get("turns", required)
    if type(turns) is not int or turns < 1:
        raise ValueError("give a positive integer turns or a positive target_over_pi")
    lower = turns*scale**2
    # Integrate d(t) <= epsilon*exp(-rate*t), and separately d(t) <= epsilon.
    error = scale**2*(2*epsilon+epsilon**2/2)/(6*rate)
    upper = min(lower*(1+epsilon)**2, lower+error)
    return {"scale": scale, "turns": turns, "target_over_pi": target,
            "sufficient_turns": required, "diameter_upper": 2*scale*(1+epsilon),
            "area_over_pi_bounds": [lower, upper],
            "target_certified": target is None or lower >= target}


def check(data):
    if not isinstance(data, dict) or data.keys() - {"M", "k", "blocks", "status"}:
        raise ValueError("expected an object with blocks and optional M, k, status")
    if data.get("status", "Proof draft") != "Proof draft":
        raise ValueError("the optional status must be 'Proof draft'")
    raw = data.get("blocks")
    if not isinstance(raw, list) or not raw:
        raise ValueError("blocks must be a nonempty array")
    M = _positive(data.get("M", 10), "M")
    k = _positive(data.get("k", 1), "k")
    epsilon = 1/_exp_lower(M)
    rate = M*k
    growth = _exp_lower(3*k)  # lower bound for exp(k*pi)
    drop = comparison = None
    failed = []
    if growth < 2:
        failed.append("half_turn_growth")
    else:
        drop = 1/_exp_lower(M*(growth-2))
        comparison = compare(epsilon, rate, drop)
        if not comparison["strict"]:
            failed.append("side_comparison")
    square_free = not failed
    blocks = [_block(block, epsilon, rate) for block in raw]
    if not all(b["target_certified"] for b in blocks):
        failed.append("area_target")
    return {"proof": "Proof draft", "test": "A46", "lemma": "L69",
            "status": "inconclusive" if failed else "certified", "failed": failed,
            "M": M, "k": k, "M_ge_10_and_k_ge_1": M >= 10 and k >= 1,
            "initial_excess_upper": epsilon, "log_decay_lower": rate,
            "half_turn_growth_lower": growth, "half_turn_ratio_upper": drop,
            "side_comparison": comparison,
            "square_free_with_exterior_ray": square_free, "blocks": blocks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data)
        result = json.dumps(out, indent=2, default=str)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(result)
    return 0 if out["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
