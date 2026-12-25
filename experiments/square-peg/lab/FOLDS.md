# Three crossings of a strip

Status: Proof draft

[A40](notes/folds.md) · [L63](../../../lemmas/geometry/L63-folds.md)

The checker verifies the local separation and angle conditions in A40 for three polygonal paths. It uses exact rational arithmetic and optionally runs a separate [square search](SEARCH.md).

```sh
python3 -B folds.py examples/folds.json --witness
python3 -B folds.py - < examples/folds.json
python3 -B -m unittest -v test_folds
```

## Input

Give three lists of vertices `lower`, `middle`, `upper`. A vertex is `[x,y]` with integers, decimals or quoted fractions. Each path joins $x=0$ and $x=L$ in either direction without leaving that closed strip. The common $L>0$ is inferred. Repeated visits, bends and horizontal reversals are allowed. The [example](examples/folds.json) has reversals on all three paths, $g=2$, $H=4$ and both angle margins $7/16$.

The default $g$ is minimum upper height minus maximum lower height. The default $H$ is maximum upper height minus minimum lower height. For local checks supply both `g` and `H`, with $0<g\le H\le L$. For example, these paths have overlapping vertical ranges and pass with the local bounds.

```json
{
  "lower": [[0,0],[40,4]],
  "middle": [[0,0],[40,5]],
  "upper": [[0,1],[40,5]],
  "g": "4/5",
  "H": 2
}
```

## Checks

For lower and upper points at abscissa distance at most $H$, the entire range `outer_gap` of upper height minus lower height must lie in $[g,H]$. For points at abscissa distances in $[g,H]$, one of the following three conditions must hold.

* `lower_middle_min` is nonnegative. It is the minimum middle height minus the paired lower height.
* `middle_upper_min` is nonnegative. It is the minimum upper height minus the paired middle height.
* `middle_change` is at most $g$. It is the largest absolute height change between two middle points at these distances.

These are exact pairwise extrema obtained with [localchains.py](localchains.py). For each segment pair the two affine horizontal and vertical differences are restricted by a strip on the parameter square. A vertex of the remaining polygon lies on an edge of that square, so it suffices to compare one path vertex with the other path in the corresponding horizontal band.

At the left use the starting height of the middle path. The outer slope $\alpha$ bounds downward departure of the lower path divided by distance from that end, at distances in $[0,H]$. The middle slope $\beta$ bounds upward departure of the middle path divided by distance, at distances in $[g,H]$. Both are nonnegative. At the right use the final middle height and exchange lower with upper, downward with upward. At zero distance positive departure is forbidden, reported as `null` for the outer slope. On each segment the slope inequalities are affine once a bound is fixed. The checker uses vertices and exact band cuts.

Each end needs `margin` $=1-\alpha-\beta-\alpha\beta\ge0$. This says that the sum of the two slope angles is at most $45^\circ$. Equality is accepted. The tests include examples with no square anywhere in the open polygonal arc when the threshold at one end is exceeded.

## Output and scope

Exit 0 gives `certified` with `side_squared_lower_bound` equal to $g^2/2$. Exit 1 gives `inconclusive`. File and input errors give exit 2. Exact rational outputs use strings.

With `--witness`, [search.py](search.py) checks the assignment $(X,Y,Z,W)=(A,C,D,B)$, with $A$ on the lower path, $C$ on the upper and both $D,B$ on the middle. It may examine the product of the four segment counts. A returned sample has exact vertices, squared side and residual. The search does not restrict the order of middle visits. A40 itself guarantees a solution visiting $D$ before $B$ after the middle path is oriented to the right. The search leaves the certificate and exit code unchanged.

The Python helper `cascade` constructs small finite prefixes of the square-free graphs in A40 §§5–6. Supply a nonincreasing list of positive widths at most one and optionally an initial parameter $0<a\le1/4$. Exact denominators grow rapidly with the number of rows.

```python
from folds import cascade
from search import search

arc = cascade([1, 1, 1, 1, 1])
assert not search({"P": arc, "Q": arc, "T": arc})["squares"]
narrowing = cascade([1, "1/2", "1/3", "1/4", "1/5"])
```

These searches concern the given straight segments. The arguments for arbitrary continuous paths and infinite graphs are in the [proof draft](notes/folds.md).
