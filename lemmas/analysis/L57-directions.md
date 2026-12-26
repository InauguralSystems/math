# L57 · Square directions on limiting convex bodies

Status: Proof draft

Depends on: L56

## Statement

If a convex boundary misses a direction of inscribed square diagonals, every continuous path sufficiently close to that boundary with angular oscillation at least two turns contains a square. Measure angle about any fixed interior point.

A Jordan arc following continuously nested convex boundaries growing from a point either contains a square or is Liouville regular if every full-dimensional limiting shape at the start, normalized to unit diameter, misses a square direction. It suffices that the lower limit of diameter divided by minimum width exceed $\sqrt2$.

## Argument

Cut the angular parameter at a missing direction and deform the convex gauge to an ellipse. The two angular faces contribute the same parity by cyclic relabeling, so the four contact equations have odd degree. Four lifted angles and four independent times transfer this degree to the open path.

On bounded ranges of aspect ratios, compactness and monotonicity of support values give a partition on which the path stays close to the limiting boundaries. Use L56 for thinner pieces and for summing area estimates. If every direction occurs, uniqueness and convexity give a continuous sweep by squares. Comparing their coordinates proves the sharp aspect bound, attained only by a square.

## Scope

A disk and a square each have all directions. The limiting-shape argument leaves these limits open. For Jordan curves formed by finitely joining arcs satisfying the hypothesis and regular pieces, the Asano–Ike theorem gives a square.

[Full argument, A34](../../experiments/square-peg/lab/notes/directions.md) · [Polygonal direction test](../../experiments/square-peg/lab/DIRECTIONS.md)
