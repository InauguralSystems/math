#!/usr/bin/env python3
"""Proof draft A80 / L103. Signed root, lifted-angle and observer-cycle control."""
import argparse
from collections import Counter, defaultdict
import json
import sys

ZERO = (0, 0, 0, 0)
WORD = "Kx Mx -Tz -Mx Mz Lx -Mz -Lx Tz Kz -Kx -Kz".split()
FRAMES = dict(M="ABCD", L="BCDA", J="CDAB", T="DABC")
# J is the zero row from omitting B.


def _turns(angle):
    """All angles in this program use units of pi/4."""
    turns, remainder = divmod(angle, 8)
    if remainder:
        raise ArithmeticError("nonintegral defect")
    return turns


def _labels(order, twist, frame):
    # Directed angles with each start in the first lap of the given order.
    angles = {"AB": 0, "AC": 1, "AD": 2, "BC": 2, "BD": 3, "CD": 4+8*twist}
    for pair, value in list(angles.items()):
        u, v = pair
        angles[v+u] = value+(4 if order.index(u) < order.index(v) else -4)
    u, p, q, r = frame

    def direction(i, j):
        return angles[i+j]+8*(order.index(i) < order.index(u))

    gamma = direction(u, q)
    g = int((order.index(p)-order.index(u)) % 4 >
            (order.index(q)-order.index(u)) % 4)
    return tuple(_turns(direction(i, j)-gamma-offset)
                 for i, j, offset in ((u,p,-1),(u,r,1),(q,p,5),(q,r,3),(p,r,2)))+(g,)


def _row(order, twist, frame, roots):
    u, p, q, r = frame
    labels = _labels(order, twist, frame)
    a, b, c, d, n, g = labels
    counts = dict(x=0, z=0, y=0)
    insertions = []
    gap_for_pair = {frozenset(pair): key for key, pair in
                    (("x", u+p), ("z", p+q), ("y", u+q))}
    for start, charge in roots.items():
        i = order.index(start)
        rooted = order[i:]+order[:i]
        slot = rooted.index(r)
        triple = rooted.replace(r, "")
        gap = gap_for_pair[frozenset([triple[0], triple[-1]])]
        arc = gap_for_pair[frozenset([rooted[slot-1], rooted[(slot+1) % 4]])]
        value = charge*(-1)**(3-slot)
        counts[gap] += value
        insertions.append(dict(rooted=rooted, triple=triple, slot=slot,
                               gap=gap, arc=arc, charge=value))
    return dict(order=order, frame=frame, labels=labels,
                counts=counts, insertions=insertions,
                X=d-b, Y=1+c-a, G=(n == a == c+g),
                x=(b-a, -a, c-a+g, n-a), z=(a-c-g, n-c-g, d-c, -c))


def _rows(twist):
    # Positive root ABCD has charge -1, summed over the four deletions.
    positive = [_row("ABCD", 0, frame, {"A": -1}) for frame in FRAMES.values()]
    k = dict(positive[0])
    if any(p["labels"] != k["labels"] for p in positive):
        raise ArithmeticError("positive sheet does not rotate")
    k["counts"] = {gap: sum(p["counts"][gap] for p in positive) for gap in "xzy"}
    k["insertions"] = [dict(insert, frame=p["frame"])
                       for p in positive for insert in p["insertions"]]
    rows = {"K": k}
    for name, frame in FRAMES.items():
        rows[name] = _row("ACBD", twist, frame, {"B": 1, "D": 1})
    return rows


def _identities(rows):
    sides = defaultdict(lambda: dict(x=0, z=0))
    cuts = Counter()
    diagonal_G = 0
    signed = [["UPQ", 0, 0, 0], ["UQP", 0, 0, 0]]
    matrices = [[[0]*3 for _ in range(3)] for _ in range(2)]
    for name, row in rows.items():
        a, b, c, d, n, g = row["labels"]
        U, Q, P = (a == b == 0), (c == d == 0), row["G"]
        x, z, y = (row["counts"][key] for key in "xzy")
        if x+z+y or (x and not (U or P)) or (z and not (P or Q)) or (y and not (U or Q)):
            raise ArithmeticError(f"three-gap balance or support failure at {name}")
        diagonal_G += y*int(P)
        # A60 order within each row is x,y,z or x',y',z'.
        for i, v in enumerate((z,y,x) if g == 0 else (x,y,z), 1):
            signed[g][i] += v
        index = ("zyx" if g == 0 else "xyz").index
        for item in row["insertions"]:
            matrices[g][index(item["gap"])][index(item["arc"])] += item["charge"]
        for key in "xz":
            value = row["counts"][key]
            if value:
                w = row[key]
                sides[w][key] += value
                r, _, p, _ = w
                diff = row["X"]-row["Y"]
                threshold = r+p+(diff if key == "x" else -1-diff)
                cuts[w, threshold] += value

    # A term at threshold t contributes to every cut q <= t. Zero jumps
    # cancel everywhere, without any truncation of the set of integer cuts.
    jumps = {pair: value for pair, value in cuts.items() if value}
    if jumps != {(ZERO, -1): 1, (ZERO, 0): -1}:
        raise ArithmeticError("cut degree discrepancy")
    if any(v["x"]+v["z"] for v in sides.values()):
        raise ArithmeticError("unmatched side class")
    if (rows["L"]["labels"][:4] != rows["T"]["labels"][:4][::-1] or
            rows["L"]["counts"]["y"] != -rows["T"]["counts"]["y"]):
        raise ArithmeticError("diagonal transposition failure")
    if signed != [["UPQ", 0, -1, 1], ["UQP", -2, 1, 1]]:
        raise ArithmeticError("A60 signed readings disagree")
    if matrices != [[[1,-1,0], [-1,0,0], [0,1,0]],
                    [[-1,0,-1], [0,0,1], [1,0,0]]]:
        raise ArithmeticError("A62 insertion readings disagree")
    if (diagonal_G+sides[ZERO]["x"]) % 2 != 1:
        raise ArithmeticError("zero-defect or diagonal parity failed")
    return dict(A60=signed, A62=matrices, W=sum(v["x"] for v in sides.values()), y_G=diagonal_G,
                sides=[dict(defects=w, **v) for w, v in sorted(sides.items())],
                cut_jumps=[dict(defects=w, maximum=q, value=jumps[w,q])
                           for w,q in sorted(jumps)],
                common_degrees_vanish=all(not v["x"] or w[0] != w[1] or w[2] != w[3]
                                          for w, v in sides.items()))


