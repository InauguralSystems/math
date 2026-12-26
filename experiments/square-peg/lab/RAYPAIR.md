# Tracing two independently extended rays

Status: Proof draft

[Proof A139](notes/raypair.md) · [L162](../../../lemmas/topology/L162-raypair.md)

```
python3 raypair.py examples/raypair.json --details
python3 -m unittest -v test_raypair
python3 review.py --raypairs raypairs.pdf
```

Use a simple counterclockwise rational polygon. Give the vertex index `pivot` and the two vertex indices bounding a single open nonsupport arc as `gap`, in forward order. The pivot must be supported, outside the closed gap and less than a half turn before the gap along the hull. Indices start at zero. Clocks advance by one per edge, including across the closing edge.

The [example](examples/raypair.json) has seven components. Only the one in order `VSQR` meets both unit-scale faces. The output lists sample states on these faces by clock, with the two factors in the order $a,d$ of A139. A square at the pivot with $R$ on the gap is reported separately, since the degree then need not be defined.

## Checking a continuum exactly

For one edge of $R$ each ray vector $D$ is affine in the edge parameter. For a target edge $Y$ to $Z$ solve
$$
      kD=Y-V+u(Z-Y),\qquad k\ge1,\qquad 0\le u\le1 .
$$
Both numerator and denominator of each Cramer quotient are affine. Partition at zeros of the denominator, collinearity with a vertex and equality at $k=1$. Also cut when a coordinate of $V+D$ equals that of a vertex, to handle persistent collinearity. Keep all breakpoints and a rational midpoint of every open interval.

For each pair of target edges the attainable scales at a fixed clock form a closed rectangle, possibly empty or degenerate. On each open interval a nonempty rectangle persists and varies continuously, with one-sided limits lying in the endpoint rectangles of that same pair. This follows from the quotients or, on a collinear edge, by ordering its two projections and clipping at one. All scales are bounded since the gap stays away from the pivot.

Connect overlapping rectangles within each sampled fiber, and the same edge pair across neighboring fibers whenever present. Overlap on an open interval can change only at a cut, since distinct edges of a simple polygon meet only at common endpoints. This finite graph gives the connected components of the full solution set. It keeps isolated endpoint contacts as well. Each piece across a cell is connected and attached to its endpoint rectangles. Different graph components give disjoint compact unions.

Separately read the two signed entries at unit scales from changes in the inside and outside signs, including zero intervals, using the boundary lifts of A74. The checker verifies opposite totals and checks that each nonzero label has a component reaching both faces. The local test makes no assumption about squares elsewhere on the polygon.
