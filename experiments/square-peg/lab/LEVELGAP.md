# Squares in a polygonal annulus

Status: Proof draft A119 / L142

[Proof](notes/levelgap.md) · [L142](../../../lemmas/topology/L142-levelgap.md) · [Example](examples/levelgap.json)

Run from the lab directory.

```sh
python3 levelgap.py examples/levelgap.json --details
python3 levelgap.py - < examples/levelgap.json
python3 -m unittest -v test_levelgap
```

Supply simple counterclockwise polygons `inner` and `outer` with the same number of vertices in corresponding order, and a rational `gap` strictly between 0 and 1. Use integers, finite decimals or fraction strings. The outer boundary must strictly enclose the inner one.

## Interpolation and signs

The edge clock runs from zero to one on each edge. Let $a$ run from the inner to the outer boundary. In each strip of local time $t$, triangulate along $t=a$. With consecutive inner vertices $P,Q$ and outer vertices $U,V$ the map is
$$
  \begin{cases}
    P+a(U-P)+t(V-U), &0\le t\le a,\\
    P+a(V-Q)+t(Q-P), &a\le t\le1 .
  \end{cases}
$$
Both determinants in $(a,t)$ must be positive. This gives an embedded annulus. In fact its boundary winding is one between the polygons and zero elsewhere. Each interior preimage contributes positively even on shared edges, since the adjacent triangles lie on opposite sides and there are no interior mesh vertices. Thus interior images cannot overlap or meet the polygon boundaries.

Fix the difference of the two clocks to be the prescribed fraction of a lap. In each pair of source triangles, the two completed corners are affine in $(a,t)$. For target triangle $P+aB+vC$, the inward residual of a corner $Z$ has the sign of
$$
                       \det(C,Z-P-aB).
$$
Cut the source cell first by the zero line and time bounds for $Y$, then by those for $H$. Count each remaining square by the sign of the determinant of the two residual gradients in that order. The calculation uses rational arithmetic. A singular root, any square on a triangle seam or an irregular [A117](PHASEVOLUME.md) endpoint returns `regular: false` without a total. Closed cuts keep point contacts for this check.

## Reading the result

The tool compares the signed sums of all intervening labelled squares with the **inner minus outer** entry tables computed independently by A117. The key is the triple of A119 (2). Details give the level, four times in laps, corners, order starting at $R$ and four angle pairs in geometric order $R,X,Y,H$.

The example at gap $13/29$ gives five occurrences. Four over the zero triple cancel. At level $158500/519767$ there is one positive square with order $RHXY$ and first defect $-1$. It accounts for the change from $0$ to $-1$ over $(0,-1,0)$. The endpoint totals are $-1$ and $-2$. A finite polygonal band can test the quarter as well. This test has no round end and makes no claim about a curve without squares.
