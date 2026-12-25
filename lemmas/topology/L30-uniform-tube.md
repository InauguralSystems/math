# L30 · Persistence of squares in a uniform tube

Status: Proof draft

Depends on: L1, L5

A finite grid test can certify a positive square for every continuous redraw of a closed polygonal traversal with a specified coordinate error in matching time.

## Hypotheses

Fix a polygonal loop $P$ and $e\ge0$. Consider all continuous closed loops $\gamma$ with $\sup_t\|\gamma(t)-P(t)\|_\infty\le e$. On four time circles write the square equations as
$$
 F=(A-B+C-D,\ B-D-i(A-C)).
$$
Subdivide the polygon and retain every product cell where the four scalar interval sums for $F$ contain zero, using segment boxes enlarged by $e$ in each coordinate. Take a component of facet adjacency modulo cyclic shifts, including all its translates. Require both conditions below.

1. In every cell the maximum squared separation of two enlarged boxes, halved for opposite labels before taking the maximum, is positive. Use minimum Euclidean distance between boxes for each pair. Call the minimum of the resulting cell bounds $b$.
2. A polygonal reference in the tube, affine on the same subdivision, has only regular interior zeros in these cells and an odd number of cyclic zero orbits there.

Then each loop in the tube contains a square with squared side at least $b$.

## Argument and limitation

Every zero belongs to every incident cell, and all incident cells are joined through facets at that zero. Hence the selected union has zero-free boundary for the entire straight homotopy. L1 and the separation bound exclude collapse. Cyclic relabeling acts freely at positive squares and sends the residual pair to $(-u,-iv)$ for $F=(u,v)$. Apply L5 on the quotient to persist the odd count.

The count concerns time orbits, which can represent the same geometric square on a noninjective loop. Hausdorff distance alone gives no matching clock. The [box control](../../experiments/square-peg/lab/examples/box.json) is inconclusive for a singular reference and succeeds with the indicated perturbation in the full argument.

[Full argument and scope, A7](../../experiments/square-peg/lab/notes/persistence.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
