# A moving square with three interior corners

Status: Proof draft · [A96](notes/threeinside.md) · [L119](../../../lemmas/topology/L119-threeinside.md)

Given a simple polygon and a closed boundary arc, decide whether a corner $V$ of a square can travel from one endpoint of the arc to the other while the remaining three corners stay strictly inside the polygon. The motion is continuous. The clock can pause and reverse, and the side length can change. Only the four corner positions are constrained.

```sh
python3 threeinside.py examples/threeinside.json
python3 threeinside.py - < examples/threeinside.json
python3 -m unittest test_threeinside
```

## Input and output

* Give `polygon` or `xy` as a list of rational coordinate pairs. Integers, decimals and fraction strings are accepted. A repeated closing vertex is optional.
* The pair `arc` gives **zero-based input vertex indices**. Follow the boundary counterclockwise from the first to the second. This decreases the input index on a clockwise polygon. Equal indices request a full traversal from the starting slice to its next copy, with no requirement that the final square match the initial one.
* `arc_vertices` gives the actual order. `crossing` is the exact decision. `missing_vertices` identifies marked slices with no feasible square. An empty list alone does not guarantee a crossing.
* A positive result includes a rational `sample`. Each row $[t,x,y]$ gives the pivot time in local edge units and a side vector $w=(x,y)$. At $t=0$ the pivot is at the first arc vertex. Interpolate the clock and vector linearly between rows. The corners in counterclockwise order are $V,V+w,V+w+iw,V+iw$, where $iw=(-y,x)$. Either orientation of an unlabeled square is covered by choosing the appropriate first neighbor of $V$.
* `clearance_squared` is the minimum squared distance to the polygon boundary among all three moving interior corners, including between sample rows. A negative result gives the count of `reachable_cells` from the initial slice.

The example traverses indices $6,7,0,1,2$. Its sample includes a pause and two reversals. The minimum squared clearance is $1/80$. Replacing `arc` by `[2,6]` gives a negative result even though every listed vertex admits a square. The search reaches 14 of the 158 feasible cells from that starting slice.

## Exact decision

Split the clock into singleton vertices and open edge intervals. Use [circuit.py](circuit.py) to cut the open interior into the relative interiors of convex slab polygons and vertical seams. Keep the seams because a valid motion can pass through one or more of them at a clock vertex.

For each clock piece and each ordered triple of interior cells, the conditions on the local clock and the two components of $w$ are affine equalities and strict linear inequalities. Eliminate variables by substitution or Fourier–Motzkin elimination. For each solvable system recover a rational point by back substitution, taking midpoints between strict bounds. Feasible cells are convex. A zero side is impossible because $V$ is on the boundary.

Join a feasible cell to every feasible product cell containing it in its closure, allowing any combination of clock and seam incidences. Interpolating between their sample points works because the open part of the segment belongs to the larger cell. Conversely, when a sequence from one cell converges to a feasible point, the stratum of that point is incident to the original cell. In the finite partition each graph component therefore gives a relatively closed set of feasible motions, with relatively closed complement. The graph decides path connectivity exactly.

The search starts from every feasible cell at the initial vertex and stops when a final cell is reached. The checker independently tests the reconstructed affine segments for first-point interior winding and disjointness from all boundary edges. For disjoint segments a nearest pair can be found by testing their endpoints against the opposite segment.

With $m$ arc edges and $k$ interior cells, there are at most $(2m+1)k^3$ candidate systems. The implementation first rejects infeasible pairs of neighboring corners. It is intended for small polygons. The decision concerns only the specified motion in the supplied polygon.
