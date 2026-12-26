# L140 · A degree that needs no observer

Status: Proof draft

Depends on: L104

## Statement

Take a square $X,Y,H,R$ in positive order with $X,R$ strictly outside a Jordan curve and $Y,H$ strictly inside. Normalize the four unsigned distances to have sum one. Use the first three fractions and a lifted angular difference of $X,R$ as four output coordinates, on the four-dimensional space of planar squares.

The angular coordinate modulo one can come from **any** degree-one circle map on the closed exterior. On a curve without an inscribed square, the signed degree over each open unit interval of the real lift is independent of this choice and of all four target coordinates. Two further integer angle tests can be fixed. The result is computable as a signed volume with no marked point in the interior.

## Argument

At collapse the angular difference tends to zero modulo one. For noninteger phases the degree is therefore isolated, provided the phase also misses all inscribed squares. This local hypothesis suffices for the volume law and evaluation at a fixed traversal gap.

Use the boundary clock for the exterior angle and evaluate at two simplex vertices. The result is the signed entry count on one face and minus the entry count on the other. Moving the prescribed side to the support loop of L104 identifies the principal triple modulo two with $S$ and all remaining triples together with $D$ under square exclusion.

## Scope

The construction and volume law are independent of the odd-winding theorem. The parity equality remains open. A radial choice of phase recovers the observer evaluation of L139 as a special case.

[Full proof, A117](../../experiments/square-peg/lab/notes/phasevolume.md) · [Exact two-face comparison](../../experiments/square-peg/lab/PHASEVOLUME.md)
