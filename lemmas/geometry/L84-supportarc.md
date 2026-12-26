# L84 · Convex constraints on interior contact degrees

Status: Proof draft

Depends on: L78, L79, L81, L82, L83

## Statement

Let $\Gamma$ be a positive Jordan curve of diameter $L$ and suppose it has no square in any order. If every component of $\Gamma\setminus\partial\operatorname{conv}\Gamma$ has diameter at most $L/6$, then the signed interior degrees in the preferred disk of L81 are $(-W,0,W)$ for gaps $AB,BD,DA$. Here $W$ is the odd winding of L83. All other interior orders and lift classes have zero degree. The same conclusion holds under the convex tests in A61 or given three supporting wedges of aperture at most a right angle at distinct points.

## Argument

Any contributing class outside the preferred disk forces a fixed triangle vertex off all supports. Refine by its nonsupport component before using the three end degrees. At least one nonzero degree has this vertex as an endpoint. On a spanning family the two endpoints together visit a dense subset of the curve. Projecting the convex constraints on the other two corners gives three feasibility tests and diameter bounds for the chosen component.

## Scope

The obstruction concerns classes with nonzero signed degree. Individual contacts can remain in classes of zero degree. Preferred interior families still need to be addressed.

[Full argument, A61](../../experiments/square-peg/lab/notes/supportarc.md) · [Exact convex tests](../../experiments/square-peg/lab/SUPPORTARC.md)
