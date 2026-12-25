# A86 · Three squares from three acute sectors

Status: Proof draft

[Proof](notes/three.md) · [L109](../../../lemmas/topology/L109-three.md) · [Example](examples/three.json)

At three marked vertices, check whether the whole polygon fits into a sector of aperture at most $90^\circ$ based at each vertex. For each of the three arcs between consecutive marks, find a square with two consecutive corners on that arc and one on each of the other two. When all three sectors are acute, the squares are distinct and all corners are in the open arcs.

## Run in the lab directory

```sh
python3 -B three.py examples/three.json
python3 -B three.py - < examples/three.json
python3 -B -m unittest -v test_three
```

Use a simple polygon under `polygon` or `xy`. Coordinates can be integers, decimals or rational strings such as `"3/7"`. Repeating the first vertex at the end is optional. Supply `marks` as three distinct zero-based vertex indices in any order, or omit them to check every qualifying triple. The extra closing vertex has no separate index. Invalid input exits with code 2. A valid input with no qualifying triple returns `applicable: false` and gives no conclusion about squares.

The report gives the input `orientation`. All output indices and times follow a counterclockwise clock starting at vertex zero and taking one unit per edge. For clockwise input the original index $i$ becomes $-i$ modulo the period. Rational outputs are exact.

## Read an assignment

In the concave example, all three sectors are acute. The common lower bound on squared side length is 1. All three degrees are $-1$. In the row with `doubled` equal to `[3,6]`, the first corner lands on vertex 4 and the squared side length is $85/4$. The regularized count has two positive and three negative contributions.

- `times` and `points` give a square in counterclockwise order, beginning with the two corners on the designated arc. Times are reduced modulo the period.
- `cells` counts products of four closed edges containing a solution in this assignment. A vertex hit may occur in several cells. `varying_cells` counts those with a positive-dimensional solution set.
- `open_witness` says that the sample avoids all marks. The checker prefers such a sample whenever possible. `boundary_zero` says whether **any** solution in this assignment touches a mark. If so, `degree` is null.
- `distinct_witnesses` counts distinct squares among the three samples only. Closed assignments can share a square. Try `{"polygon":[[0,0],[1,0],[0,1]]}` to see both legs use the same one.

## Exact checks

At a mark, take all pairwise dot products of rays to the other vertices. A negative product rules out a quadrant. Otherwise every ray is within a quarter turn of any fixed ray, and the two extremes are at most a quarter turn apart. The sector is acute exactly when every product is positive. Convexity of the sector includes the edges as well.

The checker enumerates edge products and solves equation (1) in the proof by rational elimination on each unit box. Each solution set is a convex polytope. The times of the two corners on the designated arc cannot coincide at a solution, so their order is constant on each polytope. A boundary contact occurs at a polytope vertex if it occurs at all. The mean of all vertices gives an open sample whenever one exists in that cell.

For an assignment free of boundary zeros, perturb the four real target coordinates by $(e,e^2,e^3,e^4)$ for sufficiently small positive $e$. Finitely many proper affine subspaces contain the images of the singular cells and all cell faces. This perturbation avoids them for all sufficiently small $e$, since a nonzero affine equation on this path is a nonzero polynomial. Compact cells missing zero can be discarded. For each invertible cell containing a zero, Cramer's rule gives the first nonzero sign of motion at every active box constraint. Count the cell exactly when all such motions point inward. The determinant signs give `positive` and `negative`, with their difference giving the degree. These are counts for the perturbed target. The reported square itself satisfies the unperturbed equations.

For the size bound, let $m$ be the least clock gap and $n$ the period. Intersect each ordered edge pair's time box with $m\le t-s\le n-m$. All corners are integral because the clock edges have unit length and the gap cuts have integral intercepts. The chord differences fill the convex hull of the values at the surviving corners. Half the minimum squared distance of these hulls from zero gives `side_squared_bound`.

The checker uses the Python standard library and adjacent lab helpers. It is intended for small rational polygons, with up to fourth-power growth in the number of edge products per triple. General Jordan curves are handled in the proof.
