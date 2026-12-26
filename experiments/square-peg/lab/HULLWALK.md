# A winding loop of ordered chords

Status: Proof draft

Run from the lab. Save the certificate to check it without repeating the search.

~~~sh
python3 -B hullwalk.py examples/box.json > walk.json
python3 -B hullwalk.py examples/box.json --replay walk.json
python3 -B hullwalk.py examples/openhull.json
python3 -B -m unittest -v test_hullwalk
~~~

Give a simple rational polygon under `polygon` or `xy`. Give each edge one unit of time and interpolate linearly. The optional `error` is a nonnegative **absolute** coordinate tolerance, zero by default. The command line option `--error` overrides it. Replay uses the saved tolerance unless overridden.

A certificate applies to **every Jordan traversal** whose two coordinates stay within that tolerance of the corresponding polygon coordinates at all times. The matching of clocks matters. A bound on the Hausdorff distance of the traces alone does not give this hypothesis. The square need not have any vertices at the specified walk indices.

## Why the certificate works

For a directed chord $A,B$ use the clockwise completion
$$
              C=A-i(B-A),\qquad D=B-i(B-A).
$$
A walk lists ordered pairs of distinct vertex indices, returning to its start. During each step one clock moves forward or backward by a single edge, possibly across the origin. The clocks stay distinct throughout the step. The signed displacement of the first clock divided by the period is the winding. To find a nonzero winding, the program lifts the first clock along a spanning forest of safe steps. An inconsistent lift on an extra edge gives the required walk. Replay checks adjacency, closure, the signed winding and every step anew.

Write $\epsilon$ for the tolerance. Let $u,u+e$ be any counterclockwise edge of the polygon's convex hull. If the actual added corner belongs to the closed Jordan domain, the corresponding model corner $X$ must satisfy
$$
                \det(e,X-u)+4\epsilon(|e_x|+|e_y|)\ge 0.
$$
Indeed each coordinate of the corner changes by at most $3\epsilon$. The entire domain lies in the convex hull of its boundary, costing at most one more $\epsilon$ in each coordinate. During a step both model corners are affine. Intersect the closed intervals cut out by all these inequalities for both corners with the step interval $[0,1]$. An empty intersection certifies that at every instant at least one actual corner is strictly exterior. Even a singleton intersection makes the step inconclusive.

Suppose the curve were square-free. The two signed boundary distances at the added corners, positive inside, give a nonzero vector over the open cylinder of distinct clocks. Its winding on a generator is odd by [Hugelmeyer's Lemma 1](https://arxiv.org/pdf/2301.01340#page=3), as in [the depth argument](../traversal/Depth_directions.md). Exchanging the base points interchanges the two completion conventions up to a permutation of outputs, preserving oddness. In first-clock and forward-gap coordinates the cylinder retracts onto a fixed gap. Thus on the walk the vector has winding equal to the generator winding times the nonzero clock winding. But it misses the entire closed positive quadrant, a contradiction.

There is a second deduction from [L290 §2](notes/widthfan.md). In the absence of an all-good square the projected short bases of the all-good rectangle family cross every sufficiently large compact gap band. A spanning continuum there meets the winding loop, by separation in the cylinder. At this base both model **square** corners for the actual curve would lie on the segments from the base points to the corresponding farther rectangle vertices, hence in the actual convex hull. The same inequalities exclude this. This deduction uses only the hull of the whole curve, so one can reverse the parametrization to make it positive. For a test using the smaller forward arc hull see [L159](ARCHULL.md).

## Checks and a limitation

All 20 [observer polygons](../observer/curves.json) give replayable walks with $\epsilon$ equal to 1% of the larger bounding-box dimension. At 5% the search succeeds on 18, missing distorted-3-32 and koch-3-12. For comparison the scalar [L290 condition](notes/widthfan.md) holds on two of the exact polygons. These are comparisons on a fixed archive.

The [open octagon](examples/openhull.json) has no such loop even at **zero** tolerance, even if arbitrary continuous moves are allowed. Divide the coordinates by four. The first arc $A$ traces seven sides of the octagon
$$
    K=\{(x,y):\max(|x|,|y|)\le 2,\quad |x|+|y|\le3\}
$$
from $(2,1)$ to $(2,-1)$ the long way. Make a second arc $B$ with the same ends by multiplying the six intermediate vertices by $(3-i)/4$. Traverse it backwards to close the curve. The interior of this arc lies strictly inside $K$. Its vertex arguments increase over less than one turn in the forward direction, since the angular shift $\arctan(1/3)$ is smaller than each original step, and each new step is below $\pi$. This gives a simple return arc.

Pair the two arcs at equal fractions of corresponding edges. At each internal vertex the completed corners are $(3+i)A/4$ and $A/2$. Both are strictly inside $K$ by substitution. Affine interpolation keeps them strictly inside throughout the open paired arc. With clocks rescaled to period one these pairs are $(t,1-t)$ for $0<t<1/2$. In cylinder coordinates $(a,g)$ of first clock and forward gap, this is the full line $a+g/2=1/2\bmod 1$. Every nonzero winding loop meets it. [L291](notes/raytubes.md) still gives a positive tolerance and a size bound here by working on consecutive arcs. The polygon itself has a square, for example the four outer vertices $(4,8),(-8,4),(-4,-8),(8,-4)$ in the original coordinates.
