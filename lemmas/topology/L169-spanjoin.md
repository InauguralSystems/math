# L169 · A square from the narrower arm at each corner

Status: Proof draft

Depends on: L159, L160

## Statement

Suppose each gap off the convex hull boundary of a Jordan curve projects between its chord endpoints. At each hull corner with exterior turn at least $\pi/4$, let $W$ be the joint limiting angular spread of the two arms and $m$ the smaller individual limiting spread. If $m<F(W)$ at every such corner, there is an inscribed square in positive cyclic order. Here
$$
 F(W)=
 \begin{cases}
 \arctan\!\dfrac{\sin^2 W}{1+\sin W\cos W},&W\le\pi/2,\\
 W-\pi/4,& W\ge\pi/2 .
 \end{cases}
$$

## Argument

Approach the upper limiting direction on the incoming arm, exchanging arms by reflection if needed. If both translated points stay strictly inside the forward arc hull along a sequence approaching the corner, the limiting sector forces the outgoing width to be at least $F(W)$. A short two-leg connection therefore passes the hull test. Join the connections by the projection estimates of L160 and apply L159.

## Scope

Overlapping limiting intervals are allowed. One arm may have a single limiting ray if the other has at least one distinct limiting ray. Two identical limiting rays fail the strict test. The proof gives no general parity comparison.

[Proof, A146](../../experiments/square-peg/lab/notes/spanjoin.md) · [Exact limiting angles](../../experiments/square-peg/lab/SPANJOIN.md)
