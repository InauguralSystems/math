# A71 · Side degrees and strict diagonals

Status: Proof draft

[Full argument](notes/balance.md) · [L94](../../../lemmas/topology/L94-balance.md) · [Example](examples/balance.json)

The checker computes three lists of degrees at one regular interior observer. It tests the two signs of the quarter turn against one another and constructs the directed graph in A71 §2. It solves the simultaneous **integer** equations (4) and (6) on this graph.

Run from the lab directory using Python 3.10 or newer.

```sh
python3 -B balance.py examples/balance.json
python3 -B balance.py - < examples/balance.json
python3 -B -m unittest -v test_balance
echo '{"polygon":[[0,0],[3,0],[0,3]]}' | python3 -B balance.py -
```

## Input and conclusions

Supply one simple polygon under `polygon` or `xy`. Either orientation is allowed, with an optional repeated closing vertex. Give coordinates as integers, decimals or quoted fractions. A specified `observer` must be strictly inside. The reported `orientation` is the original one. All calculations use counterclockwise order starting at the original vertex zero. Each edge takes one unit in `times`. Rational outputs are strings.

* `diagonal` gives the positive-sign components of [A67](OBSERVER.md). Each node represents a connected component of ordered boundary pairs $U,Q$ with $P=(1+i)U/2+(1-i)Q/2$ interior.
* `sides` gives two independent lists, for $\sigma=+1,-1$. Take ordered boundary pairs $U,D$ such that $P=U-\sigma i(D-U)$ is interior. Roots over $O$ satisfy $D-O=(1-\sigma i)(U-O)$.
* In each list, a root contributes its sign to the `degree` of the indicated component. The integer `k` gives the change of argument along the forward arc about $P$, equal to $-\pi/2+2\pi k$ on the diagonal and $-\sigma\pi/4+2\pi k$ on a side. The `cycle` lists the components of nonzero degree in cyclic order. Component numbers are local to each list.
* `dual_agreement` compares vanishing of all degrees for the two side lists. If either list vanishes, `matrix_required` is true. In this case the absence of a distinguished square would require both lists to vanish, the matrix equations to admit a solution, and `sector_vertices` to be empty. A listed vertex sees the whole polygon in an angular sector of at most a quarter turn. This is tested by nonnegative pairwise scalar products of the displacements from that vertex.
* Each element of `edges` gives one witness for an allowed ordered pair of diagonal components. At those times $P,D=U+Q-P$ both lie strictly inside, and $b_U=0$ in (2). A non-null `matrix` gives one signed integer per edge in the same order. A null value means the equations are incompatible. Failure matters only when `matrix_required` is true.

A true `certified` result forces a distinguished positive cyclic inscribed square by A67 or A71. The field `reasons` reports every successful test. A false result is inconclusive. A matrix solution need not arise from a loop and the checker omits the simultaneous cyclic order condition. It returns no square coordinates. Either result exits with code 0. Invalid input or file errors exit with code 2.

## Exact computations

As in A67, split each boundary time into vertices and open edges and split the interior into open trapezoids, triangles and open vertical seams. Intersect these products with the affine projection equation by testing the relative interior of the hull of vertex residuals. Connect feasible cells through their incidences. This keeps pairs on shared edges and vertices, while excluding points on the actual boundary from the interior coordinate. A positive weighted average of product vertices supplies an angular sample for each component. Closing the forward arc by its chord recovers $k$ by exact winding.

Start at the requested observer or the mean of the vertices of an interior trapezoid. Avoid seams and the images of all vertex-edge pairs in either order for all three maps. If necessary use displacements $(t,t^2)$ with successively halved positive $t$ in integer-scaled coordinates. The exceptional set lies on finitely many lines, including the images of every rank-one edge pair. Eventually a trial is regular and interior. The flag `adjusted` records any change. Solve on open edge pairs by determinants and check the angular labels, degree bounds, cycle and cancellation on every angular level.

For the directed graph, fix two open boundary edges and two possible cells for $P,D$. Pull their open half-plane inequalities back to the unit parameter square. The [A61 solver](supportarc.py) eliminates the first parameter, takes the midpoint of the feasible second interval and then the midpoint of the first interval there. Apply this to the weak inequalities and retain the sample only if every strict test passes. Whenever strict feasibility holds, the weak solution polygon has interior. Its projected midpoint lies strictly between the extreme ordinates and the second midpoint therefore lies in its interior. A seam contributes a full-dimensional piece only if its line equation holds identically. In that case keep the strict endpoint bounds. This covers all edges of the directed graph because strict diagonal membership is open in the time torus, with locally constant component and angular labels. Finitely many lower-dimensional pieces cannot carry a new edge alone.

Join the two interior corners through cell means and seam midpoints. Closing this path by the straight chord gives $b_U$ by winding, since the closing chord turns through $-\pi/2$. Reverse the path to compute $b_Q$ at the other endpoint. Check (5) and retain one sample per directed edge with $b_U=0$. Finally impose row sums $d_j$, column sums $-d_k$, and zero sums separately for each value of $k_j+k_k$. Starting with the full integer lattice, use Euclidean column operations to reduce each new equation to one coefficient on the free basis. Divisibility fixes that coordinate. A failed division or an inconsistent constant equation rules out an integer matrix. Recheck all equations on the resulting solution.

## Controls

The example pentagon has a two-component cycle for the positive side and none for the negative side. Its diagonal degrees also vanish. The right triangle in the command above has four charged components in each list. Its matrix equations fail, yet neither side list vanishes, so the checker remains inconclusive.

For `[[4,7],[3,4],[1,2],[3,3],[7,4]]` the two allowed edges join distinct components in opposite directions and the checker returns the nonzero assignment `[-1,1]`. The tests also cover a one-way edge with $b_Q=-1$, a whole edge pair projecting to a seam, and an abstract matrix where the angular equations alone cause inconsistency. Enumeration of cell pairs and dense integer elimination are intended for small polygons.