def _letter(rows, token):
    name, key = token[-2:]
    exterior = token.startswith("-")
    row = rows[name]
    entry = row["counts"][key]*(-1 if exterior else 1)
    u, p, q, r = row["frame"]
    A, B, D, C = (u, p, r, q) if key == "x" else (p, q, u, r)
    idx = row["order"].index
    forward = [(idx(T)-idx(A)) % 4 < (idx(B)-idx(A)) % 4 for T in (D,C)]
    r0, u0, p0, v0 = row[key]
    inside = (v0-r0, p0-u0)

    def state(after):
        crossing = (entry > 0) if after else (entry < 0)
        flags = (not exterior, crossing) if key == "x" else (crossing, not exterior)
        wind = tuple(w-int(f and not present) for w, f, present in zip(inside, forward, flags))
        return "".join("+" if x else "-" for x in flags), wind

    return dict(token=token, entry=entry, before=state(False), after=state(True))


def _sheet(labels, kind, key):
    """A79 data: integer sheet, start defect, end defect."""
    a, b, c, d, n, g = labels
    if kind == "diagonal":
        return (1+c-a, a, c) if key == "x" else (a-c, c, a)
    return (g-a, a-c-g, -c) if key == "x" else (1-g-c, c+g-a, -a)


def _projection(rows, letters, kind, key):
    split = "K" if kind == "diagonal" else ("L" if key == "x" else "T")
    stack = []
    sheets = {}
    for event in letters:
        token = event["token"]
        if not token.endswith(key):
            continue
        row = token[-2]
        label = ("bar_" if token.startswith("-") and row == split else "")+row
        sheets[label] = _sheet(rows[row]["labels"], kind, key)
        sign = event["entry"]
        if stack and stack[-1] == (label, -sign):
            stack.pop()
        else:
            stack.append((label, sign))
    while len(stack) >= 2 and stack[0] == (stack[-1][0], -stack[-1][1]):
        stack = stack[1:-1]
    reduced = [dict(label=label, sign=sign, sheet=sheets[label][0],
                    endpoint_defects=sheets[label][1:]) for label, sign in stack]
    valid = (len(stack) == 2 and {v[0] for v in stack} == {split, "bar_"+split}
             and stack[0][1]+stack[1][1] == 0
             and reduced[0]["sheet"] == reduced[1]["sheet"] in (0, 1))
    return dict(valid=valid, reduced=reduced, sheets=sheets)


def _matching_orders(letters):
    """Enumerate permutations with matching states, fixing Kx at the seam."""
    start = next(event for event in letters if event["token"] == "Kx")

    def walk(path, unused):
        state = path[-1]["after"]
        if not unused:
            if state == start["before"]:
                yield path
            return
        for i, event in enumerate(unused):
            if event["before"] == state:
                yield from walk(path+[event], unused[:i]+unused[i+1:])

    yield from walk([start], [event for event in letters if event is not start])


def check(data):
    if not isinstance(data, dict) or set(data)-{"status","test","lemma","twist","word"}:
        raise ValueError("give twist and optionally word or proof metadata")
    for key, value in (("status", "Proof draft"), ("test", "A80"), ("lemma", "L103")):
        if data.get(key, value) != value:
            raise ValueError(f"expected {key} equal to {value}")
    twist = data.get("twist")
    if type(twist) is not int:
        raise ValueError("twist must be an integer")
    word = data.get("word", WORD)
    if (not isinstance(word, list) or not all(isinstance(t, str) for t in word)
            or sorted(word) != sorted(WORD)):
        raise ValueError("word must be a permutation of the twelve signed labels")
    rows = _rows(twist)
    result = _identities(rows)
    letters = [_letter(rows, token) for token in word]
    broken = [[event["token"], nxt["token"]] for event, nxt in
              zip(letters, letters[1:]+letters[:1]) if event["after"] != nxt["before"]]
    cycles = {}
    for kind, kplus in (("diagonal", "x"), ("side", "z")):
        for key in "xz":
            cycles[kind+("+" if key == kplus else "-")] = _projection(rows, letters, kind, key)
    ok = (not broken and result["common_degrees_vanish"]
          and all(v["valid"] for v in cycles.values()))
    return dict(test="A80", lemma="L103", status="Proof draft", twist=twist,
                formal_control=ok, rows=rows, **result,
                letters=letters, broken_links=broken, projections=cycles,
                matching_order_count=sum(1 for _ in _matching_orders(letters)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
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
    return int(not result["formal_control"])


if __name__ == "__main__":
    sys.exit(main())
