# Ordering signed crossings in the dual tree

Status: Proof draft

[A57](notes/treepath.md) · [L80](../../../lemmas/topology/L80-treepath.md)

[treepath.py](treepath.py) takes the nonzero signed crossing counts of [A56](FIBER.md) and orders them as a path from the outer region to the missing square corner. It constructs only the vertices and edges needed for this check.

~~~sh
python3 -B treepath.py examples/treepath.json
python3 -B treepath.py - < examples/treepath.json
python3 -B -m unittest -v test_treepath
~~~

## Example

The [example](examples/treepath.json) has 22 edges and gap $23/44$. The first marked contact has times $1/132,7/264$ for $A,B$ and coordinates $A=(0,0)$, $B=(10,0)$, $D=(0,10)$. Its suffix winds three times about $C=(10,10)$ after chord closure.

| Step | A56 word | Sign | From | To |
| --- | --- | ---: | --- | --- |
| 1 | Empty | +1 | $dH$ | $H$ |
| 2 | `d` | +1 | $H$ | $d^{-1}H$ |
| 3 | `dd` | +1 | $d^{-1}H$ | $d^{-2}H$ |

The report gives `vertices` equal to `["d", "", "D", "DD"]`. The endpoint is `DD`. Swapping the two coordinates, reversing traversal and taking the complementary gap from the old $A$ back to the old $B$ gives a second test at $259/264$. Its corresponding edge labels are the empty word, `B`, `BB`. The [A55 example](examples/marked.json) shows a negative step with label `D`, from $dH$ to $d^2H$.

## Input and output

Use the [A56 input](FIBER.md). Supply a simple counterclockwise `polygon` and a `gap` strictly between zero and one. The optional `status` must be `Proof draft`. Coordinates and the gap may be integers, decimals or quoted fractions. A repeated first point at the end is optional. Each edge uses an equal fraction of a lap.

The program reports the marked contact components with their original A55 indices and a separate list of unmarked contacts. For each marked component the `time_pairs` give the knots of its contact graph in laps. The `sample` is at its first knot. The `signed_degree` is the local contact degree. The `sign` of a path edge instead comes from the corresponding outward crossing sum on the suffix.

Each computed `path` gives the ordered `vertices`, the intervening `edges` with word and sign, the `endpoint`, the path `length` and the `signed_sum`. A path of length zero has only vertex `d` and signed sum zero. A57 orders the surviving classes in the tree. Individual projected hits may occur in a different order or cancel.

* Exit 0 means `computed`.
* Exit 1 means `square_at_gap`. The affected marked component has a null path and a `boundary_word` at the A56 witness. Other components can still have paths.
* Exit 2 indicates invalid input or a file error. Rational results are strings.

## Finite path calculation

In the free group on $a,b,d$, uppercase denotes inverse and the empty string denotes the identity. Let $H=\langle a,bd\rangle$. For a word $g$ with nonzero crossing sum $k_g$, the directed edge for $k_g=+1$ runs

$$
 g^{-1}dH\longrightarrow g^{-1}H.
$$

Reverse this edge for $k_g=-1$. The starting vertex is $J=dH=b^{-1}H$. A vertex string $w$ stands for the left coset $wH$.

Two vertices $vH,wH$ agree exactly when $v^{-1}w$ freely reduces to a concatenation of `a`, `A`, `bd` and `DB`. The [tests](test_treepath.py) compare this direct criterion with the checker's faster indexing method. For the latter, switch to the free basis $a,c=bd,d$ by replacing `b` with `cD` and `B` with `dC`. Freely reduce and remove the maximal trailing block in $a,c$ and their inverses. The remaining prefix is unique for the coset because right multiplication by $H$ changes only the final block. Expand `c` to `bd` and `C` to `DB` and freely reduce again for the output.

Index the directed edges by their starting vertices and follow them from $J$. Reject duplicate words, invalid signs, branching, a repeated vertex or any unused edge. The ordering step takes expected linear time in the total input word length plus the number of edges, using a hash table. The exact polygon and crossing calculations precede that step.

Three further checks apply.

1. The identity edge occurs precisely when `canonical_outward` is 1 and must then be the first step, with positive sign.
2. The signs sum to the ordinary suffix winding from [A54](SUFFIX.md).
3. For endpoint $wH$, reduce $d^{-1}w$ in the $a,c,d$ basis. Each `d` gives a negative step and each `D` a positive step. The resulting signs must match the ordered edges. Equivalently, for their sum alone, the winding is $1+\operatorname{exp}_b(w)-\operatorname{exp}_d(w)$.

To check an unordered signed support directly in Python, call `order_path` with distinct freely reduced words paired with integer signs. Invalid supports raise `ValueError`.

~~~python
from treepath import order_path

path = order_path([("dd", 1), ("", 1), ("d", 1)])
assert path["vertices"] == ["d", "", "D", "DD"]
~~~

The path test is necessary for such a crossing vector. Passing it alone does not show that a polygon realizes an arbitrary signed support.
