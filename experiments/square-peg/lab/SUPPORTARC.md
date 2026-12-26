# Convex feasibility on nonsupport arcs

Status: Proof draft

[Full argument](notes/supportarc.md) · [L84](../../../lemmas/geometry/L84-supportarc.md) · [Example](examples/supportarc.json)

Run from the lab directory with Python 3, the standard library and the local [polygon validator](COMPONENTS.md).

```sh
python3 supportarc.py examples/supportarc.json
python3 supportarc.py - < examples/supportarc.json
python3 -m unittest -v test_supportarc
```

## Input and output

Supply one simple closed polygon as `polygon` or `xy`. Use integer or decimal coordinates or rational strings such as `"5/3"`. Either traversal orientation is accepted and the repeated closing vertex is optional. Indices begin at zero.

The checker computes the full convex hull $K$ and records **all** input vertices on its boundary in `support_vertices`. Thus a vertex in the middle of a flat hull face counts even though it is omitted from the list of extreme vertices of $K$. Between successive support contacts the checker skips each edge lying on a hull face. The remaining runs are the closures of the nonsupport arcs. Their `indices` include both endpoints in input order and their convex hulls are denoted by $P$. Hull vertices in the output run counterclockwise from the lexicographically first one, independently of the input orientation.

For each $P$ the checker tests three conditions separately. Fix any extreme vertex $T$ of $K$. Seek $E\in P$ so that both other corners $U,V$ are in $K$. Let $J$ be a positive quarter turn and let $w=J(T-E)$.

| Test | $U$ | $V$ |
| --- | --- | --- |
| `adjacent_plus` | $T+w$ | $E+w$ |
| `adjacent_minus` | $T-w$ | $E-w$ |
| `opposite` | $(T+E+w)/2$ | $(T+E-w)/2$ |

A case is feasible if it works at every extreme $T$, allowing $E$ to vary. This suffices on all of $K$ because the constraints are convex in $(T,E)$. The `witnesses` list gives one choice at every extreme vertex. These are witnesses for the convex relaxation. The points need only belong to the indicated hulls, and a collapse is allowed.

The `survivors` list gives the zero-based arc index and case for each feasible combination. If it is empty, `all_excluded` is true, including for a convex polygon with no nonsupport arcs. The test concerns the necessary condition for a spanning family with an endpoint confined to one nonsupport component. A feasible combination alone does not construct a contact family or an inscribed square. Both outcomes produce a normal exit. Malformed polygons give exit code 2.

## Checking an obstruction

An infeasible case gives the first `obstructed_vertex` of $K$, its point $T$ and a certificate with at most four rows. For consecutive hull vertices $a,b$ use the inequality $\det(b-a,z-a)\ge0$. The row cites the `edge` starting at $a$ in $P$ for `point` equal to `E`, or in $K$ for `U` or `V`. Substitute the indicated formula above with $E=(x,y)$. The returned `coefficients` are the three coefficients in $ax+by+c\ge0$ of this affine expression.

Multiplying each row by its positive `weight` and adding gives the coefficient vector $(0,0,-1)$. Thus the inequalities would imply $-1\ge0$. The code eliminates $x$ by pairing constraints with opposite signs on $x$, keeping their nonnegative multipliers. Inconsistent bounds on $y$ give the certificate. Otherwise a midpoint of the feasible $y$ interval and then of the feasible $x$ interval gives a rational witness. All results are rechecked using the original constraints.

## Controls

The [example](examples/supportarc.json) has hull $[0,10]^2$ and nonsupport arcs with indices $[1,2,3]$ and $[7,8,9]$. The small lower arc fails every test. The larger upper arc survives only the opposite case. For example at $T=(0,0)$ the solver finds $E=(16/3,16/3)$, $U=(16/3,0)$ and $V=(0,16/3)$.

Changing vertex 8 to $[5,5]$ preserves that case. Changing it to $[5,6]$ excludes all cases even though the upper arc has diameter at least $6$ and the full hull has diameter $10\sqrt2$. Thus the shape test can do more than the diameter comparison. The tests also use an asymmetric polygon where only one adjacent sign survives, then reflect it to exchange the signs.
