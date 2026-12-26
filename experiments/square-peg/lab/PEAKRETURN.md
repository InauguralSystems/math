# A distance test for thin rectangles

Run `python3 peakreturn.py examples/peakreturn.json` from the lab. This checks the
geometric hypothesis of the [L258 proof draft](notes/peakreturn.md). The
calculation uses exact rational arithmetic.

## Input

Give a simple polygon under `polygon` or `xy`, two `arcs` and an optional
nonnegative `epsilon` (default zero). Coordinates and the error may be integers,
decimals or rational strings. Each arc is a pair of different zero-based vertex
indices, traversed **forward** in the supplied order, including both endpoints.
An arc may wrap through vertex zero. A repeated closing vertex adds no new index.
The two arcs must be disjoint, including at their endpoints.

The error is a uniform Euclidean distance between corresponding points of
traversals of the polygon and a Jordan curve. The two arcs on the curve use the
same clock intervals. A Hausdorff distance alone does not give this correspondence.

## What the example shows

The range of squared distances between the two arcs is $[16,144]$. On the
boundary of the product, where at least one point is an arc endpoint, it is
$[37,104]$. Both interior gaps survive error $1/4$. Increasing the error to
$1/2$ keeps only the minimum certified. At error $1$ this test is inconclusive.

For each certified extremum on **any Jordan curve with trace of area zero**
within the specified error, L258 predicts inscribed rectangles with a short
side on each arc. In every neighborhood of the extremizing pairs the fraction
of angles in $(0,T)$ realized by such rectangles tends to one as $T$ tends to
zero. Here angles are acute angles between diagonals. One can take a sequence of
rectangles whose diagonal lengths converge to the corresponding extreme
distance on the curve, within $2\epsilon$ of the polygon's extreme distance.
For a certified minimum, [L261](notes/peakbands.md) also gives a positive
measure of diameters arbitrarily near the minimum for every positive angle
tolerance. For a maximum that stronger conclusion needs a separate condition
on the curve. The test gives neither a prescribed diagonal length nor a square.

## Why the arithmetic suffices

Subtracting the two points on a pair of closed edges gives the convex hull
of the four endpoint differences. The maximum squared norm occurs at a vertex.
For the minimum the checker also considers perpendicular feet on edges of the
hull and containment of zero. Restricting either factor to a single arc endpoint
gives the boundary calculation. In particular checking just the four corners
of the product can give an incorrect boundary minimum.

Under the allowed perturbation each distance changes by at most $2\epsilon$.
For a gap between distances $\sqrt a$ and $\sqrt b$ in decreasing order, the
test therefore requires $\sqrt a-\sqrt b>4\epsilon$. Equivalently,
$$
 d=a-b-16\epsilon^2>0,\qquad d^2>64\epsilon^2 b .
$$
Equality is inconclusive. The checker tests the two gaps independently.

Run `python3 -B -m unittest test_peakreturn -v` for the controls, including an
interior projection in the boundary calculation, reversed and wrapped arcs,
exact equality, and a product with no strict gap.
