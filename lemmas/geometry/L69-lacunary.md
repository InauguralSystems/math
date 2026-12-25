# L69 · Arbitrarily large signed area on a square-free spiral

Status: Proof draft

Depends on: none

## Statement

For $M\ge10$, $k\ge1$ the spiral
$$
 z(t)=(1+\exp(-M\exp(kt)))e^{it},\qquad t\ge0
$$
contains no nondegenerate square, even together with the outward radial ray from $z(0)$. The limiting circle is excluded. A finite section of $N$ whole turns has diameter below three and signed area after straight closure greater than $\pi N$.

## Argument

Order the four alleged vertices $P,Q,R,S$ by decreasing radius. Then $P,S$ are opposite by equality of sums of squared radii. In particular $Q,R$ are adjacent to $P$. Both vectors from $P$ have strictly inward radial component. Perpendicularity forces $R$ more than half a turn beyond $P$.

Writing $d$ for excess radius over one, this gives $d_R\le d_P^2$. At the same time $d_P-d_Q<d_R$ by the squared-radius identity. Rapid logarithmic decay puts $Q$ so close in angle to $P$ that $PQ$ is strictly shorter than the radial difference between $P$ and $R$.

## Scope

One may prescribe an arbitrarily small diameter and an arbitrarily large area by scaling before choosing the turn count. Large area on a single open arc therefore does not force a square.

[Full argument, A46](../../experiments/square-peg/lab/notes/lacunary.md) · [Exact comparisons](../../experiments/square-peg/lab/LACUNARY.md)
