# Exact loop words for the square peg problem

Status: Proof draft

[The free-group note](notes/free-group.md) assigns a based loop to a directed chord with both added corners in the closed Jordan domain. `word.py` computes its reduced word and tests a necessary condition for that chord to belong to a connected family reaching both ends of the gap cylinder. Python 3.10 or later suffices. No packages are needed.

## Run it

From this directory, try the three built-in examples.

```sh
python3 word.py --example commutator
python3 word.py --example power
python3 word.py --example identity
```

Save an example as JSON, edit its vertices and rerun it. The CLI also accepts standard input when the file argument is omitted or set to `-`.

```sh
python3 word.py --example commutator --show-input > my-loop.json
python3 word.py my-loop.json
echo '{"loop":[[0,1],[-1,1],[-1,-1],["1/2",-1],["1/2",1],[0,1]]}' | python3 word.py -
```

The last example goes counterclockwise around 0 and gives the word `a`.

## Supply a loop

Give an object with a `loop` array of coordinate pairs. Each pair is a vertex. Consecutive vertices are joined by straight segments. Explicitly start and end at $i=(0,1)$. Repeated vertices, self-intersections and backtracking are allowed. An edge or vertex through either puncture $(0,0)$ or $(1,0)$ is invalid. The CLI reports input errors on standard error and exits with status 2. A valid result exits with status 0, regardless of the support test.

Use integers, decimal JSON numbers or quoted fractions such as `"-3/7"`. JSON decimals are read exactly from the source text. In Python, call `word.analyze_loop(points)` with integers, strings or `fractions.Fraction` objects. Binary floats are rejected by this function.

For the geometric application, normalize by $z\mapsto (z-P)/(Q-P)$ with $P\ne Q$. An interior path from $R=P+i(Q-P)$ to $S=Q+i(Q-P)$ becomes a path from $i$ to $1+i$. Append the straight return to $i$. The open part of the path before that return must lie in the normalized interior. This geometric requirement is the caller's responsibility. The program receives only a loop and cannot check membership in a Jordan domain. Replacing a curved path by chords requires a separate justification that its homotopy class is preserved.

## Interpret the result

For the commutator example the output is

```json
{
  "crossings": "abAB",
  "word": "abAB",
  "exponent_sums": {"a": 0, "b": 0},
  "meridian_power": false,
  "possible_support_endpoints": []
}
```

Letters `a` and `b` are positive meridians of $0$ and $1$ based at $i$ along the straight approaches. Capitals are their inverses. `crossings` records the unreduced letters in travel order. `word` cancels adjacent inverses. The basepoint matters, so `aBA` stays `aBA`. The two exponent sums are the usual winding numbers and can both vanish while the word is nontrivial.

| Reduced word | `meridian_power` | Endpoints the word permits on a supporting line |
|---|---|---|
| Empty | true | P and Q |
| Nonzero power of `a` | true | Q only |
| Nonzero power of `b` | true | P only |
| Any other word | false | Neither |

A false result rules out the specified chord on a spanning family under the geometric hypotheses above. A true result leaves this necessary test satisfied. Neither result establishes that a square exists or that a family actually spans. The examples are loop inputs only.

## How the exact crossing rule works

Cut the plane downwards from each puncture. A left-to-right crossing below 0 contributes a positive letter and the reverse crossing contributes its inverse. The cut plane is simply connected, so the ordered crossings record the word in the meridian basis. A segment meeting both cuts is read in its direction of travel.

To resolve vertices or edges on a cut, move each vertical cut infinitesimally to the right, keeping its top connected to its puncture by a short horizontal stub. The finite loop has positive distance from both punctures, so small enough stubs miss it. At a cut with coordinate $c$, a nonvertical edge with horizontal range $[l,h]$ contributes exactly when $l\le c<h$ and its height at $c$ is strictly negative. Vertical edges contribute nothing after the shift. Puncture checks include *both* endpoints before this convention is applied. Rational interpolation implements the rule without choosing a numerical tolerance.

## Verification

```sh
python3 -m unittest -v test_word.py
```

The tests cover all 160 nonempty reduced words through length four, crossing both cuts on a single edge, cut overlaps, puncture rejection, exact decimals, file-format errors and the built-in examples. Seeded random loops also check winding numbers independently against horizontal rays and check reversal and subdivision.
