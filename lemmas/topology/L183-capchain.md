# L183 · Nested odd arcs at every small radius

Status: Proof draft

Depends on: L178, L181, L182

## Statement

Assume there is no all-good inscribed square. Fix an interior point. There is a single boundary point without an interior tangent disk lying strictly inside nested arcs of odd value, one arc at every sufficiently small radius. The arcs shrink to that point. The two ends of each arc touch the same interior disk of the specified radius. Its center lies in the closure of the component reachable from the fixed point at strictly larger clearance.

## Argument

Use the contacts accessible from that component. Polygonal level contours force a common center at the ends of each missing interval. A crosscut estimate handles additional nearest points. Local constancy on the compact contact sets reduces each sum to finitely many terms. Nesting then gives the finite intersection property over all small radii. The fixed disk bound of L181 rules out a persistent endpoint.

## Scope

Every arc in this chain satisfies the L182 width tests. The centers need not have been chosen continuously. The existence of a chain satisfying the necessary geometry is still possible.

[Proof and finite certificates, A160](../../experiments/square-peg/lab/notes/capchain.md) · [Nested arc checker](../../experiments/square-peg/lab/CAPCHAIN.md)
