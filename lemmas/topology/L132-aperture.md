# L132 · When the exterior determines both parities

Status: Proof draft

Depends on: L104, L118, L131

## Statement

Under the square-free hypothesis of L104, write $J$ for the exterior diagonal count failing the triangle test at $P$ in L131. Let $L$ be the curve diameter. If every open arc off the convex hull boundary has diameter at most $L/C$, then
$$
                       D\equiv J,\qquad S\equiv1+J\pmod2 .
$$
Here $C=1.47093107587\ldots$ is defined exactly in A109 §4. There is a second test for larger arcs.

## Argument

A nonzero correction $K$ in L131 gives a nonzero incident side count at $P$. Fix the other endpoint $V$ anywhere outside the closed gap of $P$. An interior path from $V$ to $R$ closed by the straight return winds nontrivially about $P$. Both branches of the gap from $P$ to their supporting endpoints must meet the open segment $VR$. That gives two right angles with apex $V$. Perturbing the return forces a strict angular excursion on both branches. The two ends of a diameter use the same rotation sign, giving $L<C\operatorname{diam}G$ for this gap $G$.

A109 §5 separates the signed corrections by orientation. Excluding one orientation already determines the integer sum or difference of $S,D$ from exterior counts.

## Scope

This distinguishes the two formal tables of L131 under the geometric hypothesis. The equality sought in L104 remains open. The optimized constant concerns just two directed witnesses.

[Full proof, A109](../../experiments/square-peg/lab/notes/aperture.md) · [Exact gap test](../../experiments/square-peg/lab/APERTURE.md)
