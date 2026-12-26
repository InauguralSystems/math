# L29 · Four directional bounds around a hole

Status: Proof draft

Depends on: L1, L2, L5, L9

Bounds on four rays can force a square whose closed circumdisk covers an observer, even when the compact set has no specified traversal.

## Statement

Let $K$ be compact with the origin in a bounded component of its complement. Write $L_j,U_j$ for the least and greatest radii on the ray at angle $\theta+j\pi/4$. For every $\theta$, assume at least one of
$$
 U_1\le\sqrt2L_0+L_3,\qquad U_2\le L_0+\sqrt2L_3 .
$$
Then $K$ contains a square covering the origin by its closed circumdisk, with side at least $\sqrt2\operatorname{dist}(0,K)$.

## Proof sketch

For a loop winding once, a square with the observer on its circumcircle has consecutive radii $a,\sqrt2a+d,a+\sqrt2d,d$ on those rays by L1 and the inscribed-angle theorem. Such a square already suffices. Otherwise interpolate the radii to a common positive value. At positive times one of the inequalities becomes strict, excluding a boundary event. Deform the resulting angular lift to a uniform turn. Zeros with the observer inside the circumdisk remain away from collision. The cyclic parity from L5 is odd by comparison with a slightly eccentric ellipse, whose only square orbit is transverse. L9 gives the size bound.

For a compact separator, first move radii slightly toward the minimum to make the disjunction strict. Arbitrarily small neighborhoods contain a polygonal cycle winding once, obtained from a grid approximation of the bounded complementary component. Compactness of the ray witnesses preserves the strict disjunction on sufficiently close cycles. Only one-sided proximity is needed here. Every vertex approaches the compact separator, so the simultaneous subsequence argument of L2 applies and the size lower bounds tend to the claimed one. Undo the small radial change by another limit.

## Scope

A shell between concentric squares of half-widths $a$ and $(1+\sqrt2)a$ suffices if $a>0$ and the set separates their center from infinity. An arbitrary curve need not provide a known observer satisfying the directional inequalities. The [sector checker](../../experiments/square-peg/lab/directional.py) can return an inconclusive result even at equality.

[Full argument and scope, A6](../../experiments/square-peg/lab/notes/directional.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
