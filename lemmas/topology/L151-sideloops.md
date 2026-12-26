# L151 · Two winding numbers on one circuit

Status: Proof draft

Depends on: L104, L146, L149, L150

## Statement

Take an interior point of clearance $b$ from a Jordan curve. At a side length $\ell<\sqrt2 b$ free of inscribed squares, follow directed boundary sides with both remaining corners inside, switching between consecutive sides at a third contact. Do the same outside. On each set of circuits the position winds an odd total number of times and the heading has the parity of the larger geometric squares. The sums use common regularizations.

If there is no square of side at least $\ell$, each side has a compact connected set of states meeting every heading relative to every direction field of odd degree around the interior point, even when the field depends on the geometric square orientation.

## Argument

Deform the position winding to a circle, and use the quarter-turn test of L150 for the heading. The signed difference on each circuit is a sum of right-angle defects and arc windings at switches. Under global square exclusion, pair the switch ends to read $S$ and $D$ separately.

## Scope

The calculation uses the definitions and loop transport from L104. Its input for the odd total is independent of the odd-winding assertion of L83. Equality of the two counts is still open.

[Proof, A128](../../experiments/square-peg/lab/notes/sideloops.md) · [Circuit checker](../../experiments/square-peg/lab/SIDELOOPS.md)
