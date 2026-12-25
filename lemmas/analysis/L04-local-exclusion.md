# L4 · Local exclusion and the collinear residual

Status: Elementary

Depends on: L1

Local straightness excludes small squares. Strict progress in one direction alone excludes only squares in traversal order.

## Statements and proof

Use [L1](../geometry/L01-square-completion.md). On an arc with strictly increasing linear projection, four successive projected readings $a<b<c<d$ satisfy $a+c<b+d$, contradicting the diagonal equation for an ordered square. Reverse the projection for decreasing readings. A regular $C^1$ arc has a neighborhood of each parameter where all tangent directions lie within an angle less than $\pi/4$ of the central tangent. Integrating over subintervals places every forward chord in the same cone. No two such chord lines can be perpendicular, in any order.

For collinear points of nonzero spread let $s_i$ be their scalar coordinates after subtracting the mean. Then

$$
\frac{\|\Phi\|^2}{\sum_{i<j}|p_i-p_j|^2}
=\frac{(s_1-s_2+s_3-s_4)^2+(s_2-s_1)^2+(s_4-s_1)^2}{4\sum_i s_i^2}.
$$

On the mean-zero subspace the matrix of the numerator divided by four has characteristic polynomial $(X-1/4)(X^2-7X/4+1/4)$. The least eigenvalue is $(7-\sqrt{33})/8$, a sharp lower bound.

## Control and source

Join the unit square's corners in increasing order of $x+2y$. This simple polygonal arc has a strictly monotone projection and contains all four corners out of geometric order. The [residual audit](../../experiments/square-peg/spiral/audit.md) derives the matrix and explains why normalization is undefined at total collapse. A rough neighborhood need not obey the collinear bound.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
